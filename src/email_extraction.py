import os
from . import config as c

def run():
    if not c.MAILBOX:
        raise ValueError('Set CONTROL_MAILBOX before running Outlook extraction')
    import win32com.client
    c.ZIP_DIR.mkdir(parents=True, exist_ok=True)
    outlook = win32com.client.Dispatch('Outlook.Application').GetNamespace('MAPI')
    folder = outlook.Folders.Item(c.MAILBOX).Folders[c.MAIL_FOLDER]
    count = 0
    for mail in folder.Items:
        try:
            if mail.ReceivedTime.date() != c.TODAY:
                continue
            for attachment in mail.Attachments:
                name = os.path.basename(attachment.FileName)
                if name.lower().endswith(('.zip', '.csv')):
                    attachment.SaveAsFile(str(c.ZIP_DIR / name))
                    print('Downloaded:', name)
                    count += 1
        except Exception as exc:
            print('Skipping mail:', exc)
    print('Total downloaded:', count)
    return count
