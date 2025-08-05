import csv
import os

DATA_DIR = 'Data'

def find_csv_file(data_dir):
    for fname in os.listdir(data_dir):
        if fname.lower().endswith('.csv'):
            return os.path.join(data_dir, fname)
    return None

def get_columns(csv_file):
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return reader.fieldnames

def insert_temp_row(csv_file, row_dict):
    columns = get_columns(csv_file)
    # Fill missing columns with empty string
    temp_row = {col: row_dict.get(col, '') for col in columns}
    with open(csv_file, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writerow(temp_row)
    print('Temporary row inserted.')

def main():
    csv_file = find_csv_file(DATA_DIR)
    if not csv_file:
        print(f'No CSV file found in {DATA_DIR}/')
        return
    print(f'CSV file: {csv_file}')
    columns = get_columns(csv_file)
    print('Columns:', columns)
    print('Enter values for the temporary row (leave blank for empty):')
    row_dict = {}
    for col in columns:
        val = input(f'{col}: ')
        row_dict[col] = val
    insert_temp_row(csv_file, row_dict)

if __name__ == '__main__':
    main()
