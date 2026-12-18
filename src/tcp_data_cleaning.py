import pandas as pd
from . import config as c

def run():
    candidates = list(c.ZIP_DIR.glob('TCP_DUMP_REPORT_*.csv'))
    if not candidates:
        raise FileNotFoundError('No TCP_DUMP_REPORT_*.csv in ' + str(c.ZIP_DIR))
    source = max(candidates, key=lambda p: p.stat().st_mtime)
    print('Selected TCP:', source.name)
    df = pd.read_csv(source, skiprows=4, dtype=str, low_memory=False)
    df.columns = df.columns.str.strip()
    df.rename(columns={'PROFILE_DETAIL_ID': 'PROFILEDETAILID'}, inplace=True)
    first = df.iloc[:, 0].fillna('').str.strip()
    df = df.loc[~first.isin(['[STARTDATA]', '[ENDDATA]']) & ~first.str.contains('Number of records', case=False, na=False)].copy()
    df = df.apply(lambda col: col.str.strip()).fillna('').reset_index(drop=True)
    df['COMMON'] = df.astype(str).agg(''.join, axis=1)
    c.RUBIK.mkdir(parents=True, exist_ok=True)
    output = c.RUBIK / f'{c.OPCO}_TCP_DATA_{c.TODAY_TAG}.csv'
    df.to_csv(output, index=False, encoding='utf-8-sig')
    print('TCP:', len(df), 'rows ->', output)
    return output
