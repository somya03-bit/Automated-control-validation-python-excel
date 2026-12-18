# Automated Control Validation and Data Reconciliation

Modularized Python workflow for Outlook extraction, TCP/SC/COMM cleaning, daily reconciliation and Excel reporting.

## Setup

Requires **Windows**, Outlook desktop, Python 3.10+ and mailbox/share access.

```powershell
pip install -r requirements.txt
$env:CONTROL_MAILBOX = "your-authorized-mailbox@example.com"
$env:CONTROL_MAIL_FOLDER = "MW DUMP"
$env:CONTROL_BASE_DIR = "C:\path\to\your\authorized\TCP_Automation"
python -m src.main
```

Set `CONTROL_OPCO` (default `MW`) if needed. The default directory layout is `CONTROL_BASE_DIR/Rubik/MW/{zip,Raw}` and reports are written to `CONTROL_BASE_DIR/MW`.

## Pipeline

1. `email_extraction.py`: download today's ZIP/CSV Outlook attachments.
2. `zip_extraction.py`: extract date-specific service-charge ZIP.
3. `tcp_data_cleaning.py`: clean latest TCP CSV.
4. `commission_processing.py`: merge commission ranges/details/taxes.
5. `service_charge_processing.py`: merge service charge/version/range/tax data.
6. `configuration_validation.py`: compare daily snapshots and write Excel exceptions.
7. `report_distribution.py`: copy Excel summary.

`src/main.py` executes the steps in sequence. Previous-day TCP, SC and COMM snapshots must already exist.

## Cautions

This is a **refactor of the supplied workflow, not an end-to-end tested production release**. Validate output against your original process. The original suffix-removal and duplicate-column logic can discard information, joins may multiply rows, and `PROFILEDETAILID` may not be unique. The updated validation uses the first previous-day row per ID when tagging changes; this is not sufficient for repeated IDs. Verify date naming, source schemas, Outlook availability, and reconciliation results before operational use.

No corporate paths, email addresses, or operational datasets are included. Do not publish real data or proprietary configuration logic without approval.

**Author:** Somya Singhal
