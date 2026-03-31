import pandas as pd

# Function to analyze the structure of two Excel files

def analyze_excel_structures(file1, file2):
    # Read the Excel files into pandas DataFrames
    df1 = pd.read_excel(file1)
    df2 = pd.read_excel(file2)

    # Compare column names
    columns_file1 = set(df1.columns)
    columns_file2 = set(df2.columns)

    # Identify missing columns
    missing_in_file1 = columns_file2 - columns_file1
    missing_in_file2 = columns_file1 - columns_file2

    # Identify common columns
    common_columns = columns_file1 & columns_file2

    # Show formulas, if any (placeholders for demonstration)
    formulas_file1 = df1.apply(lambda x: x.astype(str).str.contains('=')).any()  # Dummy logic for finding formulas
    formulas_file2 = df2.apply(lambda x: x.astype(str).str.contains('=')).any()

    # Result summary
    results = {
        "missing_in_file1": list(missing_in_file1),
        "missing_in_file2": list(missing_in_file2),
        "common_columns": list(common_columns),
        "formulas_in_file1": formulas_file1.tolist(),
        "formulas_in_file2": formulas_file2.tolist()
    }

    return results

# Example usage:
# result = analyze_excel_structures('file1.xlsx', 'file2.xlsx')
# print(result)
