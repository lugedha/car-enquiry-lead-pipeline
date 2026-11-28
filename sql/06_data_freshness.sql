-- Data freshness: one row telling the dashboard how current the live data is.
-- Power BI shows last_sync_dubai as "Last sync"; a stale time means the scheduler has stopped.
CREATE OR REPLACE VIEW v_data_freshness AS
SELECT
    (SELECT max(finished_at) FROM etl_runs WHERE status = 'success')
        AT TIME ZONE 'Asia/Dubai'                                        AS last_sync_dubai,
    (SELECT status FROM etl_runs ORDER BY run_id DESC LIMIT 1)          AS last_run_status,
    (SELECT count(*) FROM leads WHERE NOT is_synthetic AND genuine)     AS live_genuine_leads;
