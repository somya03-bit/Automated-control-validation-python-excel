import os
from pathlib import Path
from datetime import date, timedelta

OPCO = os.getenv('CONTROL_OPCO', 'MW')
BASE = Path(os.environ.get('CONTROL_BASE_DIR', './workspace'))
RUBIK = BASE / 'Rubik' / OPCO
ZIP_DIR = RUBIK / 'zip'
RAW_DIR = RUBIK / 'Raw'
REPORT_DIR = BASE / OPCO
SUMMARY_DIR = BASE / 'Rubik' / 'Summary'
MAILBOX = os.getenv('CONTROL_MAILBOX', '')
MAIL_FOLDER = os.getenv('CONTROL_MAIL_FOLDER', 'MW DUMP')
TODAY = date.today()
TODAY_TAG = TODAY.strftime('%Y%m%d')
YESTERDAY_TAG = (TODAY - timedelta(days=1)).strftime('%Y%m%d')
YESTERDAY_DMY = (TODAY - timedelta(days=1)).strftime('%d%m%Y')
