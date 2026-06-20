import pandas as pd
import urllib.request
import os

def download_and_format_data(data_dir="data"):
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    print("Downloading real resume dataset...")
    # Using a known raw github URL for the Kaggle-style Resume dataset
    url = "https://raw.githubusercontent.com/a-m-s-u-l/Resume-Screening-App/main/UpdatedResumeDataSet.csv"
    
    try:
        df = pd.read_csv(url)
        # The dataset typically has 'Category' and 'Resume' columns.
        if 'Resume' in df.columns and 'Category' in df.columns:
            # Format to match our app's expected structure
            df = df.rename(columns={'Resume': 'text'})
            
            # Create a mock candidate name with their category
            df['candidate_name'] = [f"Candidate {i} ({cat})" for i, cat in enumerate(df['Category'], 1)]
            
            # Save a subset to avoid overwhelming the Streamlit UI with 1000+ resumes initially
            # Let's take a sample of 50 varied resumes
            sampled_df = df.sample(n=50, random_state=42)[['candidate_name', 'text']]
            
            sampled_df.to_csv(os.path.join(data_dir, "resumes.csv"), index=False)
            print(f"Successfully saved {len(sampled_df)} real resumes to {data_dir}/resumes.csv.")
            
        else:
            print("Dataset format unexpected. Columns found:", df.columns)
            
    except Exception as e:
        print(f"Failed to download or parse data: {e}")

    # Generate Synthetic JDs for testing
    print("Generating Job Descriptions...")
    jds = [
        {
            "job_title": "Data Scientist",
            "description": "Seeking a Data Scientist with strong machine learning and Python skills. Must have experience with scikit-learn, NLP, pandas, and data visualization. Background in statistics and deep learning is a huge plus."
        },
        {
            "job_title": "Java Developer",
            "description": "Looking for an experienced Java Developer. Must be proficient in Spring Boot, REST APIs, Hibernate, and SQL. Experience with microservices architecture and AWS is highly desired."
        },
        {
            "job_title": "HR Manager",
            "description": "We need an HR Manager to handle recruitment, onboarding, and employee relations. Strong communication skills, conflict resolution, and understanding of labor laws are required. Experience in tech recruiting is a plus."
        }
    ]
    pd.DataFrame(jds).to_csv(os.path.join(data_dir, "job_descriptions.csv"), index=False)
    print("Job descriptions generated successfully.")

if __name__ == "__main__":
    download_and_format_data()
