import streamlit as st
import pandas as pd
import os
import yaml

DATA_DIR = 'Data'

def find_csv_file(data_dir):
    for fname in os.listdir(data_dir):
        if fname.lower().endswith('.csv'):
            return os.path.join(data_dir, fname)
    return None

st.title('CSV Data Viewer')

csv_file = find_csv_file(DATA_DIR)
if not csv_file:
    st.error(f'No CSV file found in {DATA_DIR}/')
    st.stop()

st.success(f'Loaded CSV: {csv_file}')
df = pd.read_csv(csv_file)

st.write('## Data Preview')
st.dataframe(df)



st.write('## Filter Data')
col = st.selectbox('Select column to filter', df.columns)
values = st.multiselect('Select value(s)', sorted(df[col].unique()))

st.markdown('<span style="color:green;font-weight:bold;">Use the button below to generate filtered data and output files.</span>', unsafe_allow_html=True)
generate_data = st.button('🚀 Generate Data', key='generate_data', type='primary', help='Generate filtered data and output files.')
reload_data = st.button('🔄 Reload Data', key='reload_data', help='Reload the CSV data from disk.')

if reload_data:
    df = pd.read_csv(csv_file)
    st.success('Data reloaded from CSV! Please scroll up to see the refreshed data.')

if generate_data:
    # Save filter to filter.yaml
    filter_dict = {'version': '1.0.0', 'column': col, 'value': values if values else None}
    with open('filter.yaml', 'w') as f:
        yaml.dump(filter_dict, f)
    st.success('filter.yaml updated!')
    # Apply filter and show filtered data
    if values:
        filtered_df = df[df[col].isin(values)]
        st.write(f'Filtered by {col}:')
        st.dataframe(filtered_df)
        st.download_button('Download filtered data as CSV', filtered_df.to_csv(index=False), file_name='filtered_data.csv')
        # Save to output.json
        filtered_records = filtered_df.to_dict(orient='records')
        for rec in filtered_records:
            rec['version'] = '1.0.0'
        import json
        with open('output.json', 'w') as f:
            json.dump(filtered_records, f, indent=2)
        st.success('output.json generated!')
    else:
        st.write('No filter applied.')
        st.download_button('Download all data as CSV', df.to_csv(index=False), file_name='all_data.csv')
        all_records = df.to_dict(orient='records')
        for rec in all_records:
            rec['version'] = '1.0.0'
        import json
        with open('output.json', 'w') as f:
            json.dump(all_records, f, indent=2)
        st.success('output.json generated!')

with st.expander('Danger Zone: Remove Row', expanded=False):
    st.markdown('<span style="color:red;font-weight:bold;">Be careful! This will permanently remove rows from your CSV.</span>', unsafe_allow_html=True)
    remove_col = st.selectbox('Select column to match for removal', df.columns, key='remove_col')
    remove_val = st.text_input('Value to match for removal', key='remove_val')
    if st.button('Remove Row', key='remove_row', help='This will delete rows permanently.', type='primary'):
        before = len(df)
        df = df[df[remove_col] != remove_val]
        df.to_csv(csv_file, index=False)
        st.success(f'Removed rows where {remove_col} == {remove_val}. {before - len(df)} row(s) removed.')


with st.expander('Safe Zone: Insert Temporary Row', expanded=False):
    st.markdown('<span style="color:green;font-weight:bold;">Insert a new row into your CSV. This is a safe operation.</span>', unsafe_allow_html=True)
    insert_row_trigger = st.button('Insert Row', key='insert_row', help='Add a new row to the CSV.', type='primary')
    if insert_row_trigger:
        new_row = {}
        for c in df.columns:
            new_row[c] = st.text_input(f'Value for {c}', key=f'row_{c}')
        if st.button('Confirm Insert', key='confirm_insert', type='primary'):
            df = df.append(new_row, ignore_index=True)
            df.to_csv(csv_file, index=False)
            st.success('Temporary row inserted! Please reload the app to see changes.')
