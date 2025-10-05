import pandas
import re

def validate_name(name: str) -> bool:
    return name.replace('_', 'a').isalpha()

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    all_columns = df.columns.tolist()

    # Validating column names
    for name in all_columns + [new_column]:
        if not validate_name(name):
            return pandas.DataFrame([])

    # Validating role
    role_columns = re.split(r'([+\-*/])', role)

    # Validating correctness of the role
    if len(role_columns) != 3:
        return pandas.DataFrame([])

    role_column_1 = role_columns[0].strip()
    role_column_2 = role_columns[2].strip()
    operation = role_columns[1].strip()

    # Validating role column names
    if not validate_name(role_column_1) or not validate_name(role_column_2):
        return pandas.DataFrame([])

    if not role_column_1 in all_columns or not role_column_2 in all_columns:
        return pandas.DataFrame([])

    # Validating role operation
    if operation not in ['+', '-', '*', '/']:
        return pandas.DataFrame([])

    # Calculating the values for the new column
    new_column_values = []

    for value_1, value_2 in zip(df[role_column_1], df[role_column_2]):
        new_value = None  # default value to avoid referencing it before assignment
        if operation == '+':
            new_value = value_1 + value_2
        elif operation == '-':
            new_value = value_1 - value_2
        elif operation == '*':
            new_value = value_1 * value_2
        elif operation == '/':
            new_value = value_1 / value_2
        new_column_values.append(new_value)

    df[new_column] = new_column_values

    return df
