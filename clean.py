# Import pandas
import pandas as pd

# Load the messy sales dataset
df = pd.read_csv("data/messy_sales.csv")

# Display information about the dataset
print(df.info())

# Count missing values in each column
print(df.isnull().sum())

# Exercise 1: Data Quality Issues
#
# 1. Order ID has 31 missing values (about 0.65%).
#    These are essential identifiers needed to track orders.
#
# 2. Customer ID has 362 missing values (about 7.54%).
#    Missing customer information makes it harder to track purchases.
#
# 3. Region has 111 missing values (about 2.31%).
#    Missing regions make geographic sales analysis less reliable.

# Exercise 2: Standardize column names
df.columns = df.columns.str.lower().str.replace(' ', '_')

# Print updated column names
print(df.columns.tolist())

# Exercise 3: Handle missing values

# Record the original shape
print("Shape before cleaning:", df.shape)

# Fill missing quantity values with the average quantity
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

# Drop rows missing essential order identifiers
# These rows cannot be reliably tracked without an order ID or date.
df = df.dropna(subset=['order_id', 'order_date'])

# Display the new shape
print("Shape after cleaning:", df.shape)

# Check remaining missing values
print(df.isnull().sum())

# Exercise 4: Fix data types

# Convert order_date to datetime
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

# Count dates that could not be converted
print("Invalid dates:", df['order_date'].isna().sum())

# Convert unit_price from strings to floats
# Remove dollar signs and commas before conversion.
df['unit_price'] = df['unit_price'].str.replace('$', '', regex=False)
df['unit_price'] = df['unit_price'].str.replace(',', '', regex=False)
df['unit_price'] = df['unit_price'].astype(float)

# Convert quantity_sold to integer
df['quantity_sold'] = df['quantity_sold'].astype(int)

# Calculate revenue
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

# Display data types
print(df.dtypes)

# Exercise 5: Check for duplicate rows

# Count duplicate rows
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Print the updated shape
print("Shape after removing duplicates:", df.shape)

# Exercise 6: Describe the cleaned data

# Display summary statistics
print(df.describe())

# Count rows with the placeholder quantity
print("Placeholder rows:", (df['quantity_sold'] == 9999).sum())

# Remove rows with the invalid placeholder quantity
# 9,999 is not a realistic order quantity; it was entered as a placeholder.
df = df[df['quantity_sold'] != 9999]

# Display the updated shape
print("Shape after removing placeholders:", df.shape)

# Confirm negative revenues are still present
print("Negative revenue rows:", (df['revenue'] < 0).sum())

# Exercise 7: Save the cleaned data

# Save the cleaned DataFrame to a CSV file
df.to_csv("data/clean_sales.csv", index=False)

# Reload the CSV without parsing dates
check_df = pd.read_csv("data/clean_sales.csv")
print(check_df.info())

# Reload the CSV with order_date parsed as datetime
check_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(check_df.info())