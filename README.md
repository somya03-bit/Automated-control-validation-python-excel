# Automated Control Validation and Data Reconciliation

### End-to-End Python Automation for Data Extraction, Cleaning, Reconciliation, and Exception Reporting

**Author:** Somya Singhal

**Technologies:** Python | Pandas | SQL | Outlook Automation | Excel | ETL | Data Validation

---

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [Problem Statement](#-problem-statement)
3. [Tools and Technologies](#️-tools-and-technologies)
4. [Automation Workflow](#-automation-workflow)
   - [Step 1: Automated Email Extraction](#step-1-automated-email-extraction)
   - [Step 2: ZIP File Extraction](#step-2-zip-file-extraction)
   - [Step 3: TCP Data Cleaning](#step-3-tcp-data-cleaning)
   - [Step 4: Commission Data Processing](#step-4-commission-data-processing)
   - [Step 5: Service Charge Data Processing](#step-5-service-charge-data-processing)
   - [Step 6: Automated Data Reconciliation](#step-6-automated-data-reconciliation)
   - [Step 7: Automated Excel Reporting](#step-7-automated-excel-reporting)
5. [Project Folder Structure](#-project-folder-structure)
6. [Key Insights](#-key-insights)
7. [Business Impact](#-business-impact)
8. [Installation](#️-installation)
9. [Validation Methodology](#-validation-methodology)
10. [Validation Considerations](#-validation-considerations)
11. [Data Security](#-data-security)
12. [Future Enhancements](#-future-enhancements)
13. [Author](#-author)
14. [Project Highlights](#-project-highlights)

---

## 📌 Project Overview

---

## 📌 Project Overview

This project is an end-to-end Python-based automation solution designed to streamline daily control validation and data reconciliation processes.

The system automates the extraction, cleaning, transformation, comparison, and validation of transaction configuration data.

It processes three major configuration datasets:

- **TCP:** Transaction Configuration Data
- **SC:** Service Charge Configuration
- **COMM:** Commission Configuration

The automation compares current-day and previous-day configuration records to identify newly added, removed, and modified configurations.

It generates Excel-based reconciliation summaries and exception reports to support operational monitoring and data quality assurance.

---

## 🎯 Problem Statement

Manual configuration validation involves several repetitive activities:

- Downloading daily configuration files from Outlook.
- Extracting compressed ZIP files.
- Cleaning and standardizing raw CSV datasets.
- Consolidating commission and service charge configurations.
- Comparing current-day and previous-day records.
- Identifying new, removed, and modified configurations.
- Preparing Excel reconciliation reports.
- Distributing validation summaries.

These activities are time-consuming and prone to manual errors.

### Objective

Develop an automated Python solution that:

1. Eliminates repetitive manual data extraction.
2. Standardizes configuration data cleaning.
3. Automates daily reconciliation.
4. Identifies configuration changes.
5. Generates structured exception reports.
6. Improves operational control monitoring.

---

## 🛠️ Tools and Technologies

| Technology | Purpose |
|------------|---------|
| Python | End-to-end workflow automation |
| Pandas | Data cleaning, transformation, and reconciliation |
| Win32com | Outlook email attachment extraction |
| ZIPFILE | Automated ZIP extraction |
| OS | File and directory management |
| Glob | Latest file identification |
| Datetime | Date-based processing |
| OpenPyXL | Excel report generation |
| Shutil | Automated report distribution |
| CSV | Data storage and processing |
| Microsoft Excel | Validation and exception reporting |
| Git & GitHub | Version control and documentation |

---

## 🔄 Automation Workflow

The automation follows seven major stages.

### Step 1: Automated Email Extraction

- Connects to Microsoft Outlook using Python.
- Accesses the configured mailbox and email folder.
- Filters emails based on the received date.
- Downloads ZIP and CSV attachments.
- Saves attachments to the configured input directory.

**Python Libraries:**

`win32com.client`, `os`, `datetime`

### Step 2: ZIP File Extraction

- Identifies the expected date-specific ZIP archive.
- Extracts compressed configuration files.
- Stores extracted files in the raw-data directory.

**Python Libraries:**

`zipfile`, `os`

### Step 3: TCP Data Cleaning

The TCP cleaning process performs the following operations:

- Identifies the latest TCP CSV file.
- Removes unnecessary header rows.
- Removes `[STARTDATA]` and `[ENDDATA]` markers.
- Removes footer records.
- Standardizes column names.
- Removes leading and trailing spaces.
- Handles missing values.
- Creates a common comparison column.
- Exports the cleaned dataset.

**Output:**

`MW_TCP_DATA_YYYYMMDD.csv`

### Step 4: Commission Data Processing

The commission processing module consolidates:

- Commission ranges
- Commission range details
- Tax-on-commission configurations

**Processing Activities:**

- Remove duplicate records.
- Perform left joins between configuration tables.
- Standardize column names.
- Generate comparison keys.
- Export consolidated commission data.

**Output:**

`MW_COMM_DATA_YYYYMMDD.csv`

### Step 5: Service Charge Data Processing

The service charge processing module consolidates:

- Service charge configurations
- Service charge versions
- Service charge range details
- Service charge ranges
- Tax-on-service-charge configurations

**Processing Activities:**

- Remove duplicate records.
- Merge related configuration datasets.
- Standardize configuration fields.
- Generate unique comparison identifiers.
- Export consolidated service charge data.

**Output:**

`MW_SC_DATA_YYYYMMDD.csv`

### Step 6: Automated Data Reconciliation

The reconciliation process compares current-day and previous-day datasets.

Two comparison fields are used:

**COMMON**

A concatenated representation of the configuration record.

**PROFILEDETAILID**

A configuration identifier used to match records across reporting dates.

The process identifies:

| Exception Type | Description |
|----------------|-------------|
| NEW ID | Configuration identifier exists only in current-day data |
| REMOVED ID | Configuration identifier exists only in previous-day data |
| UPDATED | Existing configuration identifier with changed values |
| EXISTING | Configuration identifier exists in both datasets |

The comparison uses:

- Pandas merge operations
- Set-based comparisons
- Record-level matching
- Column-level difference detection

**Note:** Updated-record classification requires additional validation when multiple rows share the same identifier.

### Step 7: Automated Excel Reporting

The final validation workbook contains:

**1. FINAL_SUMMARY**

- Current-day record counts
- Previous-day record counts
- Previous-day exceptions missing in current-day data
- Current-day exceptions missing in previous-day data

**2. TCP Exception Reports**

- TCP_NEW_NOT_IN_OLD
- TCP_OLD_NOT_IN_NEW

**3. SC Exception Reports**

- SC_NEW_NOT_IN_OLD
- SC_OLD_NOT_IN_NEW

**4. COMM Exception Reports**

- COMM_NEW_NOT_IN_OLD
- COMM_OLD_NOT_IN_NEW

**5. SERVICE_TYPE_SUMMARY**

Service-level configuration counts, where the required source columns are available.

**Final Output:**

`MW_CONFIGURATION_CHECK_YYYYMMDD.xlsx`

---

## 📂 Project Folder Structure

```text
automated-control-validation/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── email_extraction.py
│   ├── zip_extraction.py
│   ├── tcp_data_cleaning.py
│   ├── commission_processing.py
│   ├── service_charge_processing.py
│   ├── configuration_validation.py
│   └── report_distribution.py
│
├── notebooks/
│   └── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── reports/
│
├── dashboard/
│   └── README.md
│
└── docs/
    └── methodology.md
```

The structure represents the recommended modular organization of the project.

---

## 📊 Key Insights

### 1. Daily Configuration Monitoring

The system enables comparison of consecutive daily configuration snapshots.

### 2. New Configuration Detection

Identifies newly introduced configuration records requiring review.

### 3. Removed Configuration Detection

Highlights configuration records that are no longer present in the latest dataset.

### 4. Configuration Change Identification

Supports identification of changes in existing commission, service charge, and transaction configurations.

### 5. Automated Exception Reporting

Generates structured exception reports to support investigation.

### 6. Operational Monitoring

Provides standardized daily validation summaries.

---

## 💼 Business Impact

The automation is designed to provide the following benefits:

- Reduced repetitive manual processing.
- Improved consistency of configuration validation.
- Faster identification of configuration changes.
- Standardized reconciliation reporting.
- Better visibility into operational exceptions.
- Reduced dependency on manual Excel preparation.
- Improved repeatability of daily control checks.

These are expected operational benefits rather than independently measured performance improvements.

---

## ⚙️ Installation

### Prerequisites

- Python 3.x
- Windows operating system
- Microsoft Outlook desktop
- Access to the configured input and output directories

### Step 1: Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/automated-control-validation.git
```

### Step 2: Navigate to Project Directory

```bash
cd automated-control-validation
```

### Step 3: Install Dependencies

```bash
pip install pandas openpyxl pywin32
```

### Step 4: Configure Environment

Update the following settings in your local configuration:

- Outlook mailbox
- Outlook folder
- Input directory
- Output directory
- Reporting date
- Country or operating company

Do not commit internal network paths, mailbox addresses, or credentials.

### Step 5: Execute Automation

Run the integrated Python script in an authorized Windows environment.

The recommended modular structure requires an execution entry point before individual modules can be run as a complete pipeline.

---

## 📋 Validation Methodology

The reconciliation process uses the following approach:

**1. Data Preparation**

Clean and standardize current-day and previous-day datasets.

**2. Comparison Key Generation**

Create record-level comparison fields.

**3. Record Comparison**

Compare configuration records across reporting dates.

**4. Exception Identification**

Identify new, removed, and modified configurations.

**5. Exception Classification**

Assign exception categories based on configuration identifiers and field differences.

**6. Summary Generation**

Calculate record counts and exception totals.

**7. Report Export**

Generate the final Excel reconciliation workbook.

---

## 🔍 Validation Considerations

Before production deployment, the following checks are recommended:

- Validate required source files and columns.
- Verify that the latest input file belongs to the intended date.
- Check for duplicate configuration identifiers.
- Validate join cardinality to prevent duplicate row multiplication.
- Review column suffix handling after merges.
- Standardize service-type column naming.
- Test updated-record classification.
- Add exception handling and execution logging.

---

## 🔐 Data Security

This project may process confidential operational configuration data.

For public GitHub repositories:

- Do not upload actual transaction data.
- Do not publish internal IP addresses or network paths.
- Do not expose corporate mailbox identifiers.
- Do not commit credentials.
- Do not publish proprietary commission or tax configuration details without authorization.
- Use synthetic datasets for demonstrations.

---

## 🚀 Future Enhancements

- Automated job scheduling.
- Multi-country configuration validation.
- Centralized configuration management.
- Automated exception email notifications.
- Enhanced error handling and logging.
- Power BI dashboard integration.
- Historical configuration trend analysis.
- Automated data quality checks.
- Unit testing and validation controls.

---

## 👩‍💻 Author

**Somya Singhal**

Python | SQL | Data Automation | Data Reconciliation | Data Quality

---

## ⭐ Project Highlights

- End-to-end Python automation
- Outlook attachment extraction
- Automated ZIP processing
- CSV data cleaning and transformation
- Multi-table configuration integration
- Daily configuration reconciliation
- Exception identification and classification
- Automated Excel reporting
- Operational control monitoring

---

**Project:** Automated Control Validation and Data Reconciliation

**Repository:** `automated-control-validation`
