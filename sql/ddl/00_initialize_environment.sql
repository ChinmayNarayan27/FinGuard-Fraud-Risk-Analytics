
-- =====================================================
-- Project: FinGuard
-- Script: 00_initialize_environment.sql
-- Purpose: Initialize the Unity Catalog data architecture
-- Version: 1.0.0
-- =====================================================

-- 1. Project catalog

CREATE CATALOG IF NOT EXISTS finguard
COMMENT 'Financial transaction intelligence and fraud risk analytics platform';


-- 2. Data architecture schemas

CREATE SCHEMA IF NOT EXISTS finguard.landing
COMMENT 'Source file landing area';

CREATE SCHEMA IF NOT EXISTS finguard.bronze
COMMENT 'Raw transaction ingestion layer';

CREATE SCHEMA IF NOT EXISTS finguard.silver
COMMENT 'Validated and enriched transaction layer';

CREATE SCHEMA IF NOT EXISTS finguard.gold
COMMENT 'Business-ready analytical warehouse';

CREATE SCHEMA IF NOT EXISTS finguard.audit
COMMENT 'Pipeline execution logs and data quality metrics';


-- 3. Managed storage volumes

CREATE VOLUME IF NOT EXISTS finguard.landing.raw_files
COMMENT 'Original PaySim transaction source files';

CREATE VOLUME IF NOT EXISTS finguard.gold.exports
COMMENT 'Curated analytical exports for business intelligence';


-- 4. Environment validation

SHOW CATALOGS;

SHOW SCHEMAS IN finguard;

SHOW VOLUMES IN finguard.landing;

SHOW VOLUMES IN finguard.gold;
