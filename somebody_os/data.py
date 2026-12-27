"""Seed data for SOMEBODY OS.

All opportunities/pathways are SAMPLE data for demonstrating the matching
engine. Amounts are labelled estimates, never promises. A production version
would ingest verified listings; the schema and ranking would not change.
"""
from __future__ import annotations

AS_OF = "2026-12-28"

# title, org, category, location, remote, deadline, amount, label,
# min_edu, min_age, max_age, women_focus, effort_h, proof, access, skills
_OPPS = [
 ("Data Analyst, Early Careers", "Sample Fintech Co", "job", "Bengaluru", 0, "2027-01-18", 1200000, "₹12 LPA sample CTC", 3, 20, 30, 0, 6, 8, 7, ["python","sql","excel"]),
 ("Business Analyst Associate", "Sample HealthTech", "job", "Hyderabad", 0, "2027-01-25", 1000000, "₹10 LPA sample CTC", 3, 20, 32, 0, 6, 7, 6, ["sql","excel","communication"]),
 ("Remote Python Intern", "Sample AI Startup", "gig", "Remote", 1, "2027-01-10", 40000, "₹40k/mo sample stipend", 3, 18, 30, 0, 4, 9, 6, ["python","git"]),
 ("Women in STEM Scholarship", "Sample Foundation", "scholarship", "Remote", 1, "2027-02-01", 200000, "₹2L sample award", 3, 17, 28, 1, 5, 8, 8, ["writing","research"]),
 ("Masters Research Fellowship", "Sample Institute", "fellowship", "Bengaluru", 0, "2027-01-31", 600000, "₹50k/mo sample", 5, 21, 32, 0, 10, 10, 9, ["research","python","writing"]),
 ("Founder Grant for Women", "Sample Impact Fund", "grant", "Remote", 1, "2027-03-01", 500000, "₹5L sample grant", 2, 18, 45, 1, 12, 9, 9, ["business","writing","communication"]),
 ("National Data Hackathon", "Sample Tech Fest", "competition", "Remote", 1, "2027-01-15", 100000, "₹1L sample prize", 2, 16, 35, 0, 16, 10, 7, ["python","sql","presentation"]),
 ("Startup Summit Ambassador", "Sample Summit", "event", "Bengaluru", 0, "2027-01-08", 0, "Access + travel sample", 2, 18, 35, 0, 3, 6, 10, ["communication","social media"]),
 ("Content Creator Cohort", "Sample Media House", "gig", "Remote", 1, "2027-01-20", 60000, "₹60k/mo sample", 2, 18, 40, 1, 4, 8, 8, ["video","writing","social media"]),
 ("SQL Tutor, Weekend Batch", "Sample EdTech", "gig", "Remote", 1, "2027-01-12", 25000, "₹25k/mo sample", 3, 19, 45, 0, 2, 6, 4, ["sql","teaching"]),
 ("Power BI Freelance Dashboard", "Sample Agency", "gig", "Remote", 1, "2027-01-14", 75000, "₹75k sample project", 3, 19, 45, 0, 3, 9, 5, ["power bi","sql","excel"]),
 ("Young Leaders Fellowship", "Sample Policy Org", "fellowship", "Delhi", 0, "2027-02-15", 360000, "₹30k/mo sample", 3, 20, 30, 0, 8, 8, 10, ["writing","research","communication"]),
 ("AI Product Intern", "Sample SaaS Co", "job", "Remote", 1, "2027-01-22", 60000, "₹60k/mo sample stipend", 3, 19, 30, 0, 5, 9, 7, ["python","product","communication"]),
 ("Design Portfolio Grant", "Sample Design Fund", "grant", "Remote", 1, "2027-02-20", 150000, "₹1.5L sample grant", 2, 18, 40, 0, 6, 9, 6, ["design","video"]),
 ("Anchoring: Tech Conference", "Sample Events Co", "event", "Hyderabad", 0, "2027-01-28", 50000, "₹50k sample fee", 2, 18, 45, 0, 3, 7, 10, ["anchoring","communication"]),
 ("Research Assistant, Physics", "Sample University Lab", "job", "Surathkal", 0, "2027-01-30", 45000, "₹45k/mo sample", 5, 21, 35, 0, 5, 9, 7, ["research","python","physics"]),
 ("Scholarship: First-Gen Students", "Sample Trust", "scholarship", "Remote", 1, "2027-02-10", 100000, "₹1L sample award", 2, 16, 28, 0, 4, 7, 6, ["writing"]),
 ("Remote Data Annotation Lead", "Sample AI Co", "gig", "Remote", 1, "2027-01-09", 80000, "₹80k/mo sample", 3, 19, 45, 0, 3, 6, 5, ["excel","communication","python"]),
 ("Women Founders Demo Day", "Sample Accelerator", "event", "Bengaluru", 0, "2027-02-05", 0, "Investor access sample", 2, 18, 50, 1, 6, 9, 10, ["business","presentation"]),
 ("Excel Automation Freelance", "Sample Ops Agency", "gig", "Remote", 1, "2027-01-16", 40000, "₹40k sample project", 2, 18, 50, 0, 3, 8, 4, ["excel","python"]),
 ("Campus Ambassador, Fintech", "Sample Fintech Co", "event", "Remote", 1, "2027-01-11", 20000, "₹20k/mo sample", 2, 17, 28, 0, 2, 6, 7, ["social media","communication"]),
 ("Graduate Trainee, Analytics", "Sample Bank", "job", "Mumbai", 0, "2027-02-01", 900000, "₹9 LPA sample CTC", 3, 20, 28, 0, 7, 7, 7, ["sql","excel","statistics"]),
 ("Statistics Tutoring, Online", "Sample Tutoring Co", "gig", "Remote", 1, "2027-01-13", 30000, "₹30k/mo sample", 3, 19, 50, 0, 2, 6, 4, ["statistics","teaching"]),
 ("Open Source Fellowship", "Sample OSS Fund", "fellowship", "Remote", 1, "2027-03-15", 240000, "₹20k/mo sample", 3, 18, 40, 0, 8, 10, 8, ["python","git"]),
 ("Business Plan Competition", "Sample B-School", "competition", "Remote", 1, "2027-01-26", 200000, "₹2L sample prize", 2, 17, 35, 0, 10, 9, 8, ["business","presentation","excel"]),
 ("Social Media Manager, D2C", "Sample D2C Brand", "job", "Remote", 1, "2027-01-19", 700000, "₹7 LPA sample CTC", 2, 19, 40, 0, 4, 7, 6, ["social media","video","writing"]),
 ("Video Editor, Creator Studio", "Sample Studio", "gig", "Remote", 1, "2027-01-17", 55000, "₹55k/mo sample", 2, 18, 40, 0, 3, 8, 6, ["video","design"]),
 ("Home Baker Marketplace Cohort", "Sample Food Platform", "gig", "Remote", 1, "2027-02-01", 35000, "₹35k/mo sample sales", 1, 18, 55, 1, 4, 7, 5, ["cooking","business","social media"]),
 ("Tailoring & Boutique Grant", "Sample Women Fund", "grant", "Remote", 1, "2027-02-25", 100000, "₹1L sample grant", 1, 18, 55, 1, 5, 7, 5, ["tailoring","business"]),
 ("Customer Success Associate", "Sample SaaS Co", "job", "Bengaluru", 0, "2027-01-24", 800000, "₹8 LPA sample CTC", 3, 20, 35, 0, 5, 6, 7, ["communication","excel"]),
 ("Quant Research Intern", "Sample Trading Firm", "job", "Mumbai", 0, "2027-01-21", 150000, "₹1.5L/mo sample stipend", 4, 20, 30, 0, 8, 10, 8, ["python","statistics","physics"]),
 ("Science Writing Fellowship", "Sample Science Media", "fellowship", "Remote", 1, "2027-02-12", 300000, "₹25k/mo sample", 4, 20, 40, 0, 6, 9, 8, ["writing","research","physics"]),
 ("Hackathon: Women in Tech", "Sample Tech Community", "competition", "Bengaluru", 0, "2027-01-29", 150000, "₹1.5L sample prize", 2, 17, 40, 1, 14, 10, 9, ["python","presentation"]),
 ("Grant Writing Freelance", "Sample NGO Network", "gig", "Remote", 1, "2027-01-23", 45000, "₹45k sample project", 3, 20, 50, 0, 4, 8, 6, ["writing","research"]),
 ("Operations Analyst", "Sample Logistics Co", "job", "Hyderabad", 0, "2027-02-03", 850000, "₹8.5 LPA sample CTC", 3, 20, 35, 0, 6, 7, 6, ["excel","sql","communication"]),
 ("Product Design Intern", "Sample Fintech Co", "job", "Remote", 1, "2027-01-27", 50000, "₹50k/mo sample stipend", 3, 19, 32, 0, 5, 9, 7, ["design","product"]),
 ("Spoken English Coach", "Sample EdTech", "gig", "Remote", 1, "2027-01-15", 28000, "₹28k/mo sample", 2, 19, 50, 0, 2, 6, 4, ["teaching","communication"]),
 ("Bookkeeping for Small Shops", "Sample Accounting Co", "gig", "Remote", 1, "2027-01-18", 32000, "₹32k/mo sample", 2, 19, 55, 0, 3, 6, 4, ["excel","accounting"]),
 ("Climate Innovation Challenge", "Sample Climate Fund", "competition", "Remote", 1, "2027-03-01", 500000, "₹5L sample prize", 3, 18, 40, 0, 12, 10, 9, ["research","business","presentation"]),
 ("Youth Summit Delegate", "Sample Youth Forum", "event", "Delhi", 0, "2027-02-18", 0, "Funded access sample", 2, 18, 30, 0, 5, 7, 10, ["writing","communication"]),
 ("ML Engineer, Early Careers", "Sample AI Co", "job", "Bengaluru", 0, "2027-02-08", 1800000, "₹18 LPA sample CTC", 4, 21, 32, 0, 9, 10, 8, ["python","statistics","git"]),
 ("Research Grant, Small Teams", "Sample Science Fund", "grant", "Remote", 1, "2027-03-10", 400000, "₹4L sample grant", 4, 20, 45, 0, 10, 10, 8, ["research","writing","python"]),
 ("Podcast Host Cohort", "Sample Audio Platform", "gig", "Remote", 1, "2027-02-02", 40000, "₹40k/mo sample", 2, 18, 45, 1, 4, 8, 8, ["anchoring","communication","video"]),
 ("Sales Associate, Remote", "Sample EdTech", "job", "Remote", 1, "2027-01-20", 600000, "₹6 LPA sample CTC", 2, 19, 40, 0, 4, 5, 5, ["communication","business"]),
 ("Data Entry to Analyst Bridge", "Sample BPO", "job", "Remote", 1, "2027-01-14", 420000, "₹4.2 LPA sample CTC", 2, 18, 45, 0, 3, 5, 4, ["excel","communication"]),
 ("Scholarship: Rural Women", "Sample Rural Trust", "scholarship", "Remote", 1, "2027-02-22", 75000, "₹75k sample award", 1, 16, 35, 1, 4, 7, 6, ["writing"]),
 ("Fellowship: Public Policy", "Sample Policy Institute", "fellowship", "Delhi", 0, "2027-03-05", 480000, "₹40k/mo sample", 3, 21, 35, 0, 9, 9, 10, ["research","writing"]),
 ("UI Design Freelance Sprint", "Sample Agency", "gig", "Remote", 1, "2027-01-25", 90000, "₹90k sample project", 2, 18, 45, 0, 4, 9, 5, ["design"]),
]

# title, type, low, high, hours/mo, min_edu, women, remote, first step, skills
_PATHWAYS = [
 ("Weekend SQL tutoring", "gig", 12000, 30000, 24, 3, 0, 1, "List one free demo class today", ["sql","teaching"]),
 ("Power BI dashboard freelance", "gig", 20000, 75000, 30, 3, 0, 1, "Publish one sample dashboard", ["power bi","sql"]),
 ("Excel automation for shops", "gig", 8000, 40000, 20, 2, 0, 1, "Offer one shop a free sheet fix", ["excel","python"]),
 ("Scholarship application sprint", "scholarship", 5000, 25000, 8, 2, 1, 1, "Shortlist 5 scholarships this week", ["writing","research"]),
 ("Government scheme check", "scheme", 1000, 6000, 3, 1, 1, 1, "Check eligibility on official portal", []),
 ("Unused subscription audit", "saving", 500, 3000, 2, 1, 0, 1, "List every auto-debit today", []),
 ("Refund & cashback recovery", "refund", 500, 5000, 4, 1, 0, 1, "Check failed payments and refunds", []),
 ("Sell unused items", "selling", 2000, 15000, 6, 1, 0, 1, "Photograph 10 items this weekend", ["social media"]),
 ("Short-form video editing", "gig", 15000, 60000, 40, 2, 0, 1, "Edit 3 sample reels for creators", ["video"]),
 ("Content writing retainers", "gig", 10000, 45000, 35, 2, 0, 1, "Pitch 10 founders with 2 samples", ["writing"]),
 ("Python automation gigs", "gig", 20000, 90000, 35, 3, 0, 1, "Ship one automation demo publicly", ["python"]),
 ("Data annotation & AI training", "gig", 15000, 60000, 60, 3, 0, 1, "Apply to 3 platforms, no fees", ["excel","communication"]),
 ("Home food pre-orders", "selling", 8000, 35000, 45, 1, 1, 0, "Take 10 pre-orders in your building", ["cooking","social media"]),
 ("Tailoring alterations", "gig", 6000, 25000, 40, 1, 1, 0, "Price card + WhatsApp catalogue", ["tailoring"]),
 ("Spoken English batches", "gig", 8000, 28000, 30, 2, 0, 1, "Run one free speaking circle", ["teaching","communication"]),
 ("Bookkeeping retainers", "gig", 10000, 32000, 35, 2, 0, 1, "Offer monthly sheet to 5 shops", ["excel","accounting"]),
 ("Anchoring local events", "gig", 5000, 50000, 12, 2, 0, 0, "Send a 60-second anchor reel", ["anchoring","communication"]),
 ("Grant writing support", "gig", 15000, 60000, 30, 3, 0, 1, "Rewrite one NGO concept note free", ["writing","research"]),
 ("Design sprints for startups", "gig", 20000, 90000, 40, 2, 0, 1, "Redesign one landing page publicly", ["design"]),
 ("Statistics exam coaching", "gig", 10000, 35000, 28, 3, 0, 1, "Post a 7-day revision plan", ["statistics","teaching"]),
 ("Resume & LinkedIn makeovers", "gig", 6000, 30000, 20, 2, 0, 1, "Do 3 free makeovers for testimonials", ["writing","communication"]),
 ("Social media for local brands", "gig", 12000, 50000, 40, 2, 0, 1, "Audit 5 local brand pages free", ["social media","video"]),
 ("Research assistance", "gig", 15000, 50000, 40, 4, 0, 1, "Email 10 labs with one-page proof", ["research","python"]),
 ("Translation Hindi-English", "gig", 8000, 30000, 35, 2, 0, 1, "Translate 3 public posts as samples", ["writing","communication"]),
 ("Voice-over micro gigs", "gig", 5000, 25000, 18, 2, 0, 1, "Record a 30-second voice reel", ["anchoring","communication"]),
 ("Notion/ops setup for teams", "gig", 12000, 45000, 25, 2, 0, 1, "Build one public ops template", ["excel","product"]),
 ("Competition prize pipeline", "gig", 0, 40000, 20, 2, 0, 1, "Enter one competition every month", ["presentation","business"]),
 ("Bank fee & interest audit", "saving", 300, 2500, 2, 1, 0, 1, "Compare account fees and interest", []),
 ("Hostel/roommate cost split", "saving", 2000, 8000, 3, 1, 0, 0, "Renegotiate one fixed cost", []),
 ("Digital product: templates", "selling", 2000, 30000, 15, 2, 0, 1, "Publish one useful template", ["excel","design"]),
 ("Digital product: study notes", "selling", 1500, 20000, 12, 2, 0, 1, "Package your best notes", ["writing","teaching"]),
 ("Affiliate-free referral audits", "gig", 3000, 15000, 10, 2, 0, 1, "Audit friends' subscriptions ethically", ["communication"]),
 ("Women founder micro-grants", "scholarship", 5000, 30000, 10, 2, 1, 1, "Apply to 2 micro-grants monthly", ["business","writing"]),
 ("Fellowship stipend pipeline", "scholarship", 10000, 50000, 12, 3, 0, 1, "Track 10 fellowships with deadlines", ["research","writing"]),
 ("Campus ambassador stipends", "gig", 5000, 20000, 16, 2, 0, 1, "Apply to 5 ambassador programs", ["social media","communication"]),
 ("Local business WhatsApp setup", "gig", 8000, 35000, 25, 1, 0, 0, "Set up catalogue for one shop free", ["business","communication"]),
]

_MISSION_TEMPLATES = {
 "money": [
  ("List every rupee you can claim", "Scholarships, refunds, schemes, deposits: write them all in one page."),
  ("Apply to one money pathway", "Submit the highest-fit application. Done beats perfect."),
  ("Pitch one paid skill", "Message 5 people who could pay for your strongest skill."),
  ("Audit your subscriptions", "Cancel or pause one leak today."),
  ("Price your first offer", "Write the offer, price, and delivery time in 5 lines."),
  ("Follow up on money owed", "One polite follow-up to whoever owes you money or a reply."),
  ("Enter one prize pipeline", "Competition, grant, or hackathon: register today."),
  ("Sell one unused thing", "Photograph, list, and share it."),
  ("Negotiate one cost down", "Rent, fees, tools: ask once, politely, with a reason."),
  ("Send 5 paid-work pitches", "Short, specific, proof attached."),
  ("Apply to one scholarship/grant", "Reuse your proof portfolio; tailor the first paragraph."),
  ("Review your money map", "Kill what is not working, double down on what replied."),
 ],
 "proof": [
  ("Publish one proof artifact", "Project, post, dashboard, or write-up. Public proof compounds."),
  ("Upgrade your best project README", "Problem, result, screenshot, how to run."),
  ("Post your build in public", "What you made, what broke, what you learned."),
  ("Turn work into a case study", "Before, after, numbers, lesson."),
  ("Record a 60-second demo", "Show the thing working. Faces build trust."),
  ("Collect one testimonial", "Ask someone you helped for two lines."),
  ("Ship a tiny useful tool", "One page, one job, real users in mind."),
  ("Write your origin story", "Nobody to somebody: 300 honest words."),
  ("Add metrics to your resume", "Every bullet gets a number or gets cut."),
  ("Open-source one improvement", "A real PR or a public repo update."),
  ("Teach one thing publicly", "A thread, reel, or session. Teaching is proof."),
  ("Assemble your proof portfolio", "One link that shows money, skill, and access proof."),
 ],
 "network": [
  ("Message one person ahead of you", "Specific question, no begging, proof attached."),
  ("Reconnect with one old contact", "Share what you are building now."),
  ("Join one serious community", "Where your future rooms already gather."),
  ("Help one person for free", "Small, fast, memorable."),
  ("Ask for one introduction", "Name the person and why it helps both sides."),
  ("Comment with substance x5", "Be visible where decision-makers read."),
  ("Find your accountability partner", "One person, weekly check-in, no excuses."),
  ("Email one professor/mentor", "One question their work uniquely answers."),
  ("Share someone else's work", "Generosity is network infrastructure."),
  ("Book one 20-minute call", "Agenda sent in advance."),
  ("Map your 10-person room", "Who must know your name in 12 months?"),
  ("Thank three people publicly", "Gratitude travels further than requests."),
 ],
 "access": [
  ("Apply to one room you fear", "Summit, fellowship, demo day: apply before you feel ready."),
  ("Register for one elite event", "Free, funded, ambassador, or volunteer route."),
  ("Pitch yourself as a speaker", "One talk title, three bullet outcomes."),
  ("Ask for a backstage role", "Volunteer where the important people are."),
  ("Enter one competition", "Prizes are access with a deadline."),
  ("Apply for one fellowship", "Stipend plus room plus signal."),
  ("Request a press/creator pass", "Your content is your credential."),
  ("Join one founder circle", "Online counts. Show up weekly."),
  ("Visit one campus/company open day", "Physical rooms change trajectories."),
  ("Apply to one ambassador program", "Access often pays in rooms, not cash."),
  ("Nominate yourself for an award", "Nobody nominates nobodies. Do it yourself."),
  ("Plan your next city room", "Bengaluru, Hyderabad, Delhi, or global: pick the room."),
 ],
 "skill": [
  ("Deep work: core skill 90 min", "Phone away. One hard problem."),
  ("Learn one money skill", "SQL, sales, editing, writing: pick what pays."),
  ("Rebuild a tutorial from scratch", "No copying. Prove you understand."),
  ("Solve 5 interview questions", "Out loud, timed, recorded."),
  ("Read one great operator", "Founder letters beat motivational quotes."),
  ("Practice your pitch x10", "30 seconds: who, problem, proof, ask."),
  ("Learn one AI workflow", "Automate one boring hour of your week."),
  ("Study one rich person's system", "Staff, network, access: copy the structure."),
  ("Write 500 words", "Clear writing is clear thinking."),
  ("Build one spreadsheet model", "Money, growth, or decisions: model it."),
  ("Teach-back session", "Explain today's learning to a friend."),
  ("Weekly review and reset", "Wins, leaks, next week's three missions."),
 ],
}

PROFILES = {
 "meera": dict(name="Meera (sample)", age=21, gender="female",
   location="Bengaluru", education="MSc Physics (pursuing)", education_level=5,
   income_goal_monthly_inr=100000, current_income_monthly_inr=0,
   hours_per_day=3, dream="Build a company and put women on global stages",
   projects_count=3, network_count=40, events_count=2,
   skills=["python","sql","power bi","excel","research","writing","communication"]),
 "aarav": dict(name="Aarav (sample)", age=19, gender="male",
   location="Indore", education="BSc (pursuing)", education_level=3,
   income_goal_monthly_inr=50000, current_income_monthly_inr=5000,
   hours_per_day=2, dream="First tech job and support my family",
   projects_count=1, network_count=15, events_count=0,
   skills=["python","excel","communication"]),
 "sana": dict(name="Sana (sample)", age=26, gender="female",
   location="Lucknow", education="BA", education_level=3,
   income_goal_monthly_inr=60000, current_income_monthly_inr=8000,
   hours_per_day=4, dream="Financial independence from home",
   projects_count=0, network_count=25, events_count=0,
   skills=["cooking","social media","communication","writing"]),
 "kabir": dict(name="Kabir (sample)", age=23, gender="male",
   location="Pune", education="BDes", education_level=3,
   income_goal_monthly_inr=120000, current_income_monthly_inr=30000,
   hours_per_day=3, dream="Design studio of my own",
   projects_count=5, network_count=80, events_count=4,
   skills=["design","video","social media","business"]),
}


def seed_rows():
    opps, opp_skills = [], []
    for i, o in enumerate(_OPPS, 1):
        oid = f"OPP{i:03d}"
        opps.append(dict(zip(
            ["title","org","category","location","is_remote","deadline",
             "amount_inr","amount_label","min_education_level","min_age",
             "max_age","women_focus","effort_hours","proof_value",
             "access_value"], o[:15]), opportunity_id=oid, is_sample=1))
        opp_skills += [{"opportunity_id": oid, "skill": s} for s in o[15]]
    pathways, path_skills = [], []
    for i, p in enumerate(_PATHWAYS, 1):
        pid = f"PATH{i:03d}"
        pathways.append(dict(zip(
            ["title","pathway_type","est_monthly_low_inr",
             "est_monthly_high_inr","effort_hours_month",
             "min_education_level","women_focus","is_remote","first_step"],
            p[:9]), pathway_id=pid, is_sample=1))
        path_skills += [{"pathway_id": pid, "skill": s} for s in p[9]]
    missions = []
    for pillar, items in _MISSION_TEMPLATES.items():
        for i, (title, detail) in enumerate(items, 1):
            missions.append({
                "mission_id": f"{pillar[:3].upper()}{i:02d}", "pillar": pillar,
                "title": title, "detail": detail,
                "minutes": 30 + (i % 4) * 15,
                "proof_points": 3 + (i % 5), "min_day": 1 + (i - 1) * 2})
    return opps, opp_skills, pathways, path_skills, missions
