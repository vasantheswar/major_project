
import pandas as pd
import os

# Load dataset
file_path = 'server/sample_data/mbti_sample_dataset.csv'
try:
    df = pd.read_csv(file_path)
    
    with open('balance_results.txt', 'w', encoding='utf-8') as f:
        print(f"Total dataset size: {len(df)}", file=f)
        
        # Check first 300 rows (what we trained on)
        df_head = df.head(300)
        print("\nClass distribution in first 300 rows:", file=f)
        print(df_head['type'].value_counts(), file=f)
        
        # Check full dataset distribution
        print("\nFull dataset distribution:", file=f)
        print(df['type'].value_counts(), file=f)
        
    print("Done! Results written to balance_results.txt")
except Exception as e:
    print(f"Error reading dataset: {e}")
