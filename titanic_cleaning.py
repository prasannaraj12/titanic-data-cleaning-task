import pandas as pd

# Load the dataset
df = pd.read_csv('Titanic-Dataset.csv')

# Check for missing values
print("Missing values:\n", df.isnull().sum())

# Example: Fill missing 'Age' with median
if 'Age' in df.columns:
    df['Age'].fillna(df['Age'].median(), inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Check data types
print("Data types:\n", df.dtypes)

# Save cleaned data
df.to_csv('Titanic-Dataset-Cleaned.csv', index=False)