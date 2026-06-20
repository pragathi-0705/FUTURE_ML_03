import pandas as pd
import os

def import_real_jds():
    source_file = r"C:\Users\praga\.gemini\antigravity\scratch\resume-screening-system\job_descriptions.csv"
    target_file = r"C:\Users\praga\.gemini\antigravity\scratch\resume-screening-system\data\job_descriptions.csv"
    
    print("Reading a sample of the real job descriptions dataset...")
    # The file is very large (1.7GB), so we will read only the first 5000 rows to save memory,
    # and then sample 50 distinct job roles to keep the UI snappy.
    try:
        df = pd.read_csv(source_file, nrows=5000)
        
        # Rename columns to match what app.py expects
        if 'Job Title' in df.columns and 'Job Description' in df.columns:
            df = df.rename(columns={'Job Title': 'job_title', 'Job Description': 'description'})
            
            # Keep only the necessary columns
            df = df[['job_title', 'description']]
            
            # Drop duplicates if any
            df = df.drop_duplicates(subset=['job_title'])
            
            # Take a sample
            sample_size = min(50, len(df))
            sampled_df = df.sample(n=sample_size, random_state=42)
            
            # Save to our data directory
            sampled_df.to_csv(target_file, index=False)
            print(f"Successfully imported {sample_size} real job descriptions from the provided dataset!")
        else:
            print("Could not find 'Job Title' and 'Job Description' columns.")
            print(f"Columns found: {df.columns}")
            
    except Exception as e:
        print(f"Error reading dataset: {e}")

if __name__ == "__main__":
    import_real_jds()
