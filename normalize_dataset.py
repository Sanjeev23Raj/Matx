import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Load the dataset
df = pd.read_csv('augmented_dataset_3000.csv')

# 1. Preprocessing: Convert all plot_area to sqft
def convert_to_sqft(row):
    if row['area_unit'] == 'sqm':
        return row['plot_area'] * 10.7639
    return row['plot_area']

df['plot_area_sqft'] = df.apply(convert_to_sqft, axis=1)

# Drop redundant columns
df_clean = df.drop(['id', 'plot_area', 'area_unit'], axis=1)

# Separate numerical columns to normalize
# Including target variables in this case, typical in some ML pipelines, 
# although often only input features are normalized. I will normalize all numerical.
numerical_cols = ['plot_area_sqft', 'floors', 'parking', 'cement_bags', 'steel_tons', 'sand_tons', 'bricks_count']

# Initialize the scaler
scaler = MinMaxScaler()

# Apply normalization
df_clean[numerical_cols] = scaler.fit_transform(df_clean[numerical_cols])

# Rearrange columns if needed
cols = ['nl_query', 'plot_area_sqft', 'floors', 'parking', 'cement_bags', 'steel_tons', 'sand_tons', 'bricks_count']
df_final = df_clean[cols]

# Save to new dataset
output_filename = 'preprocessed_dataset.csv'
df_final.to_csv(output_filename, index=False)

print(f"Data preprocessing and normalization complete. Saved to {output_filename}.")
