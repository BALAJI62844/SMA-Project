import pandas as pd

# Load your dataset (update the file path as needed)
df = pd.read_csv('C:\sma\ipl_fan_data.csv')

# Function to preprocess the data
def preprocess_data(df):
    # Convert the timestamp column to datetime format
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Extract the year from the timestamp
    df['year'] = df['timestamp'].dt.year
    
    # Extract the month in period format (e.g., '2025-05' for May 2025)
    df['month'] = df['timestamp'].dt.to_period('M')
    
    # Return the processed dataframe
    return df

# Preprocess the data
df = preprocess_data(df)

# Optionally, print the first few rows of the processed data
print(df.head())

# You can now continue with any further analysis or save the processed data
# For example, save to a new CSV file:
# df.to_csv('processed_data.csv', index=False)
