import pandas as pd
from . import config as c

FEEDS = ('TCP', 'SC', 'COMM')

def changes(old_row, new_row, columns):
    changed = []
    for col in columns:
        if col in ('COMMON', 'PROFILEDETAILID'):
            continue
        a = str(old_row.get(col, '') or '').strip().upper()
        b = str(new_row.get(col, '') or '').strip().upper()
        if a != b:
            changed.append(col)
    return ', '.join(changed)

def run():
    summaries, exceptions, services = {}, {}, []
    for feed in FEEDS:
        old_path = c.RUBIK / f'{c.OPCO}_{feed}_DATA_{c.YESTERDAY_TAG}.csv'
        new_path = c.RUBIK / f'{c.OPCO}_{feed}_DATA_{c.TODAY_TAG}.csv'
        if not old_path.exists() or not new_path.exists():
            raise FileNotFoundError(f'Missing daily {feed} snapshot: {old_path} or {new_path}')
        old = pd.read_csv(old_path, dtype=str).fillna('')
        new = pd.read_csv(new_path, dtype=str).fillna('')
        old.columns = old.columns.str.strip().str.upper()
        new.columns = new.columns.str.strip().str.upper()
        for frame in (old, new):
            if not {'COMMON', 'PROFILEDETAILID'}.issubset(frame.columns):
                raise KeyError(f'{feed}: COMMON and PROFILEDETAILID are required')
        old_keys, new_keys = set(old.COMMON), set(new.COMMON)
        removed = old.loc[old.COMMON.isin(old_keys - new_keys)].copy()
        added = new.loc[new.COMMON.isin(new_keys - old_keys)].copy()
        # Map identifiers to a representative old row, avoiding many-to-many merge expansion.
        old_by_id = old.drop_duplicates('PROFILEDETAILID').set_index('PROFILEDETAILID')
        new_ids = set(new.PROFILEDETAILID)
        shared_cols = sorted(set(old.columns) & set(new.columns))
        def tag_new(row):
            pid = row['PROFILEDETAILID']
            if pid not in old_by_id.index:
                return 'NEW ID'
            changed = changes(old_by_id.loc[pid], row, shared_cols)
            return 'UPDATED: ' + changed if changed else 'EXISTING - NO CHANGE'
        added['TAGGING'] = added.apply(tag_new, axis=1)
        removed['TAGGING'] = removed.PROFILEDETAILID.apply(lambda pid: 'REMOVED ID' if pid not in new_ids else 'EXISTING')
        exceptions[f'{feed}_NEW_NOT_IN_OLD'] = added
        exceptions[f'{feed}_OLD_NOT_IN_NEW'] = removed
        summaries[feed] = [new.COMMON.nunique(), old.COMMON.nunique(), len(removed), len(added)]
        service_col = 'SERVICE_TYPE' if 'SERVICE_TYPE' in new else ('SERVICE_TY' if 'SERVICE_TY' in new else None)
        if service_col:
            services.append(new.groupby(service_col, dropna=False).size().reset_index(name=f'{feed}_COUNT').rename(columns={service_col: 'SERVICE_TYPE'}))
    metrics = ['Total_Count_Current_day', 'Total_Count_Previous_day',
               'Total_Exceptions in previous not in current', 'Total_Exceptions in current not in previous']
    summary = pd.DataFrame({'Metric': metrics, **summaries})
    c.REPORT_DIR.mkdir(parents=True, exist_ok=True)
    output = c.REPORT_DIR / f'{c.OPCO}_CONFIGURATION_CHECK_{c.TODAY_TAG}.xlsx'
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        summary.to_excel(writer, sheet_name='FINAL_SUMMARY', index=False)
        for name, df in exceptions.items():
            df.to_excel(writer, sheet_name=name[:31], index=False)
        if services:
            result = services[0]
            for frame in services[1:]:
                result = result.merge(frame, on='SERVICE_TYPE', how='outer')
            result.fillna(0).to_excel(writer, sheet_name='SERVICE_TYPE_SUMMARY', index=False)
    print('Validation report:', output)
    return output
