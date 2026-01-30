import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def process_data():
    input_file = "download/data.tsv"
    output_dir = "brick"
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "data.parquet")

    # Read TSV
    df = pd.read_csv(input_file, sep='\t')

    # Rename columns to snake_case
    rename_map = {
        'NO.': 'record_id',
        'compound_name': 'compound_name',
        'IUPAC_name': 'iupac_name',
        'SMILES': 'smiles',
        'CID': 'pubchem_cid',
        'logBB': 'log_bb',
        'BBB+/BBB-': 'bbb_permeability',
        'Inchi': 'inchi',
        'threshold': 'threshold',
        'reference': 'reference',
        'group': 'group',
        'comments': 'comments'
    }
    df = df.rename(columns=rename_map)

    # Ensure correct data types
    # log_bb might have missing values or 'NaN'
    df['log_bb'] = pd.to_numeric(df['log_bb'], errors='coerce')
    
    # Convert object columns to string explicitly to avoid pyarrow issues with mixed types
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].astype(str)

    # Write to Parquet
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_file)
    
    print(f"Processed {len(df)} records and saved to {output_file}")

if __name__ == "__main__":
    process_data()
