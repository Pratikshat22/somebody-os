-- Matching and ranking. Fit score is computed in SQL from skill overlap,
-- eligibility, location, deadline urgency and value; Python explains it.

CREATE VIEW v_opportunity_match AS
WITH skill_match AS (
    SELECT o.opportunity_id, p.profile_id,
           COUNT(DISTINCT os.skill) AS skills_needed,
           COUNT(DISTINCT ps.skill) AS skills_matched
    FROM opportunities o
    CROSS JOIN profiles p
    LEFT JOIN opportunity_skills os ON os.opportunity_id = o.opportunity_id
    LEFT JOIN profile_skills ps
      ON ps.profile_id = p.profile_id AND ps.skill = os.skill
    GROUP BY o.opportunity_id, p.profile_id
),
scored AS (
    SELECT p.profile_id, o.*,
        sm.skills_needed, sm.skills_matched,
        CAST(julianday(o.deadline) - julianday('2026-12-28') AS INTEGER)
            AS days_left,
        CASE WHEN p.education_level >= o.min_education_level
              AND p.age BETWEEN o.min_age AND o.max_age
             THEN 1 ELSE 0 END AS eligible,
        ROUND(
            34.0 * CASE WHEN sm.skills_needed = 0 THEN 0.6
                        ELSE 1.0 * sm.skills_matched / sm.skills_needed END
          + CASE WHEN p.education_level >= o.min_education_level
                 THEN 16 ELSE 0 END
          + CASE WHEN p.age BETWEEN o.min_age AND o.max_age THEN 8 ELSE 0 END
          + CASE WHEN o.is_remote = 1 THEN 12
                 WHEN lower(o.location) = lower(p.location) THEN 12
                 ELSE 3 END
          + CASE WHEN o.women_focus = 1 AND lower(p.gender) = 'female'
                 THEN 8 ELSE 0 END
          + MIN(12.0, o.amount_inr / 25000.0)
          + 0.5 * o.proof_value + 0.5 * o.access_value
          - MIN(8.0, o.effort_hours / 4.0)
        , 1) AS fit_score
    FROM opportunities o
    CROSS JOIN profiles p
    JOIN skill_match sm ON sm.opportunity_id = o.opportunity_id
                       AND sm.profile_id = p.profile_id
    WHERE julianday(o.deadline) >= julianday('2026-12-28')
)
SELECT *,
    RANK() OVER (PARTITION BY profile_id ORDER BY fit_score DESC)
        AS overall_rank,
    RANK() OVER (PARTITION BY profile_id, category
                 ORDER BY fit_score DESC) AS category_rank,
    NTILE(4) OVER (PARTITION BY profile_id ORDER BY fit_score DESC)
        AS fit_quartile
FROM scored;

CREATE VIEW v_money_map AS
WITH skill_match AS (
    SELECT mp.pathway_id, p.profile_id,
           COUNT(DISTINCT ps.skill) AS skills_matched
    FROM money_pathways mp
    CROSS JOIN profiles p
    LEFT JOIN pathway_skills psk ON psk.pathway_id = mp.pathway_id
    LEFT JOIN profile_skills ps
      ON ps.profile_id = p.profile_id AND ps.skill = psk.skill
    GROUP BY mp.pathway_id, p.profile_id
)
SELECT p.profile_id, mp.*, sm.skills_matched,
    ROUND((mp.est_monthly_low_inr + mp.est_monthly_high_inr) / 2.0, 0)
        AS est_monthly_mid_inr,
    ROUND(((mp.est_monthly_low_inr + mp.est_monthly_high_inr) / 2.0)
          / NULLIF(mp.effort_hours_month, 0), 0) AS est_inr_per_hour,
    ROUND(10.0 * sm.skills_matched
          + CASE WHEN p.education_level >= mp.min_education_level
                 THEN 20 ELSE 0 END
          + CASE WHEN mp.women_focus = 1 AND lower(p.gender) = 'female'
                 THEN 15 ELSE 0 END
          + MIN(30.0, (mp.est_monthly_low_inr + mp.est_monthly_high_inr)
                       / 2.0 / 1500.0)
          - MIN(15.0, mp.effort_hours_month / 3.0), 1) AS pathway_score
FROM money_pathways mp
CROSS JOIN profiles p
JOIN skill_match sm ON sm.pathway_id = mp.pathway_id
                   AND sm.profile_id = p.profile_id;

CREATE VIEW v_category_radar AS
SELECT profile_id, category, COUNT(*) AS matched,
       ROUND(AVG(fit_score), 1) AS avg_fit,
       ROUND(MAX(fit_score), 1) AS best_fit,
       MIN(days_left) AS soonest_deadline_days,
       ROUND(SUM(amount_inr), 0) AS total_amount_inr
FROM v_opportunity_match
WHERE eligible = 1
GROUP BY profile_id, category;
