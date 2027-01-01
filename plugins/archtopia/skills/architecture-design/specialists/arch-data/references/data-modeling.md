# Data Modeling Reference

This file adds to `../instructions.md`. Storage selection, pipelines, quality, lineage and
classification stand there and are not repeated here.

**Source:** DAMA-DMBOK, dimensional modeling, Data Mesh

## Data Architecture Principles

| Principle | Description |
|-----------|-------------|
| **Data as an asset** | Data has value and must be managed |
| **Data quality** | Accurate, complete, timely |
| **Data governance** | Policies and processes |
| **Data security** | Protect sensitive data |
| **Data integration** | Connect data sources |
| **Data privacy** | Respect user privacy |

## Relational Modeling

### Normal Forms

| Form | Rule |
|------|------|
| **1NF** | Atomic values, no repeating groups |
| **2NF** | 1NF + no partial dependencies |
| **3NF** | 2NF + no transitive dependencies |

### Cardinality

| Type | Symbol | Example |
|------|--------|---------|
| One-to-One | 1:1 | User ↔ Profile |
| One-to-Many | 1:N | User → Orders |
| Many-to-Many | M:N | Students ↔ Courses |

## Dimensional Modeling

### Star Schema

```
             Time
              |
Product -- Fact_Sales -- Location
```

Each dimension joins directly to the fact table. Declare the fact grain and
dimension keys before choosing measures or handling slowly changing dimensions.

## NoSQL Modeling

| Type | Query Pattern |
|------|---------------|
| Document | Flexible queries |
| Key-Value | Get/Put by key |
| Column-Family | Range scans |
| Graph | Traversal |

## Quality Measures

| Dimension | Measurement in practice |
|-----------|-------------------------|
| **Accuracy** | Compare with a trusted observation or reference source |
| **Validity** | Schema and business-rule validation |
| **Completeness** | Reconcile expected records and required-field coverage |

## Data Tools

Check that a tool is still maintained before you propose it.

| Category | Tools |
|----------|-------|
| **Orchestration** | Airflow, Prefect, Dagster |
| **Processing** | Spark, Flink, Kafka Streams |
| **Storage** | S3, Delta Lake, Iceberg |
| **Catalog** | DataHub, Amundsen, OpenMetadata |
| **Quality** | Great Expectations, dbt tests |
