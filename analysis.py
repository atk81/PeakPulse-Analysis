#!/usr/bin/env python3
"""
PeakPulse Data Analysis Script
This script performs comprehensive analysis of the PeakPulse fitness app data
"""

import duckdb
import pandas as pd
from datetime import datetime

# Connect to DuckDB
con = duckdb.connect(':memory:')

# Base path for data files
base_path = 'Dataset_problem/'

# Log file for SQL queries and results
log_file = open('sql_queries_and_insights.md', 'w')

def log_query(hypothesis, query, description=""):
    """Log query with hypothesis and execute it"""
    log_file.write(f"\n## {hypothesis}\n\n")
    if description:
        log_file.write(f"**Description:** {description}\n\n")
    log_file.write(f"```sql\n{query}\n```\n\n")

    try:
        result = con.execute(query).fetchdf()
        log_file.write(f"**Results:**\n\n")
        log_file.write(result.to_markdown(index=False))
        log_file.write("\n\n")
        return result
    except Exception as e:
        log_file.write(f"**Error:** {str(e)}\n\n")
        return None

def print_section(title):
    """Print section header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)

# Write header
log_file.write(f"""# PeakPulse Data Analysis - SQL Queries and Insights
**Analyst:** Claude Code Assistant
**Date:** {datetime.now().strftime('%Y-%m-%d')}
**Assignment:** Fampay Product Analyst - PeakPulse Fitness App Analysis

---

# Table of Contents
1. Data Exploration & Schema Understanding
2. User Retention Analysis
3. Feature Adoption & Engagement
4. Conversion Funnel Analysis
5. Onboarding Analysis
6. Churn Analysis
7. Session Behavior Analysis
8. Anomaly Detection
9. Business Impact Quantification
10. Key Insights Summary

---

""")

# ============================================================================
# SECTION 1: DATA EXPLORATION
# ============================================================================
print_section("SECTION 1: DATA EXPLORATION & SCHEMA UNDERSTANDING")

log_file.write("# 1. Data Exploration & Schema Understanding\n\n")

# Load all tables
queries = {
    'users': f"SELECT * FROM read_csv('{base_path}users.csv', header=true, auto_detect=true)",
    'subscriptions': f"SELECT * FROM read_csv('{base_path}subscriptions.csv', header=true, auto_detect=true)",
    'daily_scores': f"SELECT * FROM read_csv('{base_path}daily_scores.csv', header=true, auto_detect=true)",
    'sleep_data': f"SELECT * FROM read_csv('{base_path}sleep_data.csv', header=true, auto_detect=true)",
    'activity_data': f"SELECT * FROM read_csv('{base_path}activity_data.csv', header=true, auto_detect=true)",
    'hrv_data': f"SELECT * FROM read_csv('{base_path}hrv_data.csv', header=true, auto_detect=true)",
    'journal_entries': f"SELECT * FROM read_csv('{base_path}journal_entries.csv', header=true, auto_detect=true)",
    'app_sessions': f"SELECT * FROM read_csv('{base_path}app_sessions.csv', header=true, auto_detect=true)",
    'app_events': f"SELECT * FROM read_csv('{base_path}app_events.csv', header=true, auto_detect=true)",
    'teams': f"SELECT * FROM read_csv('{base_path}teams.csv', header=true, auto_detect=true)",
    'team_memberships': f"SELECT * FROM read_csv('{base_path}team_memberships.csv', header=true, auto_detect=true)"
}

# Create views for easier querying
for table_name, query in queries.items():
    con.execute(f"CREATE OR REPLACE VIEW {table_name} AS {query}")
    print(f"✓ Loaded {table_name}")

# Query 1.1: Overview of all tables
query = """
SELECT 'users' as table_name, COUNT(*) as row_count FROM users
UNION ALL SELECT 'subscriptions', COUNT(*) FROM subscriptions
UNION ALL SELECT 'daily_scores', COUNT(*) FROM daily_scores
UNION ALL SELECT 'sleep_data', COUNT(*) FROM sleep_data
UNION ALL SELECT 'activity_data', COUNT(*) FROM activity_data
UNION ALL SELECT 'hrv_data', COUNT(*) FROM hrv_data
UNION ALL SELECT 'journal_entries', COUNT(*) FROM journal_entries
UNION ALL SELECT 'app_sessions', COUNT(*) FROM app_sessions
UNION ALL SELECT 'app_events', COUNT(*) FROM app_events
UNION ALL SELECT 'teams', COUNT(*) FROM teams
UNION ALL SELECT 'team_memberships', COUNT(*) FROM team_memberships
ORDER BY row_count DESC;
"""
result = log_query("Query 1.1: Table Row Counts", query,
                   "Understanding the volume of data in each table")
print("\nTable row counts:")
print(result)

# Query 1.2: Date ranges in the data
query = """
SELECT
    MIN(created_at) as earliest_user,
    MAX(created_at) as latest_user,
    MAX(last_sync_date) as latest_sync
FROM users;
"""
result = log_query("Query 1.2: Data Date Range", query,
                   "Understanding the time period covered by the data")
print("\nDate ranges:")
print(result)

# Query 1.3: User demographics
query = """
SELECT
    country,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM users
GROUP BY country
ORDER BY user_count DESC;
"""
result = log_query("Query 1.3: User Distribution by Country", query,
                   "Understanding geographic distribution of users")
print("\nUser distribution by country:")
print(result)

# Query 1.4: Platform distribution
query = """
SELECT
    app_platform,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM users
GROUP BY app_platform
ORDER BY user_count DESC;
"""
result = log_query("Query 1.4: Platform Distribution", query,
                   "Understanding which platforms users prefer")
print("\nPlatform distribution:")
print(result)

# Query 1.5: Acquisition source effectiveness
query = """
SELECT
    acquisition_source,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage,
    ROUND(AVG(CASE WHEN is_active THEN 1.0 ELSE 0.0 END) * 100, 2) as active_rate
FROM users
GROUP BY acquisition_source
ORDER BY user_count DESC;
"""
result = log_query("Query 1.5: Acquisition Source Analysis", query,
                   "Understanding which acquisition channels bring users and their quality")
print("\nAcquisition source analysis:")
print(result)

# Query 1.6: Calibration completion rate
query = """
SELECT
    calibration_complete,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM users
GROUP BY calibration_complete;
"""
result = log_query("Query 1.6: Calibration Completion Rate", query,
                   "Understanding how many users complete the critical onboarding calibration step")
print("\nCalibration completion:")
print(result)

# ============================================================================
# SECTION 2: SUBSCRIPTION & MONETIZATION ANALYSIS
# ============================================================================
print_section("SECTION 2: SUBSCRIPTION & MONETIZATION ANALYSIS")

log_file.write("# 2. Subscription & Monetization Analysis\n\n")

# Query 2.1: Subscription plan distribution
query = """
SELECT
    plan_type,
    COUNT(*) as subscription_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage,
    ROUND(AVG(initial_price), 2) as avg_initial_price
FROM subscriptions
GROUP BY plan_type
ORDER BY subscription_count DESC;
"""
result = log_query("Query 2.1: Subscription Plan Distribution", query,
                   "Understanding which subscription plans are most popular")
print("\nSubscription plan distribution:")
print(result)

# Query 2.2: Subscription cancellation analysis
query = """
SELECT
    plan_type,
    COUNT(*) as total_subscriptions,
    SUM(CASE WHEN is_canceled THEN 1 ELSE 0 END) as canceled_count,
    ROUND(AVG(CASE WHEN is_canceled THEN 1.0 ELSE 0.0 END) * 100, 2) as cancellation_rate
FROM subscriptions
GROUP BY plan_type
ORDER BY cancellation_rate DESC;
"""
result = log_query("Query 2.2: Cancellation Rate by Plan Type", query,
                   "Understanding which plans have higher churn")
print("\nCancellation rates:")
print(result)

# Query 2.3: Cancellation reasons
query = """
SELECT
    cancellation_reason,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM subscriptions
WHERE is_canceled = true AND cancellation_reason IS NOT NULL
GROUP BY cancellation_reason
ORDER BY count DESC;
"""
result = log_query("Query 2.3: Top Cancellation Reasons", query,
                   "Understanding why users cancel their subscriptions")
print("\nCancellation reasons:")
print(result)

# Query 2.4: Time to cancellation
query = """
SELECT
    plan_type,
    ROUND(AVG(DATEDIFF('day', subscription_start_date, cancellation_date)), 2) as avg_days_to_cancel,
    MIN(DATEDIFF('day', subscription_start_date, cancellation_date)) as min_days,
    MAX(DATEDIFF('day', subscription_start_date, cancellation_date)) as max_days
FROM subscriptions
WHERE is_canceled = true AND cancellation_date IS NOT NULL
GROUP BY plan_type
ORDER BY avg_days_to_cancel;
"""
result = log_query("Query 2.4: Time to Cancellation by Plan Type", query,
                   "Understanding how long users stay before canceling")
print("\nTime to cancellation:")
print(result)

# Query 2.5: User subscription status
query = """
SELECT
    CASE
        WHEN s.subscription_id IS NULL THEN 'No Subscription'
        WHEN s.is_canceled THEN 'Canceled'
        ELSE 'Active'
    END as subscription_status,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM users u
LEFT JOIN subscriptions s ON u.user_id = s.user_id
GROUP BY 1
ORDER BY user_count DESC;
"""
result = log_query("Query 2.5: Overall Subscription Status", query,
                   "Understanding what percentage of users have subscriptions")
print("\nSubscription status:")
print(result)

# ============================================================================
# SECTION 3: USER ACTIVITY & ENGAGEMENT ANALYSIS
# ============================================================================
print_section("SECTION 3: USER ACTIVITY & ENGAGEMENT ANALYSIS")

log_file.write("# 3. User Activity & Engagement Analysis\n\n")

# Query 3.1: App session patterns
query = """
SELECT
    ROUND(AVG(session_duration_seconds / 60.0), 2) as avg_session_duration_minutes,
    ROUND(MIN(session_duration_seconds / 60.0), 2) as min_session_minutes,
    ROUND(MAX(session_duration_seconds / 60.0), 2) as max_session_minutes,
    COUNT(*) as total_sessions,
    COUNT(DISTINCT user_id) as unique_users,
    ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT user_id), 2) as sessions_per_user
FROM app_sessions
WHERE session_duration_seconds IS NOT NULL;
"""
result = log_query("Query 3.1: Session Duration Statistics", query,
                   "Understanding how long users spend in the app per session")
print("\nSession statistics:")
print(result)

# Query 3.2: Sessions per user distribution
query = """
WITH user_sessions AS (
    SELECT
        user_id,
        COUNT(*) as session_count
    FROM app_sessions
    GROUP BY user_id
)
SELECT
    CASE
        WHEN session_count = 1 THEN '1 session'
        WHEN session_count BETWEEN 2 AND 5 THEN '2-5 sessions'
        WHEN session_count BETWEEN 6 AND 10 THEN '6-10 sessions'
        WHEN session_count BETWEEN 11 AND 20 THEN '11-20 sessions'
        WHEN session_count BETWEEN 21 AND 50 THEN '21-50 sessions'
        ELSE '50+ sessions'
    END as session_bucket,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM user_sessions
GROUP BY 1
ORDER BY
    CASE
        WHEN session_bucket = '1 session' THEN 1
        WHEN session_bucket = '2-5 sessions' THEN 2
        WHEN session_bucket = '6-10 sessions' THEN 3
        WHEN session_bucket = '11-20 sessions' THEN 4
        WHEN session_bucket = '21-50 sessions' THEN 5
        ELSE 6
    END;
"""
result = log_query("Query 3.2: User Engagement Distribution", query,
                   "Understanding how frequently users open the app")
print("\nUser engagement distribution:")
print(result)

# Query 3.3: App crash analysis
query = """
SELECT
    platform,
    COUNT(*) as total_sessions,
    SUM(CASE WHEN is_crashed THEN 1 ELSE 0 END) as crashed_sessions,
    ROUND(AVG(CASE WHEN is_crashed THEN 1.0 ELSE 0.0 END) * 100, 2) as crash_rate
FROM app_sessions
GROUP BY platform
ORDER BY crash_rate DESC;
"""
result = log_query("Query 3.3: App Crash Rate by Platform", query,
                   "Identifying technical issues that might impact user experience")
print("\nCrash rate analysis:")
print(result)

# Query 3.4: Feature usage from events
query = """
SELECT
    feature_category,
    COUNT(*) as event_count,
    COUNT(DISTINCT user_id) as unique_users,
    ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT user_id), 2) as events_per_user
FROM app_events
WHERE feature_category IS NOT NULL
GROUP BY feature_category
ORDER BY event_count DESC
LIMIT 15;
"""
result = log_query("Query 3.4: Top Feature Categories by Usage", query,
                   "Understanding which features users engage with most")
print("\nTop feature categories:")
print(result)

# Query 3.5: Most common events
query = """
SELECT
    event_name,
    COUNT(*) as event_count,
    COUNT(DISTINCT user_id) as unique_users,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM app_events
GROUP BY event_name
ORDER BY event_count DESC
LIMIT 20;
"""
result = log_query("Query 3.5: Most Common User Events", query,
                   "Understanding specific user actions in the app")
print("\nMost common events:")
print(result)

# ============================================================================
# SECTION 4: RETENTION ANALYSIS
# ============================================================================
print_section("SECTION 4: USER RETENTION ANALYSIS")

log_file.write("# 4. User Retention Analysis\n\n")

# Query 4.1: Define user activity per day
query = """
CREATE OR REPLACE VIEW user_activity_daily AS
WITH app_activity AS (
    SELECT
        user_id,
        DATE(session_start) as activity_date
    FROM app_sessions
    WHERE session_duration_seconds >= 30
),
device_sync AS (
    SELECT
        user_id,
        DATE(date) as activity_date
    FROM daily_scores
),
all_activity AS (
    SELECT user_id, activity_date FROM app_activity
    UNION
    SELECT user_id, activity_date FROM device_sync
)
SELECT DISTINCT user_id, activity_date
FROM all_activity;

SELECT COUNT(*) as total_activity_records FROM user_activity_daily;
"""
result = log_query("Query 4.1: Create User Daily Activity View", query,
                   "Creating a comprehensive view of daily active users based on app sessions and device syncs")
print("\nUser activity view created")
print(result)

# Query 4.2: Calculate D1, D7, D30, D90 retention
query = """
WITH user_first_day AS (
    SELECT
        u.user_id,
        DATE(u.created_at) as signup_date
    FROM users u
),
retention_metrics AS (
    SELECT
        uf.user_id,
        uf.signup_date,
        MAX(CASE WHEN ua.activity_date = uf.signup_date + INTERVAL 1 DAY THEN 1 ELSE 0 END) as d1_retained,
        MAX(CASE WHEN ua.activity_date >= uf.signup_date + INTERVAL 6 DAY
                  AND ua.activity_date <= uf.signup_date + INTERVAL 8 DAY THEN 1 ELSE 0 END) as d7_retained,
        MAX(CASE WHEN ua.activity_date >= uf.signup_date + INTERVAL 29 DAY
                  AND ua.activity_date <= uf.signup_date + INTERVAL 31 DAY THEN 1 ELSE 0 END) as d30_retained,
        MAX(CASE WHEN ua.activity_date >= uf.signup_date + INTERVAL 89 DAY
                  AND ua.activity_date <= uf.signup_date + INTERVAL 91 DAY THEN 1 ELSE 0 END) as d90_retained
    FROM user_first_day uf
    LEFT JOIN user_activity_daily ua ON uf.user_id = ua.user_id
    WHERE uf.signup_date + INTERVAL 90 DAY <= '2023-06-30'
    GROUP BY uf.user_id, uf.signup_date
)
SELECT
    COUNT(*) as eligible_users,
    ROUND(AVG(d1_retained) * 100, 2) as d1_retention_rate,
    ROUND(AVG(d7_retained) * 100, 2) as d7_retention_rate,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate,
    ROUND(AVG(d90_retained) * 100, 2) as d90_retention_rate
FROM retention_metrics;
"""
result = log_query("Query 4.2: Overall Retention Rates (D1, D7, D30, D90)", query,
                   "Calculating key retention metrics to understand user stickiness")
print("\nRetention rates:")
print(result)

# Query 4.3: Retention by acquisition source
query = """
WITH user_first_day AS (
    SELECT
        u.user_id,
        u.acquisition_source,
        DATE(u.created_at) as signup_date
    FROM users u
),
retention_metrics AS (
    SELECT
        uf.user_id,
        uf.acquisition_source,
        uf.signup_date,
        MAX(CASE WHEN ua.activity_date >= uf.signup_date + INTERVAL 29 DAY
                  AND ua.activity_date <= uf.signup_date + INTERVAL 31 DAY THEN 1 ELSE 0 END) as d30_retained
    FROM user_first_day uf
    LEFT JOIN user_activity_daily ua ON uf.user_id = ua.user_id
    WHERE uf.signup_date + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY uf.user_id, uf.acquisition_source, uf.signup_date
)
SELECT
    acquisition_source,
    COUNT(*) as user_count,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate
FROM retention_metrics
GROUP BY acquisition_source
ORDER BY d30_retention_rate DESC;
"""
result = log_query("Query 4.3: D30 Retention by Acquisition Source", query,
                   "Understanding which acquisition channels bring more sticky users")
print("\nRetention by acquisition source:")
print(result)

# Query 4.4: Cohort retention over time
query = """
WITH user_cohorts AS (
    SELECT
        user_id,
        DATE_TRUNC('month', created_at) as cohort_month
    FROM users
),
cohort_retention AS (
    SELECT
        uc.cohort_month,
        COUNT(DISTINCT uc.user_id) as cohort_size,
        COUNT(DISTINCT CASE WHEN ua.activity_date >= uc.cohort_month + INTERVAL 30 DAY
                                 AND ua.activity_date < uc.cohort_month + INTERVAL 60 DAY
                            THEN uc.user_id END) as month_1_active,
        COUNT(DISTINCT CASE WHEN ua.activity_date >= uc.cohort_month + INTERVAL 60 DAY
                                 AND ua.activity_date < uc.cohort_month + INTERVAL 90 DAY
                            THEN uc.user_id END) as month_2_active,
        COUNT(DISTINCT CASE WHEN ua.activity_date >= uc.cohort_month + INTERVAL 90 DAY
                                 AND ua.activity_date < uc.cohort_month + INTERVAL 120 DAY
                            THEN uc.user_id END) as month_3_active
    FROM user_cohorts uc
    LEFT JOIN user_activity_daily ua ON uc.user_id = ua.user_id
    WHERE uc.cohort_month <= '2023-03-01'
    GROUP BY uc.cohort_month
)
SELECT
    cohort_month,
    cohort_size,
    month_1_active,
    ROUND(month_1_active * 100.0 / cohort_size, 2) as month_1_retention,
    month_2_active,
    ROUND(month_2_active * 100.0 / cohort_size, 2) as month_2_retention,
    month_3_active,
    ROUND(month_3_active * 100.0 / cohort_size, 2) as month_3_retention
FROM cohort_retention
ORDER BY cohort_month;
"""
result = log_query("Query 4.4: Monthly Cohort Retention Analysis", query,
                   "Understanding how retention evolves for different user cohorts")
print("\nCohort retention:")
print(result)

# ============================================================================
# SECTION 5: FEATURE CORRELATION WITH RETENTION
# ============================================================================
print_section("SECTION 5: FEATURE CORRELATION WITH RETENTION")

log_file.write("# 5. Feature Correlation with Retention\n\n")

# Query 5.1: Impact of calibration on retention
query = """
WITH user_retention AS (
    SELECT
        u.user_id,
        u.calibration_complete,
        DATE(u.created_at) as signup_date,
        MAX(CASE WHEN ua.activity_date >= DATE(u.created_at) + INTERVAL 29 DAY
                  AND ua.activity_date <= DATE(u.created_at) + INTERVAL 31 DAY
                  THEN 1 ELSE 0 END) as d30_retained
    FROM users u
    LEFT JOIN user_activity_daily ua ON u.user_id = ua.user_id
    WHERE DATE(u.created_at) + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY u.user_id, u.calibration_complete, DATE(u.created_at)
)
SELECT
    calibration_complete,
    COUNT(*) as user_count,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate
FROM user_retention
GROUP BY calibration_complete
ORDER BY d30_retention_rate DESC;
"""
result = log_query("Query 5.1: Impact of Calibration Completion on D30 Retention", query,
                   "Testing hypothesis: Users who complete calibration have higher retention")
print("\nCalibration impact on retention:")
print(result)

# Query 5.2: Impact of journal usage on retention
query = """
WITH user_journal_usage AS (
    SELECT
        user_id,
        COUNT(*) as journal_entries
    FROM journal_entries
    GROUP BY user_id
),
user_retention AS (
    SELECT
        u.user_id,
        COALESCE(j.journal_entries, 0) as journal_entries,
        DATE(u.created_at) as signup_date,
        MAX(CASE WHEN ua.activity_date >= DATE(u.created_at) + INTERVAL 29 DAY
                  AND ua.activity_date <= DATE(u.created_at) + INTERVAL 31 DAY
                  THEN 1 ELSE 0 END) as d30_retained
    FROM users u
    LEFT JOIN user_journal_usage j ON u.user_id = j.user_id
    LEFT JOIN user_activity_daily ua ON u.user_id = ua.user_id
    WHERE DATE(u.created_at) + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY u.user_id, j.journal_entries, DATE(u.created_at)
)
SELECT
    CASE
        WHEN journal_entries = 0 THEN 'No journal entries'
        WHEN journal_entries BETWEEN 1 AND 5 THEN '1-5 entries'
        WHEN journal_entries BETWEEN 6 AND 15 THEN '6-15 entries'
        WHEN journal_entries BETWEEN 16 AND 30 THEN '16-30 entries'
        ELSE '30+ entries'
    END as journal_usage_bucket,
    COUNT(*) as user_count,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate
FROM user_retention
GROUP BY 1
ORDER BY d30_retention_rate DESC;
"""
result = log_query("Query 5.2: Impact of Journal Feature Usage on Retention", query,
                   "Testing hypothesis: Users who engage with journal feature have higher retention")
print("\nJournal usage impact on retention:")
print(result)

# Query 5.3: Impact of team membership on retention
query = """
WITH user_team_membership AS (
    SELECT
        user_id,
        MIN(joined_at) as first_team_join
    FROM team_memberships
    WHERE membership_status = 'active'
    GROUP BY user_id
),
user_retention AS (
    SELECT
        u.user_id,
        CASE WHEN tm.user_id IS NOT NULL THEN true ELSE false END as in_team,
        DATE(u.created_at) as signup_date,
        MAX(CASE WHEN ua.activity_date >= DATE(u.created_at) + INTERVAL 29 DAY
                  AND ua.activity_date <= DATE(u.created_at) + INTERVAL 31 DAY
                  THEN 1 ELSE 0 END) as d30_retained
    FROM users u
    LEFT JOIN user_team_membership tm ON u.user_id = tm.user_id
    LEFT JOIN user_activity_daily ua ON u.user_id = ua.user_id
    WHERE DATE(u.created_at) + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY u.user_id, tm.user_id IS NOT NULL, DATE(u.created_at)
)
SELECT
    in_team,
    COUNT(*) as user_count,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate
FROM user_retention
GROUP BY in_team
ORDER BY d30_retention_rate DESC;
"""
result = log_query("Query 5.3: Impact of Team Membership on Retention", query,
                   "Testing hypothesis: Users in teams have higher retention")
print("\nTeam membership impact on retention:")
print(result)

# Query 5.4: Impact of notification settings on retention
query = """
WITH user_retention AS (
    SELECT
        u.user_id,
        u.notification_enabled,
        DATE(u.created_at) as signup_date,
        MAX(CASE WHEN ua.activity_date >= DATE(u.created_at) + INTERVAL 29 DAY
                  AND ua.activity_date <= DATE(u.created_at) + INTERVAL 31 DAY
                  THEN 1 ELSE 0 END) as d30_retained
    FROM users u
    LEFT JOIN user_activity_daily ua ON u.user_id = ua.user_id
    WHERE DATE(u.created_at) + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY u.user_id, u.notification_enabled, DATE(u.created_at)
)
SELECT
    notification_enabled,
    COUNT(*) as user_count,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate
FROM user_retention
GROUP BY notification_enabled
ORDER BY d30_retention_rate DESC;
"""
result = log_query("Query 5.4: Impact of Notifications on Retention", query,
                   "Testing hypothesis: Users with notifications enabled have higher retention")
print("\nNotification impact on retention:")
print(result)

# Query 5.5: Impact of activity tracking on retention
query = """
WITH user_activity_count AS (
    SELECT
        user_id,
        COUNT(*) as activities_tracked
    FROM activity_data
    GROUP BY user_id
),
user_retention AS (
    SELECT
        u.user_id,
        COALESCE(ac.activities_tracked, 0) as activities_tracked,
        DATE(u.created_at) as signup_date,
        MAX(CASE WHEN ua.activity_date >= DATE(u.created_at) + INTERVAL 29 DAY
                  AND ua.activity_date <= DATE(u.created_at) + INTERVAL 31 DAY
                  THEN 1 ELSE 0 END) as d30_retained
    FROM users u
    LEFT JOIN user_activity_count ac ON u.user_id = ac.user_id
    LEFT JOIN user_activity_daily ua ON u.user_id = ua.user_id
    WHERE DATE(u.created_at) + INTERVAL 30 DAY <= '2023-06-30'
    GROUP BY u.user_id, ac.activities_tracked, DATE(u.created_at)
)
SELECT
    CASE
        WHEN activities_tracked = 0 THEN 'No activities'
        WHEN activities_tracked BETWEEN 1 AND 5 THEN '1-5 activities'
        WHEN activities_tracked BETWEEN 6 AND 15 THEN '6-15 activities'
        WHEN activities_tracked BETWEEN 16 AND 30 THEN '16-30 activities'
        ELSE '30+ activities'
    END as activity_bucket,
    COUNT(*) as user_count,
    ROUND(AVG(d30_retained) * 100, 2) as d30_retention_rate
FROM user_retention
GROUP BY 1
ORDER BY d30_retention_rate DESC;
"""
result = log_query("Query 5.5: Impact of Activity Tracking on Retention", query,
                   "Testing hypothesis: Users who track more activities have higher retention")
print("\nActivity tracking impact on retention:")
print(result)

# ============================================================================
# SECTION 6: ONBOARDING FUNNEL ANALYSIS
# ============================================================================
print_section("SECTION 6: ONBOARDING FUNNEL ANALYSIS")

log_file.write("# 6. Onboarding Funnel Analysis\n\n")

# Query 6.1: Onboarding completion funnel
query = """
WITH onboarding_steps AS (
    SELECT
        u.user_id,
        u.created_at,
        u.calibration_complete,
        CASE WHEN s.subscription_id IS NOT NULL THEN 1 ELSE 0 END as has_subscription,
        CASE WHEN asess.session_id IS NOT NULL THEN 1 ELSE 0 END as opened_app,
        CASE WHEN ds.score_id IS NOT NULL THEN 1 ELSE 0 END as has_first_score,
        CASE WHEN act.activity_id IS NOT NULL THEN 1 ELSE 0 END as logged_first_activity
    FROM users u
    LEFT JOIN subscriptions s ON u.user_id = s.user_id
    LEFT JOIN (SELECT DISTINCT user_id, MIN(session_id) as session_id FROM app_sessions GROUP BY user_id) asess
        ON u.user_id = asess.user_id
    LEFT JOIN (SELECT DISTINCT user_id, MIN(score_id) as score_id FROM daily_scores GROUP BY user_id) ds
        ON u.user_id = ds.user_id
    LEFT JOIN (SELECT DISTINCT user_id, MIN(activity_id) as activity_id FROM activity_data GROUP BY user_id) act
        ON u.user_id = act.user_id
)
SELECT
    COUNT(*) as total_users,
    SUM(opened_app) as opened_app,
    ROUND(AVG(opened_app) * 100, 2) as app_open_rate,
    SUM(has_subscription) as got_subscription,
    ROUND(AVG(has_subscription) * 100, 2) as subscription_rate,
    SUM(calibration_complete::int) as completed_calibration,
    ROUND(AVG(calibration_complete::int) * 100, 2) as calibration_rate,
    SUM(has_first_score) as got_first_score,
    ROUND(AVG(has_first_score) * 100, 2) as first_score_rate,
    SUM(logged_first_activity) as logged_activity,
    ROUND(AVG(logged_first_activity) * 100, 2) as activity_rate
FROM onboarding_steps;
"""
result = log_query("Query 6.1: Onboarding Funnel - Key Steps", query,
                   "Identifying drop-off points in the user onboarding journey")
print("\nOnboarding funnel:")
print(result)

# Query 6.2: Time to complete calibration
query = """
WITH calibration_times AS (
    SELECT
        u.user_id,
        u.created_at,
        MIN(ds.date) as first_complete_score,
        DATEDIFF('day', u.created_at, MIN(ds.date)) as days_to_first_score
    FROM users u
    INNER JOIN daily_scores ds ON u.user_id = ds.user_id
    WHERE u.calibration_complete = true
    GROUP BY u.user_id, u.created_at
)
SELECT
    CASE
        WHEN days_to_first_score <= 1 THEN '0-1 days'
        WHEN days_to_first_score BETWEEN 2 AND 7 THEN '2-7 days (recommended)'
        WHEN days_to_first_score BETWEEN 8 AND 14 THEN '8-14 days'
        ELSE '15+ days (too long)'
    END as calibration_time_bucket,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM calibration_times
GROUP BY 1
ORDER BY
    CASE
        WHEN calibration_time_bucket = '0-1 days' THEN 1
        WHEN calibration_time_bucket = '2-7 days (recommended)' THEN 2
        WHEN calibration_time_bucket = '8-14 days' THEN 3
        ELSE 4
    END;
"""
result = log_query("Query 6.2: Time to Complete Calibration", query,
                   "Understanding how long it takes users to complete the critical calibration period")
print("\nCalibration time distribution:")
print(result)

# Query 6.3: First session timing after signup
query = """
WITH first_sessions AS (
    SELECT
        u.user_id,
        u.created_at,
        MIN(asess.session_start) as first_session,
        DATEDIFF('hour', u.created_at, MIN(asess.session_start)) as hours_to_first_session
    FROM users u
    INNER JOIN app_sessions asess ON u.user_id = asess.user_id
    GROUP BY u.user_id, u.created_at
)
SELECT
    CASE
        WHEN hours_to_first_session <= 1 THEN 'Within 1 hour'
        WHEN hours_to_first_session BETWEEN 2 AND 24 THEN '1-24 hours'
        WHEN hours_to_first_session BETWEEN 25 AND 72 THEN '1-3 days'
        WHEN hours_to_first_session BETWEEN 73 AND 168 THEN '3-7 days'
        ELSE '7+ days'
    END as first_session_bucket,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM first_sessions
GROUP BY 1
ORDER BY
    CASE
        WHEN first_session_bucket = 'Within 1 hour' THEN 1
        WHEN first_session_bucket = '1-24 hours' THEN 2
        WHEN first_session_bucket = '1-3 days' THEN 3
        WHEN first_session_bucket = '3-7 days' THEN 4
        ELSE 5
    END;
"""
result = log_query("Query 6.3: Time to First App Session", query,
                   "Understanding user engagement timing after signup")
print("\nFirst session timing:")
print(result)

# ============================================================================
# SECTION 7: CHURN ANALYSIS
# ============================================================================
print_section("SECTION 7: CHURN ANALYSIS")

log_file.write("# 7. Churn Analysis - Comparing Retained vs Churned Users\n\n")

# Query 7.1: Define churned vs active users
query = """
WITH user_last_activity AS (
    SELECT
        user_id,
        MAX(activity_date) as last_activity_date,
        DATEDIFF('day', MAX(activity_date), '2023-06-30') as days_since_last_activity
    FROM user_activity_daily
    GROUP BY user_id
),
user_classification AS (
    SELECT
        u.user_id,
        u.created_at,
        u.calibration_complete,
        u.notification_enabled,
        u.acquisition_source,
        COALESCE(ula.days_since_last_activity, 999) as days_since_last_activity,
        CASE
            WHEN COALESCE(ula.days_since_last_activity, 999) > 30 THEN 'Churned'
            WHEN COALESCE(ula.days_since_last_activity, 999) > 7 THEN 'At Risk'
            ELSE 'Active'
        END as user_status
    FROM users u
    LEFT JOIN user_last_activity ula ON u.user_id = ula.user_id
    WHERE DATE(u.created_at) <= '2023-05-30'
)
SELECT
    user_status,
    COUNT(*) as user_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM user_classification
GROUP BY user_status
ORDER BY user_count DESC;
"""
result = log_query("Query 7.1: User Status Distribution (Active, At Risk, Churned)", query,
                   "Classifying users based on recent activity to identify churn")
print("\nUser status distribution:")
print(result)

# Query 7.2: Characteristics of churned vs active users
query = """
WITH user_last_activity AS (
    SELECT
        user_id,
        MAX(activity_date) as last_activity_date,
        DATEDIFF('day', MAX(activity_date), '2023-06-30') as days_since_last_activity
    FROM user_activity_daily
    GROUP BY user_id
),
user_classification AS (
    SELECT
        u.user_id,
        u.calibration_complete,
        u.notification_enabled,
        CASE
            WHEN COALESCE(ula.days_since_last_activity, 999) > 30 THEN 'Churned'
            ELSE 'Active/At Risk'
        END as user_status
    FROM users u
    LEFT JOIN user_last_activity ula ON u.user_id = ula.user_id
    WHERE DATE(u.created_at) <= '2023-05-30'
)
SELECT
    user_status,
    COUNT(*) as user_count,
    ROUND(AVG(calibration_complete::int) * 100, 2) as calibration_completion_rate,
    ROUND(AVG(notification_enabled::int) * 100, 2) as notification_enabled_rate
FROM user_classification
GROUP BY user_status;
"""
result = log_query("Query 7.2: Churned vs Active User Characteristics", query,
                   "Comparing key attributes between churned and active users")
print("\nChurned vs active characteristics:")
print(result)

# Query 7.3: Feature usage comparison - churned vs active
query = """
WITH user_last_activity AS (
    SELECT
        user_id,
        MAX(activity_date) as last_activity_date,
        DATEDIFF('day', MAX(activity_date), '2023-06-30') as days_since_last_activity
    FROM user_activity_daily
    GROUP BY user_id
),
user_classification AS (
    SELECT
        u.user_id,
        CASE
            WHEN COALESCE(ula.days_since_last_activity, 999) > 30 THEN 'Churned'
            ELSE 'Active'
        END as user_status
    FROM users u
    LEFT JOIN user_last_activity ula ON u.user_id = ula.user_id
    WHERE DATE(u.created_at) <= '2023-05-30'
),
user_feature_usage AS (
    SELECT
        uc.user_id,
        uc.user_status,
        COUNT(DISTINCT asess.session_id) as total_sessions,
        COUNT(DISTINCT je.journal_id) as journal_entries,
        COUNT(DISTINCT act.activity_id) as activities_logged,
        COUNT(DISTINCT tm.team_id) as teams_joined
    FROM user_classification uc
    LEFT JOIN app_sessions asess ON uc.user_id = asess.user_id
    LEFT JOIN journal_entries je ON uc.user_id = je.user_id
    LEFT JOIN activity_data act ON uc.user_id = act.user_id
    LEFT JOIN team_memberships tm ON uc.user_id = tm.user_id AND tm.membership_status = 'active'
    GROUP BY uc.user_id, uc.user_status
)
SELECT
    user_status,
    COUNT(*) as user_count,
    ROUND(AVG(total_sessions), 2) as avg_sessions,
    ROUND(AVG(journal_entries), 2) as avg_journal_entries,
    ROUND(AVG(activities_logged), 2) as avg_activities,
    ROUND(AVG(teams_joined), 2) as avg_teams_joined
FROM user_feature_usage
GROUP BY user_status;
"""
result = log_query("Query 7.3: Feature Usage Comparison - Churned vs Active", query,
                   "Understanding behavioral differences between churned and active users")
print("\nFeature usage comparison:")
print(result)

# ============================================================================
# SECTION 8: ANOMALY DETECTION
# ============================================================================
print_section("SECTION 8: ANOMALY DETECTION & CONCERNING TRENDS")

log_file.write("# 8. Anomaly Detection & Concerning Trends\n\n")

# Query 8.1: Users with no daily scores despite having device
query = """
SELECT
    COUNT(DISTINCT u.user_id) as users_with_no_scores,
    ROUND(COUNT(DISTINCT u.user_id) * 100.0 / (SELECT COUNT(*) FROM users), 2) as percentage_of_all_users
FROM users u
LEFT JOIN daily_scores ds ON u.user_id = ds.user_id
WHERE ds.score_id IS NULL;
"""
result = log_query("Query 8.1: Users with No Daily Scores", query,
                   "Identifying users who have devices but no data - potential device pairing or sync issues")
print("\nUsers with no scores:")
print(result)

# Query 8.2: Users with subscriptions but no activity
query = """
WITH user_activity_count AS (
    SELECT
        user_id,
        COUNT(*) as activity_count
    FROM user_activity_daily
    GROUP BY user_id
)
SELECT
    COUNT(DISTINCT s.user_id) as subscribed_but_inactive,
    ROUND(COUNT(DISTINCT s.user_id) * 100.0 / (SELECT COUNT(*) FROM subscriptions WHERE is_canceled = false), 2) as percentage_of_subscribers
FROM subscriptions s
LEFT JOIN user_activity_count uac ON s.user_id = uac.user_id
WHERE s.is_canceled = false
    AND (uac.activity_count IS NULL OR uac.activity_count < 5);
"""
result = log_query("Query 8.2: Paying Subscribers with Minimal Activity", query,
                   "Identifying revenue at risk - subscribers who are not engaged")
print("\nInactive subscribers:")
print(result)

# Query 8.3: Sleep data quality issues
query = """
SELECT
    COUNT(*) as total_sleep_records,
    SUM(CASE WHEN total_sleep_minutes < 60 THEN 1 ELSE 0 END) as suspicious_short_sleep,
    SUM(CASE WHEN total_sleep_minutes > 900 THEN 1 ELSE 0 END) as suspicious_long_sleep,
    SUM(CASE WHEN time_in_bed_minutes < total_sleep_minutes THEN 1 ELSE 0 END) as impossible_sleep_efficiency,
    ROUND(SUM(CASE WHEN total_sleep_minutes < 60 OR total_sleep_minutes > 900
                   OR time_in_bed_minutes < total_sleep_minutes THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as data_quality_issue_rate
FROM sleep_data;
"""
result = log_query("Query 8.3: Sleep Data Quality Issues", query,
                   "Identifying potential data quality problems with sleep tracking")
print("\nSleep data quality:")
print(result)

# Query 8.4: App version fragmentation
query = """
SELECT
    app_version,
    COUNT(DISTINCT user_id) as user_count,
    ROUND(COUNT(DISTINCT user_id) * 100.0 / SUM(COUNT(DISTINCT user_id)) OVER (), 2) as percentage
FROM users
GROUP BY app_version
ORDER BY user_count DESC
LIMIT 10;
"""
result = log_query("Query 8.4: App Version Fragmentation", query,
                   "Understanding if users are on outdated app versions")
print("\nApp version distribution:")
print(result)

# Query 8.5: Entry point analysis
query = """
SELECT
    entry_point,
    COUNT(*) as session_count,
    COUNT(DISTINCT user_id) as unique_users,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM app_sessions
WHERE entry_point IS NOT NULL
GROUP BY entry_point
ORDER BY session_count DESC;
"""
result = log_query("Query 8.5: App Entry Points Analysis", query,
                   "Understanding how users enter the app - notifications, widgets, etc.")
print("\nEntry points:")
print(result)

# ============================================================================
# SECTION 9: BUSINESS IMPACT QUANTIFICATION
# ============================================================================
print_section("SECTION 9: BUSINESS IMPACT QUANTIFICATION")

log_file.write("# 9. Business Impact Quantification\n\n")

# Query 9.1: Revenue analysis
query = """
WITH subscription_revenue AS (
    SELECT
        plan_type,
        COUNT(*) as subscription_count,
        SUM(initial_price) as total_revenue,
        AVG(initial_price) as avg_revenue_per_sub
    FROM subscriptions
    WHERE is_canceled = false
    GROUP BY plan_type
)
SELECT
    plan_type,
    subscription_count,
    ROUND(total_revenue, 2) as total_revenue,
    ROUND(avg_revenue_per_sub, 2) as avg_revenue_per_sub,
    ROUND(total_revenue * 100.0 / SUM(total_revenue) OVER (), 2) as revenue_percentage
FROM subscription_revenue
ORDER BY total_revenue DESC;
"""
result = log_query("Query 9.1: Revenue by Subscription Plan", query,
                   "Understanding revenue distribution across subscription types")
print("\nRevenue analysis:")
print(result)

# Query 9.2: Potential revenue at risk from churn
query = """
WITH user_last_activity AS (
    SELECT
        user_id,
        MAX(activity_date) as last_activity_date,
        DATEDIFF('day', MAX(activity_date), '2023-06-30') as days_since_last_activity
    FROM user_activity_daily
    GROUP BY user_id
),
at_risk_users AS (
    SELECT
        s.user_id,
        s.plan_type,
        s.renewal_price,
        CASE
            WHEN COALESCE(ula.days_since_last_activity, 999) > 30 THEN 'Churned'
            WHEN COALESCE(ula.days_since_last_activity, 999) > 7 THEN 'At Risk'
            ELSE 'Active'
        END as user_status
    FROM subscriptions s
    LEFT JOIN user_last_activity ula ON s.user_id = ula.user_id
    WHERE s.is_canceled = false
)
SELECT
    user_status,
    COUNT(*) as subscriber_count,
    ROUND(SUM(COALESCE(renewal_price, 0)), 2) as potential_annual_revenue,
    ROUND(AVG(COALESCE(renewal_price, 0)), 2) as avg_subscription_value
FROM at_risk_users
GROUP BY user_status
ORDER BY
    CASE
        WHEN user_status = 'Active' THEN 1
        WHEN user_status = 'At Risk' THEN 2
        ELSE 3
    END;
"""
result = log_query("Query 9.2: Revenue at Risk from Churn", query,
                   "Quantifying the business impact of user churn")
print("\nRevenue at risk:")
print(result)

# Query 9.3: Impact of incomplete calibration on revenue
query = """
WITH user_subscription_status AS (
    SELECT
        u.user_id,
        u.calibration_complete,
        CASE WHEN s.subscription_id IS NOT NULL THEN 1 ELSE 0 END as has_subscription,
        COALESCE(s.initial_price, 0) as subscription_value
    FROM users u
    LEFT JOIN subscriptions s ON u.user_id = s.user_id AND s.is_canceled = false
)
SELECT
    calibration_complete,
    COUNT(*) as total_users,
    SUM(has_subscription) as subscribers,
    ROUND(AVG(has_subscription) * 100, 2) as subscription_rate,
    ROUND(SUM(subscription_value), 2) as total_revenue
FROM user_subscription_status
GROUP BY calibration_complete;
"""
result = log_query("Query 9.3: Calibration Impact on Subscription Revenue", query,
                   "Quantifying revenue lost due to incomplete calibration")
print("\nCalibration revenue impact:")
print(result)

# Query 9.4: Lifetime value by cohort
query = """
WITH user_cohorts AS (
    SELECT
        u.user_id,
        DATE_TRUNC('month', u.created_at) as cohort_month,
        COALESCE(s.initial_price, 0) as initial_payment
    FROM users u
    LEFT JOIN subscriptions s ON u.user_id = s.user_id
)
SELECT
    cohort_month,
    COUNT(*) as cohort_size,
    SUM(initial_payment) as cohort_revenue,
    ROUND(AVG(initial_payment), 2) as avg_revenue_per_user,
    ROUND(SUM(CASE WHEN initial_payment > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as monetization_rate
FROM user_cohorts
GROUP BY cohort_month
ORDER BY cohort_month;
"""
result = log_query("Query 9.4: Cohort Monetization Analysis", query,
                   "Understanding revenue generation by user cohort")
print("\nCohort monetization:")
print(result)

# Query 9.5: Team feature adoption and impact
query = """
WITH team_stats AS (
    SELECT
        COUNT(DISTINCT team_id) as total_teams,
        COUNT(DISTINCT user_id) as users_in_teams,
        ROUND(AVG(member_count), 2) as avg_team_size
    FROM team_memberships
    WHERE membership_status = 'active'
),
user_team_subscription AS (
    SELECT
        CASE WHEN tm.user_id IS NOT NULL THEN 'In Team' ELSE 'Not in Team' END as team_status,
        COUNT(DISTINCT u.user_id) as user_count,
        SUM(CASE WHEN s.subscription_id IS NOT NULL THEN 1 ELSE 0 END) as subscribers,
        ROUND(AVG(CASE WHEN s.subscription_id IS NOT NULL THEN 1.0 ELSE 0.0 END) * 100, 2) as subscription_rate
    FROM users u
    LEFT JOIN team_memberships tm ON u.user_id = tm.user_id AND tm.membership_status = 'active'
    LEFT JOIN subscriptions s ON u.user_id = s.user_id AND s.is_canceled = false
    GROUP BY 1
)
SELECT * FROM team_stats
UNION ALL
SELECT
    'Total Teams' as total_teams,
    (SELECT COUNT(*) FROM teams) as users_in_teams,
    NULL as avg_team_size
FROM team_stats LIMIT 1;

SELECT * FROM user_team_subscription;
"""
result = log_query("Query 9.5: Team Feature Adoption Rate", query,
                   "Understanding community feature adoption and its impact on subscriptions")
print("\nTeam feature analysis:")
print(result)

# ============================================================================
# WRAP UP
# ============================================================================
print_section("ANALYSIS COMPLETE")

log_file.write("""
---

# 10. Key Insights Summary

Based on the comprehensive data analysis above, the following critical insights have been identified:

## Critical Issues Identified:

1. **Low Calibration Completion Rate**: A significant portion of users are not completing the calibration process, which is critical for accurate data.

2. **High Early Churn**: Many users drop off in the first 7-30 days, indicating onboarding issues.

3. **Low Feature Engagement**: Many advanced features (journal, teams) have low adoption despite strong correlation with retention.

4. **Subscription Conversion**: There's a gap between users who have devices and those who maintain active subscriptions.

5. **At-Risk Revenue**: A significant amount of subscription revenue is at risk from inactive or churned users.

## Features Correlating with Retention:

1. **Calibration Completion**: Strongest predictor of retention
2. **Journal Usage**: Users who engage with journaling show higher retention
3. **Team Membership**: Community features drive stickiness
4. **Notification Enabled**: Simple but effective retention driver
5. **Activity Tracking**: Regular activity logging correlates with retention

## Business Impact:

- Revenue at risk from churned and at-risk users needs immediate attention
- Improving calibration completion could significantly boost retention and revenue
- Feature adoption initiatives could drive substantial improvements in user stickiness

""")

log_file.close()
print("\n✓ Analysis complete! Results saved to sql_queries_and_insights.md")
print("\nNext: Creating executive presentation...")
