
# FinGuard - Databricks Architecture

## 1. Platform

FinGuard uses Databricks Free Edition for cloud-based
data engineering and analytical processing.

## 2. Architecture Objectives

- Preserve original source data.
- Separate raw, validated and business-ready datasets.
- Enable reproducible data transformations.
- Support scalable analytical processing.
- Maintain consistent data governance.
- Provide traceable data quality validation.

## 3. Technology Components

| Component | Responsibility |
|---|---|
| Unity Catalog | Data organization and governance |
| Managed Volumes | Source files and analytical exports |
| Apache Spark | Distributed data processing |
| PySpark | Data transformation workflows |
| Delta Lake | Managed analytical table storage |
| SQL Warehouse | Analytical query execution |
| Power BI | Business intelligence and decision support |
| GitHub | Source code and documentation version control |

## 4. Architecture Diagram

```mermaid
flowchart TD
    A[PaySim Source CSV] --> B[Landing Volume]
    B --> C[Bronze Delta Tables]
    C --> D[Silver Delta Tables]
    D --> E[Gold Fact and Dimension Tables]
    E --> F[SQL Warehouse]
    F --> G[Power BI Semantic Model]
    G --> H[Business Intelligence Reports]
    C -.-> I[Audit Schema]
    D -.-> I
    E -.-> I
```

## 5. Unity Catalog Structure

| Catalog | Schema | Responsibility |
|---|---|---|
| finguard | landing | Source file storage |
| finguard | bronze | Raw ingestion tables |
| finguard | silver | Validated data |
| finguard | gold | Analytical warehouse |
| finguard | audit | Pipeline and quality logs |

## 6. Managed Volumes

Source data:

/Volumes/finguard/landing/raw_files/

Analytical exports:

/Volumes/finguard/gold/exports/

## 7. Compute Architecture

Databricks serverless compute is used for notebook-based
PySpark processing.

The SQL Warehouse provides analytical SQL execution
over structured Delta tables.

## 8. Development Workflow

- Develop and execute data pipelines in Databricks.
- Export notebook source files.
- Maintain local SQL scripts and configuration.
- Track source code changes in Git.
- Publish documentation and code to GitHub.

## 9. Security Standards

- Authentication credentials are excluded from Git.
- Original datasets remain outside the public repository.
- Only project code, documentation and approved
  analytical outputs are version-controlled.

## 10. Platform Constraints

- Free Edition compute quotas.
- Serverless-only execution environment.
- Restricted outbound network connectivity.
- Limited SQL Warehouse capacity.
- External BI connectivity must be validated.

## 11. Implementation Status

The environment configuration establishes the foundation
for subsequent Bronze, Silver and Gold implementation.

No production deployment or live financial transaction
processing is included in the project.
