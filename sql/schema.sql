-- SOMEBODY OS schema (SQLite). Seed rows are sample data, labelled as such.
PRAGMA foreign_keys = ON;

CREATE TABLE profiles (
    profile_id TEXT PRIMARY KEY, name TEXT NOT NULL, age INTEGER NOT NULL,
    gender TEXT, location TEXT NOT NULL, education TEXT NOT NULL,
    education_level INTEGER NOT NULL,  -- 1 school .. 5 postgraduate
    income_goal_monthly_inr REAL NOT NULL,
    current_income_monthly_inr REAL NOT NULL DEFAULT 0,
    hours_per_day REAL NOT NULL, dream TEXT NOT NULL,
    projects_count INTEGER NOT NULL DEFAULT 0,
    network_count INTEGER NOT NULL DEFAULT 0,
    events_count INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE profile_skills (
    profile_id TEXT NOT NULL REFERENCES profiles(profile_id),
    skill TEXT NOT NULL, PRIMARY KEY (profile_id, skill)
);
CREATE TABLE opportunities (
    opportunity_id TEXT PRIMARY KEY, title TEXT NOT NULL, org TEXT NOT NULL,
    category TEXT NOT NULL CHECK (category IN
      ('job','scholarship','grant','event','gig','competition','fellowship')),
    location TEXT NOT NULL, is_remote INTEGER NOT NULL DEFAULT 0,
    deadline TEXT NOT NULL, amount_inr REAL NOT NULL DEFAULT 0,
    amount_label TEXT NOT NULL, min_education_level INTEGER NOT NULL DEFAULT 1,
    min_age INTEGER NOT NULL DEFAULT 16, max_age INTEGER NOT NULL DEFAULT 60,
    women_focus INTEGER NOT NULL DEFAULT 0,
    effort_hours REAL NOT NULL DEFAULT 4,
    proof_value INTEGER NOT NULL DEFAULT 5,   -- portfolio proof 0-10
    access_value INTEGER NOT NULL DEFAULT 5,  -- rooms/network 0-10
    is_sample INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE opportunity_skills (
    opportunity_id TEXT NOT NULL REFERENCES opportunities(opportunity_id),
    skill TEXT NOT NULL, PRIMARY KEY (opportunity_id, skill)
);
CREATE TABLE money_pathways (
    pathway_id TEXT PRIMARY KEY, title TEXT NOT NULL,
    pathway_type TEXT NOT NULL CHECK (pathway_type IN
      ('scholarship','scheme','gig','refund','saving','selling')),
    est_monthly_low_inr REAL NOT NULL, est_monthly_high_inr REAL NOT NULL,
    effort_hours_month REAL NOT NULL, min_education_level INTEGER NOT NULL,
    women_focus INTEGER NOT NULL DEFAULT 0, is_remote INTEGER NOT NULL DEFAULT 1,
    first_step TEXT NOT NULL, is_sample INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE pathway_skills (
    pathway_id TEXT NOT NULL REFERENCES money_pathways(pathway_id),
    skill TEXT NOT NULL, PRIMARY KEY (pathway_id, skill)
);
CREATE TABLE missions (
    mission_id TEXT PRIMARY KEY, pillar TEXT NOT NULL CHECK (pillar IN
      ('money','proof','network','access','skill')),
    title TEXT NOT NULL, detail TEXT NOT NULL,
    minutes INTEGER NOT NULL, proof_points INTEGER NOT NULL,
    min_day INTEGER NOT NULL DEFAULT 1
);
CREATE INDEX idx_opp_deadline ON opportunities(deadline);
CREATE INDEX idx_opp_category ON opportunities(category);
CREATE INDEX idx_opp_skills_skill ON opportunity_skills(skill);
CREATE INDEX idx_path_skills_skill ON pathway_skills(skill);
