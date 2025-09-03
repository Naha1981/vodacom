-- Initialize Vodacom AI Suite Database
-- This script sets up tables for fraud, churn, and maintenance services

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create fraud alerts table
CREATE TABLE IF NOT EXISTS fraud_alerts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    transaction_id VARCHAR(255) NOT NULL,
    subscriber_id VARCHAR(255) NOT NULL,
    amount DECIMAL(12,2) NOT NULL,
    transaction_type VARCHAR(100),
    location VARCHAR(255),
    device_imei VARCHAR(255),
    risk_score INTEGER NOT NULL,
    flagged BOOLEAN DEFAULT FALSE,
    reason TEXT,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create churn predictions table
CREATE TABLE IF NOT EXISTS churn_predictions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    customer_id VARCHAR(255) NOT NULL,
    subscriber_id VARCHAR(255) NOT NULL,
    tenure_months INTEGER,
    monthly_usage_mb DECIMAL(12,2),
    avg_monthly_spend DECIMAL(10,2),
    plan_type VARCHAR(100),
    location VARCHAR(255),
    support_calls INTEGER DEFAULT 0,
    churn_probability DECIMAL(5,3),
    risk_level VARCHAR(50),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create maintenance alerts table
CREATE TABLE IF NOT EXISTS maintenance_alerts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    device_id VARCHAR(255) NOT NULL,
    device_type VARCHAR(100),
    location VARCHAR(255),
    temperature_celsius DECIMAL(5,1),
    uptime_hours INTEGER,
    error_count INTEGER DEFAULT 0,
    last_maintenance TIMESTAMP WITH TIME ZONE,
    failure_probability DECIMAL(5,3),
    priority VARCHAR(50),
    status VARCHAR(100),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_fraud_alerts_subscriber ON fraud_alerts(subscriber_id);
CREATE INDEX IF NOT EXISTS idx_fraud_alerts_timestamp ON fraud_alerts(timestamp);
CREATE INDEX IF NOT EXISTS idx_fraud_alerts_flagged ON fraud_alerts(flagged);

CREATE INDEX IF NOT EXISTS idx_churn_predictions_subscriber ON churn_predictions(subscriber_id);
CREATE INDEX IF NOT EXISTS idx_churn_predictions_risk_level ON churn_predictions(risk_level);
CREATE INDEX IF NOT EXISTS idx_churn_predictions_timestamp ON churn_predictions(timestamp);

CREATE INDEX IF NOT EXISTS idx_maintenance_alerts_device ON maintenance_alerts(device_id);
CREATE INDEX IF NOT EXISTS idx_maintenance_alerts_priority ON maintenance_alerts(priority);
CREATE INDEX IF NOT EXISTS idx_maintenance_alerts_timestamp ON maintenance_alerts(timestamp);

-- Create views for reporting
CREATE OR REPLACE VIEW high_risk_fraud AS 
SELECT * FROM fraud_alerts WHERE risk_score > 80 ORDER BY timestamp DESC;

CREATE OR REPLACE VIEW high_churn_risk AS 
SELECT * FROM churn_predictions WHERE churn_probability > 0.7 ORDER BY timestamp DESC;

CREATE OR REPLACE VIEW critical_maintenance AS 
SELECT * FROM maintenance_alerts WHERE priority = 'critical' ORDER BY timestamp DESC;

-- Insert sample data for demo (optional)
INSERT INTO fraud_alerts (transaction_id, subscriber_id, amount, transaction_type, location, device_imei, risk_score, flagged, reason) VALUES
('VF_TX_123456', '266_12345678', 15000, 'mobile_money_transfer', 'Maseru', '355467096321234', 95, true, 'high_risk_pattern'),
('VF_TX_123457', '266_98765432', 500, 'airtime_purchase', 'Mafeteng', '355467096321235', 25, false, 'normal_pattern'),
('VF_TX_123458', '266_55512234', 8000, 'data_bundle', 'Leribe', '355467096321236', 65, false, 'normal_pattern');

INSERT INTO churn_predictions (customer_id, subscriber_id, tenure_months, monthly_usage_mb, avg_monthly_spend, plan_type, location, support_calls, churn_probability, risk_level) VALUES
('CUST_123456', '266_11111111', 24, 2500.50, 350.00, 'postpaid', 'Maseru', 2, 0.85, 'high'),
('CUST_123457', '266_22222222', 48, 5000.00, 650.00, 'postpaid', 'Mafeteng', 1, 0.35, 'low'),
('CUST_123458', '266_33333333', 12, 1200.75, 200.00, 'prepaid', 'Leribe', 5, 0.92, 'high');

INSERT INTO maintenance_alerts (device_id, device_type, location, temperature_celsius, uptime_hours, error_count, failure_probability, priority, status) VALUES
('DEV_123456', 'base_station', 'Maseru_Central', 78.5, 2400, 5, 0.85, 'critical', 'needs_attention'),
('DEV_123457', 'router', 'Mafeteng_North', 45.2, 8760, 1, 0.25, 'low', 'operational'),
('DEV_123458', 'antenna', 'Leribe_Station', 65.8, 1200, 3, 0.55, 'medium', 'operational');

-- Grant permissions
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO vodacom_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO vodacom_user;