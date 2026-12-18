import pandas as pd
from . import config as c

def load(name):
    path = c.RAW_DIR / f'{name}_{c.YESTERDAY_DMY}.csv'
    df = pd.read_csv(path, dtype=str)
    df.columns = df.columns.str.strip()
    return df

def remove_suffix_columns(df):
    df.columns = df.columns.str.replace(r'_(x|y)$', '', regex=True)
    return df.loc[:, ~df.columns.duplicated()].copy()

def run():
    ranges = load('MTX_COMMISSION_RANGE').drop_duplicates()
    details = load('MTX_COMMISSION_RANGE_DETAILS')
    tax = load('MTX_TAX_ON_COMMISSION').drop_duplicates(subset=[
        'COMMISSION_RANGE_ID', 'SERVICE_TYPE', 'PAYER_GRADE_CODE',
        'PAYEE_GRADE_CODE', 'TAX_PAYER', 'COMMISSION_TAX_ID',
        'PCT_TAX_ON_COMMISSION', 'FIXED_TAX_ON_COMMISSION'])
    merged = remove_suffix_columns(ranges.merge(details, on='COMMISSION_RANGE_ID', how='left'))
    keys = ['COMMISSION_RANGE_ID', 'SERVICE_TYPE', 'PAYER_GRADE_CODE', 'PAYEE_GRADE_CODE']
    merged = remove_suffix_columns(merged.merge(tax, on=keys, how='left'))
    merged['COMMON'] = merged.fillna('').astype(str).agg(''.join, axis=1)
    merged['PROFILEDETAILID'] = merged[['SERVICE_CHARGE_ID', 'COMMISSION_RANGE_ID', 'START_RANGE', 'COMMISSION_TAX_ID']].fillna('').astype(str).agg('|'.join, axis=1)
    output = c.RUBIK / f'{c.OPCO}_COMM_DATA_{c.TODAY_TAG}.csv'
    merged.to_csv(output, index=False)
    print('COMM:', len(merged), 'rows ->', output)
    return output
