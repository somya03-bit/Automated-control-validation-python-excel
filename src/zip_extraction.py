from zipfile import ZipFile
from pathlib import Path
from . import config as c

def run():
    archive = c.ZIP_DIR / f'MTX_SERVICE_CHARGE_{c.TODAY:%Y-%m-%d}.zip'
    if not archive.is_file():
        raise FileNotFoundError(archive)
    c.RAW_DIR.mkdir(parents=True, exist_ok=True)
    with ZipFile(archive) as z:
        # Prevent archive entries from escaping the extraction directory.
        destination = c.RAW_DIR.resolve()
        for member in z.infolist():
            target = (destination / member.filename).resolve()
            if not target.is_relative_to(destination):
                raise ValueError(f'Unsafe ZIP entry: {member.filename}')
        z.extractall(destination)
    print('Extracted:', archive.name)
