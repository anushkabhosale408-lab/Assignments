
import pandas as pd
import os
import glob

folder = "data"

for file in glob.glob(os.path.join(folder, "*.csv")):
    print("\n" + "=" * 60)
    print("FILE:", os.path.basename(file))

    df = pd.read_csv(file)

    print("Rows and Columns:", df.shape)
    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nFirst 3 Rows:")
    print(df.head(3).to_string())

    print("\nData Types:")
    print(df.dtypes)
    
print("\nDATASET INSPECTION COMPLETED!")
