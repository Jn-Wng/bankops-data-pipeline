
# BankOps — Architecture

## 1. Current architecture (AS-IS)

The implemented prototype runs locally and uses
a modular ETL architecture.

- FastAPI: simulated banking data source.
- Requests: REST API data extraction.
- Pandas: data transformation and validation.
- SQLite: relational data storage.
- Streamlit and Plotly: interactive analytics.

## 2. Proposed cloud architecture (TO-BE)

The proposed enterprise architecture uses Microsoft
Azure and follows the Medallion architecture pattern.

- Azure Data Factory: data ingestion and orchestration.
- Azure Data Lake Storage: centralized storage.
- Azure Databricks and PySpark: scalable processing.
- Delta Lake: analytical data tables.
- Databricks SQL: analytical queries.
- Power BI: business intelligence.

### Medallion layers

- Bronze: original data.
- Silver: cleaned and validated data.
- Gold: business-ready data and KPIs.

## 3. Production considerations

- Incremental data ingestion.
- Automated pipeline execution.
- Data quality controls.
- Monitoring and error management.
- Authentication and access control.
- Data governance and traceability.
- Cost optimization.

## 4. Implementation scope

The local ETL pipeline has been implemented.

The cloud architecture is a conceptual proposal
for future scalability and has not been deployed.
