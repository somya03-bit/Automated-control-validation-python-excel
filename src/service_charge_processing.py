import pandas as pd
from . import config as c

def load(name):
    path = c.RAW_DIR / f'{name}_{c.YESTERDAY_DMY}.csv'
    df = pd.read_csv(path, dtype=str)
    df.columns = df.columns.str.strip()
    return df

def run():
    service = load('MTX_SERVICE_CHARGE')
    versions = load('MTX_SERVICE_CHARGE_VERSION').drop_duplicates()
    details = load('MTX_SERV_CHRG_RANGE_DETAILS').drop_duplicates()
    ranges = load('MTX_SERVICE_CHARGE_RANGE').drop_duplicates()
    tax = load('MTX_TAX_ON_SERVICE_CHARGE').drop_duplicates(subset=[
        'SERVICE_CHARGE_ID', 'SERVICE_TYPE', 'TAX_PAYER_TYPE',
        'SERVICE_CHARGE_TAX_ID', 'PCT_TAX_ON_SERVICE_CHARGE',
        'FIXED_TAX_ON_SERVICE_CHARGE', 'TAX_ON_SERVICECHARGE'])
    merged = (service.merge(versions, on='SERVICE_CHARGE_ID', how='left', suffixes=('', '_1'))
              .merge(details, on='SERVICE_CHARGE_ID', how='left', suffixes=('', '_2'))
              .merge(ranges, on='SERVICE_CHARGE_RANGE_ID', how='left', suffixes=('', '_3')))
    tax_columns = ['SERVICE_CHARGE_ID', 'SERVICE_TYPE', 'TAX_PAYER_TYPE',
                   'SERVICE_CHARGE_TAX_ID', 'PAYER_GRADE_CODE', 'PAYEE_GRADE_CODE',
                   'PCT_TAX_ON_SERVICE_CHARGE', 'FIXED_TAX_ON_SERVICE_CHARGE', 'TAX_ON_SERVICECHARGE']
    keys = ['SERVICE_CHARGE_ID', 'SERVICE_TYPE', 'PAYER_GRADE_CODE', 'PAYEE_GRADE_CODE']
    merged = merged.merge(tax[tax_columns], on=keys, how='left')
    merged.columns = merged.columns.str.replace(r'_[1234]$', '', regex=True)
    merged = merged.loc[:, ~merged.columns.duplicated()].copy()
    merged['COMMON'] = merged.fillna('').astype(str).agg(''.join, axis=1)
    merged['PROFILEDETAILID'] = merged[['SERVICE_CHARGE_ID', 'SERVICE_CHARGE_RANGE_ID', 'START_RANGE', 'SERVICE_CHARGE_TAX_ID']].fillna('').astype(str).agg('|'.join, axis=1)
    output = c.RUBIK / f'{c.OPCO}_SC_DATA_{c.TODAY_TAG}.csv'
    merged.to_csv(output, index=False)
    print('SC:', len(merged), 'rows ->', output)
    return output
