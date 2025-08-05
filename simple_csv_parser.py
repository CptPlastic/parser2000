
import csv
import json
import yaml
import os

DATA_DIR = 'Data'
output_file = 'output.json'
filter_file = 'filter.yaml'

def find_csv_file(data_dir):
    for fname in os.listdir(data_dir):
        if fname.lower().endswith('.csv'):
            return os.path.join(data_dir, fname)
    return None


def parse_csv(input_file):
    with open(input_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)
    return data

def load_filter(filter_file):
    try:
        if filter_file.endswith('.yaml') or filter_file.endswith('.yml'):
            with open(filter_file, 'r', encoding='utf-8') as f:
                filt = yaml.safe_load(f)
        else:
            with open(filter_file, 'r', encoding='utf-8') as f:
                filt = json.load(f)
        col = filt.get('column')
        val = filt.get('value')
        # Support multiple values: if val is not a list, make it a list
        if col is not None:
            if isinstance(val, list):
                return col, val
            elif val is not None:
                return col, [val]
        return None, None
    except Exception:
        return None, None


def main():
    input_file = find_csv_file(DATA_DIR)
    if not input_file:
        print(f'No CSV file found in {DATA_DIR}/')
        return
    print(f'Parsing: {input_file}')
    data = parse_csv(input_file)
    col, values = load_filter(filter_file)
    if col and (values is not None and len(values) > 0):
        filtered = [row for row in data if row.get(col) in values]
        print(f'Filtered by {col} in {values}: {len(filtered)} rows')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(filtered, f, indent=2)
        print(f'Output written to {output_file}')
    elif col:
        # Output all values for that column
        col_values = [row.get(col) for row in data if col in row]
        print(f'All values for column "{col}": {len(col_values)} found')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(col_values, f, indent=2)
        print(f'Output written to {output_file}')
    else:
        filtered = data
        print(f'No filter applied. Parsed {len(filtered)} rows.')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(filtered, f, indent=2)
        print(f'Output written to {output_file}')

if __name__ == '__main__':
    main()
