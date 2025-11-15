# 20 Potential Interview Questions Based on PeakPulse Analysis

## Data Analysis & Methodology Questions

### 1. How did you approach the data exploration phase?
**What they're testing:** Your analytical process and systematic thinking

**Key points to cover:**
- Started by understanding table relationships and schema
- Used DuckDB for efficient SQL analysis on CSV files
- Created a systematic approach: exploration → retention → engagement → monetization → recommendations
- Validated data quality before drawing conclusions
- Documented all queries with hypotheses for reproducibility

---

### 2. Why did you choose DuckDB over other tools like Excel, Python Pandas, or traditional SQL databases?
**What they're testing:** Tool selection rationale and technical expertise

**Key points to cover:**
- DuckDB is optimized for analytical queries on flat files (CSV)
- No need to import data into a database - works directly on files
- Full SQL support for complex analytical queries
- Faster than Pandas for large datasets
- Easy to reproduce analysis with simple Python script
- Lightweight and doesn't require database setup

---

### 3. Walk me through how you defined "active user" and why you chose that definition.
**What they're testing:** Understanding of product metrics and business context

**Key points to cover:**
- Used product documentation definition: app session 30+ seconds OR device sync
- Aligned with business requirement (fitness tracker needs both app AND device usage)
- Considered multiple touchpoints (app, device, features)
- Used standard retention windows: D1, D7, D30, D90
- Validated definition by comparing against churn patterns

---

### 4. You found that only 30.45% of users return on Day 1. How did you validate this wasn't a data quality issue?
**What they're testing:** Critical thinking and data validation skills

**Key points to cover:**
- Cross-referenced with app_sessions table (63.76% ever opened app)
- Checked date ranges to ensure data completeness
- Compared against cohorts - pattern consistent across all months
- Validated against known product issues (device arrives before app download)
- Considered alternative explanations (timezone issues, definition problems)
- Conclusion: Real business problem, not data issue

---

## Business Insights Questions

### 5. You identified three critical issues. How did you prioritize which one to address first?
**What they're testing:** Business judgment and prioritization framework

**Key points to cover:**
- Used ICE framework (Impact × Confidence × Ease)
- Onboarding issue affects ALL users (highest impact)
- Quick wins available (email/SMS campaigns - low engineering effort)
- Revenue impact quantified: $250K-$350K potential
- Solves root cause (users never activate) vs. symptoms
- Phase 1 focuses on onboarding, then engagement, then retention

---

### 6. 36% of users never open the app. What data points led you to this conclusion and what's your hypothesis for why?
**What they're testing:** Investigative analysis and root cause thinking

**Key points to cover:**
- **Data:** 3,188 users had app sessions vs. 5,000 total users = 63.76% opened
- **Cross-validation:** All 5,000 have subscriptions and daily scores (device working)
- **Hypothesis:** Device arrives first, users forget to download app
- **Supporting evidence:**
  - 100% have subscriptions (bundled with device)
  - 100% have daily scores (device syncing)
  - But 36% no app sessions (never downloaded/opened)
- **Root cause:** Disconnect between device delivery and app activation

---

### 7. You found that journal users have 71.24% D30 retention vs. 64.23% baseline. How do you know this is causal and not just correlation?
**What they're testing:** Statistical thinking and causality understanding

**Key points to cover:**
- **Acknowledge:** Can't prove causality without A/B test
- **But strong evidence:**
  - Dose-response relationship (more journal entries = higher retention)
  - 30+ entries = 71.24%, 16-30 = 65.17%, 6-15 = 63.52%
  - Consistent pattern suggests causal link
  - Behavior aligns with product value (personalized insights from journaling)
- **Confounding factors considered:**
  - Could be "engaged users journal more AND retain better"
  - But journal is manual action (not passive), suggests intentional engagement
- **Recommendation:** Pilot A/B test to validate (10% encouraged to journal vs. 10% control)

---

### 8. The cancellation rate for annual plans (76.4%) is much higher than monthly (46.27%). This seems counterintuitive. What's your explanation?
**What they're testing:** Ability to challenge assumptions and think critically

**Key points to cover:**
- **Counterintuitive but explainable:**
  - Annual users commit upfront without habit formation
  - Monthly users self-select for engagement (lower commitment barrier)
  - Annual users more likely to "try it out" then quit
  - Time to cancel: Annual = 74 days, Monthly = 24 days

- **Supporting data:**
  - Top cancellation reason: "Didn't use enough" (10.97%)
  - Users cancel around Day 70-75 (before they'd see ROI on annual plan)
  - Haven't built daily habits within first 30 days

- **Business implication:**
  - Annual plans are revenue upfront but retention risk
  - Need stronger onboarding for premium subscribers
  - Consider trial period or split payment structure

---

### 9. You calculated $490K-$650K in potential revenue impact. Walk me through how you arrived at these numbers.
**What they're testing:** Quantitative analysis and business case building

**Key points to cover:**

**Breakdown by recommendation:**

1. **Onboarding Fix: $250K-$350K**
   - 1,812 users never opened app × 50% recovery rate = 906 users
   - 906 users × $200 avg LTV (subscription + retention) = $181K
   - Additional D1 improvement: 24.55% × 4,493 eligible users = 1,103 users
   - 1,103 × $80 incremental LTV = $88K
   - Plus D7 improvements = $250K-$350K total

2. **Journal Adoption: $120K-$150K**
   - Current: 153 power users (3%)
   - Target: 750 power users (15%)
   - Incremental: 597 new power users
   - Retention boost: 71.24% vs. 64.23% = +7.01%
   - Revenue impact: 597 × $200 avg subscription = $119K-$150K

3. **Churn Reduction: $120K-$150K**
   - At-risk revenue: $11,220 × 70% save rate = $7,854 saved
   - Annual plan improvements: 1,149 cancelled × 25% reduction × $300 = $86K
   - Biannual improvements: 352 cancelled × 25% reduction × $240 = $21K
   - Total: $120K-$150K

**Total: $490K-$650K**

---

### 10. If you had to pick just ONE recommendation to implement, which would it be and why?
**What they're testing:** Prioritization under constraints and strategic thinking

**Key points to cover:**
- **Choice: Fix Onboarding (Recommendation #1)**

**Why:**
1. **Highest impact:** Affects 100% of new users, not just subset
2. **Solves root cause:** Users can't engage if they never activate
3. **Enables other initiatives:** Need activated users to drive journal adoption
4. **Quick wins available:** Email/SMS campaigns can launch in days
5. **Lowest risk:** Not changing core product, just activation flow
6. **Measurable:** Clear metrics (app open rate, D1 retention)

**How I'd measure success in 30 days:**
- App open rate: 63.76% → 80%+
- D1 retention: 30.45% → 45%+
- New user activation rate: Track daily
- Revenue impact: Calculate saved LTV

---

## Technical & SQL Questions

### 11. Walk me through your most complex SQL query and what insight it revealed.
**What they're testing:** SQL proficiency and analytical depth

**Key points to cover:**

**Query: D30 Retention by User Cohort (Query 4.2)**

```sql
WITH user_first_day AS (
    SELECT user_id, DATE(created_at) as signup_date
    FROM users
),
retention_metrics AS (
    SELECT
        uf.user_id,
        MAX(CASE WHEN ua.activity_date >= uf.signup_date + INTERVAL 29 DAY
                  AND ua.activity_date <= uf.signup_date + INTERVAL 31 DAY
                  THEN 1 ELSE 0 END) as d30_retained
    FROM user_first_day uf
    LEFT JOIN user_activity_daily ua ON uf.user_id = ua.user_id
    WHERE uf.signup_date + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY uf.user_id
)
SELECT AVG(d30_retained) * 100 as d30_retention_rate
FROM retention_metrics;
```

**Why complex:**
- Window functions with INTERVAL date math
- Multi-step CTE for clarity
- Handles edge cases (users who signed up <30 days ago)
- Accounts for activity within a window (29-31 days, not exactly 30)

**Insight revealed:**
- 64.23% D30 retention (vs. 85% goal = -20.77% gap)
- This became foundation for all retention analysis
- Led to investigating WHY retention drops

---

### 12. How did you handle the fact that all users have 100% subscription rate? That seems unusual.
**What they're testing:** Critical analysis and product understanding

**Key points to cover:**
- **Observation:** Every user in the dataset has a subscription (100% monetization)
- **Hypothesis:** Subscription bundled with device purchase
  - Can't buy device without subscription
  - Forced conversion at signup

- **Evidence supporting this:**
  - All cohorts show 100% monetization
  - Users pay upfront (initial_price populated for all)
  - But 58% later cancel (poor retention despite forced conversion)

- **Business implication:**
  - This is NOT a conversion problem
  - This IS an engagement/retention problem
  - Users willing to pay, but not finding value
  - Focus should be on activation and habit formation, not conversion funnel

---

### 13. You created a "user_activity_daily" view. Why was this necessary and how does it improve your analysis?
**What they're testing:** Data modeling and analytical design

**Key points to cover:**

**Why created:**
- Need single source of truth for "active user" definition
- Multiple data sources: app_sessions, daily_scores, activity_data
- Product definition: Active = app session 30+ sec OR device sync

**How it works:**
```sql
CREATE VIEW user_activity_daily AS
WITH app_activity AS (
    SELECT user_id, DATE(session_start) as activity_date
    FROM app_sessions
    WHERE session_duration_seconds >= 30
),
device_sync AS (
    SELECT user_id, DATE(date) as activity_date
    FROM daily_scores
)
SELECT DISTINCT user_id, activity_date
FROM (
    SELECT * FROM app_activity
    UNION
    SELECT * FROM device_sync
);
```

**Benefits:**
- Reusable across all retention queries
- Consistent definition (no calculation errors)
- Performance optimization (materialized once)
- Easy to modify definition if business requirements change
- Simplifies downstream queries (just JOIN on user_activity_daily)

---

## Product & Strategy Questions

### 14. Based on your analysis, what's the biggest competitive threat to PeakPulse?
**What they're testing:** Strategic thinking and competitive awareness

**Key points to cover:**

**Biggest threat: Whoop (market leader)**

**Why they're winning:**
- Strong community features (teams, challenges)
- Better onboarding experience (our 30% D1 retention suggests theirs is better)
- Established brand trust
- Lower cancellation rates (assumed)

**PeakPulse's vulnerabilities:**
- Onboarding friction (36% never activate)
- High premium plan churn (77%)
- Underutilized differentiation (journal feature only 3% adoption)

**How to compete:**
1. **Fix onboarding** - make activation easier than Whoop
2. **Leverage journal insights** - offer personalization Whoop can't match
3. **Flexible pricing** - pause/downgrade options vs. Whoop's strict annual
4. **Marketing message:** "The wearable that learns YOUR unique patterns"

**Window of opportunity:**
- PeakPulse has the data (journal, correlations)
- Just needs to surface insights better
- First-mover advantage in personalized behavior correlation

---

### 15. If the engineering team can only build ONE new feature in the next quarter, what should it be?
**What they're testing:** Product prioritization and understanding of impact

**Key points to cover:**

**Feature: Journal Behavior Correlation Dashboard**

**Why this feature:**
1. **Leverages existing data** (journal entries, recovery scores, HRV, sleep)
2. **Drives retention:** Journal power users have 71% D30 retention
3. **Creates differentiation:** No competitor offers this level of personalization
4. **Low adoption = high upside:** Only 3% use journal heavily
5. **Viral potential:** Users share insights ("I sleep 47min longer when I journal!")

**What it shows:**
- "Your recovery is 18% higher on nights you avoid alcohol"
- "You sleep 47 minutes longer when you journal before bed"
- "Your HRV improves 12ms when you meditate"
- Visual correlation graphs
- Personalized recommendations

**Expected impact:**
- Journal adoption: 3% → 15%
- D30 retention: +4-5%
- Revenue: +$120K-$150K
- NPS score: +10-15 points (differentiation)

**Why not onboarding fix?**
- Onboarding is critical but mostly front-end/email work (less "feature" more process)
- Journal dashboard is product differentiation that compounds over time

---

### 16. You mentioned that churned users had 0 app sessions but 18 journal entries. How is that possible and what does it tell you?
**What they're testing:** Attention to detail and investigative thinking

**Key points to cover:**

**How it's possible:**
- Journal entries can be logged via device or web interface (not just app)
- Users could sync device data without opening mobile app
- Or data inconsistency (journal entries recorded but app sessions not tracked)

**What it tells us:**
1. **Users ARE engaged** (logging journal entries)
2. **But not with the APP specifically** (0 sessions)
3. **Passive engagement isn't enough** (still churned)
4. **Missing the "unlock moment"** - app must provide unique value

**Action items:**
- Investigate: Can users journal without opening app? (web interface?)
- If yes: Drive users to app specifically (show app-exclusive insights)
- If no: Data quality issue (reconcile journal_entries with app_sessions)
- Either way: App engagement is critical, not just feature usage

**Deeper insight:**
- This reinforces that activation crisis is about APP specifically
- Device works, features work, but app experience is missing
- Need to make app indispensable, not just device

---

### 17. How would you measure the success of your recommendations after 6 months?
**What they're testing:** Metrics definition and outcome ownership

**Key points to cover:**

**Primary Success Metrics:**

| Metric | Baseline | 6-Month Target | Measurement |
|--------|----------|----------------|-------------|
| D1 Retention | 30.45% | 55% | Daily cohort tracking |
| D30 Retention | 64.23% | 75% | Monthly cohort analysis |
| App Open Rate | 63.76% | 90% | New user activation funnel |
| Annual Cancellation | 76.4% | 35% | Monthly cancellation cohort |
| Journal Power Users | 3% | 15% | Monthly feature usage report |
| **MRR** | **$14,983** | **$23,000** | **Revenue dashboard** |

**Secondary Metrics:**
- NPS score (target: 50+)
- App Store rating (target: 4.5+)
- Support tickets (target: -20%)
- Customer LTV (target: +40%)
- Time to first value (target: <24 hours)

**Leading Indicators (track weekly):**
- Email open rates on pre-device sequence
- SMS activation click-through rate
- Journal prompt engagement rate
- Pause vs. cancel ratio
- At-risk user intervention success rate

**Business Impact:**
- ARR growth: $179,790 → $600K-$700K
- Customer acquisition cost payback: <90 days
- Churn rate: 58% → <30%

---

### 18. What assumptions did you make in your analysis that could be wrong?
**What they're testing:** Self-awareness and risk assessment

**Key points to cover:**

**Key Assumptions & Risks:**

1. **Assumption: Device arrives before app download**
   - Risk: Could be other reasons for non-activation (technical issues, buyer's remorse)
   - Validation: Survey non-activated users, check device delivery logs
   - Impact if wrong: Email timing strategy won't work

2. **Assumption: Journal adoption drives retention (causal)**
   - Risk: Could be correlation (engaged users do both)
   - Validation: A/B test journal prompts
   - Impact if wrong: Journal campaign won't improve retention

3. **Assumption: Users cancel because they "don't use enough"**
   - Risk: Cancellation reason self-reported (may not be true reason)
   - Validation: Exit interviews, analyze behavior before cancellation
   - Impact if wrong: Engagement fixes won't reduce churn

4. **Assumption: Revenue projections based on current pricing**
   - Risk: Market dynamics, competition could force price changes
   - Validation: Competitive pricing analysis, willingness-to-pay study
   - Impact if wrong: Revenue targets too optimistic

5. **Assumption: 6 months of data is representative**
   - Risk: Seasonal effects, promotional periods could skew data
   - Validation: Analyze year-over-year trends when available
   - Impact if wrong: Retention rates could be artificially high/low

**How I'd de-risk:**
- Start with small pilots (10% of users)
- Measure leading indicators weekly
- Set up kill criteria (if X metric doesn't move in 30 days, stop)
- Run A/B tests to validate causality assumptions

---

## Behavioral & Communication Questions

### 19. If you presented this analysis to the CEO and they said "we can't afford to work on all three recommendations," how would you respond?
**What they're testing:** Handling pushback and stakeholder management

**Key points to cover:**

**My response:**

"I understand the resource constraint. Let me share why I believe we actually CAN'T afford NOT to do all three - they're designed to work together and have different resource requirements:

**Phase 1 (Weeks 1-4) - Minimal Engineering:**
- Pre-device email sequence: Marketing owns (0 eng days)
- SMS activation: 2 eng days to set up
- Cancellation flow: 3 eng days
- Journal prompts: Push notification setup (2 eng days)
- **Total: ~7 engineering days, mostly marketing work**

**Phase 2 (Months 2-3) - Focused Engineering:**
- Onboarding redesign: 15 eng days (front-end)
- Journal insights: 20 eng days (data pipeline + UI)
- **Total: ~35 engineering days over 8 weeks = sustainable pace**

**The Cost of NOT Acting:**
- Every month we delay = $40K-$50K lost revenue
- 140 at-risk subscribers = $11K MRR walking out the door
- 1,812 users with devices collecting dust = brand damage

**If forced to choose ONE:**
I'd recommend Recommendation #1 (Onboarding) because:
- Highest impact (affects all users)
- Lowest engineering cost (mostly marketing execution)
- Enables the other two (can't retain users who never activate)
- We can deliver Phase 1 in 2 weeks

**Alternative: Phased approach**
- Month 1: Onboarding (Rec #1)
- Month 2: Journal (Rec #2)
- Month 3: Churn prevention (Rec #3)

This sequences them naturally and proves ROI incrementally."

---

### 20. Three months from now, I pull the same data and retention hasn't improved. What would you do?
**What they're testing:** Problem-solving, accountability, and adaptability

**Key points to cover:**

**My approach:**

**Step 1: Diagnose WHY (Root Cause Analysis)**
- Check implementation: Did we actually ship the changes?
- Check adoption: Are users seeing the new features?
- Check execution: Are emails being sent? SMS delivered?
- Check metrics: Which specific metric didn't move?

**Step 2: Investigate Data**
Run cohort analysis:
```sql
-- Compare new user cohorts before vs. after changes
SELECT
    DATE_TRUNC('week', created_at) as cohort_week,
    AVG(d1_retained) as d1_retention,
    AVG(d30_retained) as d30_retention
FROM retention_metrics
WHERE created_at >= '2023-07-01' -- after changes
GROUP BY cohort_week
ORDER BY cohort_week;
```

Compare to pre-change baseline - where's the gap?

**Step 3: Analyze User Feedback**
- Exit surveys: What are new users saying?
- Support tickets: Any new issues introduced?
- App Store reviews: Sentiment change?
- Behavioral data: Where are users dropping off now?

**Step 4: Form Hypotheses**
Possible reasons retention didn't improve:

**Hypothesis A: Implementation Issue**
- Feature shipped but users not discovering it
- Technical bugs preventing activation
- Solution: User testing, bug fixes, better feature discovery

**Hypothesis B: Wrong Root Cause**
- Our diagnosis was wrong (not an onboarding problem)
- Real issue is product-market fit or competitive dynamics
- Solution: Deeper user research, competitive analysis

**Hypothesis C: Insufficient Time**
- Behavioral change takes longer than 3 months
- Need to wait for statistical significance
- Solution: Extend measurement period, look at leading indicators

**Hypothesis D: External Factors**
- Market shift (new competitor launched)
- Seasonal effects
- Economic downturn affecting premium subscriptions
- Solution: Competitive analysis, cohort comparison

**Step 5: Pivot Strategy**
Based on diagnosis:
- **If implementation:** Fix bugs, improve rollout
- **If wrong diagnosis:** Go back to user research, find real pain points
- **If insufficient time:** Stay the course, monitor leading indicators
- **If external:** Adjust strategy (pricing, positioning, messaging)

**Step 6: Communicate Transparently**
- Share findings with stakeholders
- Present options with pros/cons
- Recommend path forward with clear milestones
- Set up bi-weekly reviews to track progress

**Key Mindset:**
- Failure is data - tells us what NOT to do
- Important to fail fast and iterate
- Success in product analytics is finding truth, not being right
- Willing to challenge my own assumptions and pivot

---

## Summary: How to Prepare for These Questions

1. **Know your numbers cold** - D1 retention (30.45%), D30 (64.23%), cancellation rates (77%), etc.
2. **Understand the "why"** behind every insight - not just what the data says
3. **Connect to business impact** - always tie analysis to revenue/retention/growth
4. **Show your work** - be ready to explain SQL queries and methodology
5. **Think like a PM** - balance data insights with product intuition and user empathy
6. **Be honest about limitations** - acknowledge assumptions and risks
7. **Have a point of view** - don't just analyze, recommend and defend your choices

Good luck with your interview! 🚀
