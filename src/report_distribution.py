import shutil
from . import config as c

def run(report_path):
    c.SUMMARY_DIR.mkdir(parents=True, exist_ok=True)
    target = c.SUMMARY_DIR / report_path.name
    shutil.copy2(report_path, target)
    print('Copied report:', target)
    return target
