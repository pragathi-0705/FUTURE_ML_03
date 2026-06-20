import nbformat as nbf

nb = nbf.v4.new_notebook()

text_intro = """# AI Resume Screening & Ranking Walkthrough
This notebook explains the core concepts behind the Resume Screening system."""

code_imports = """import pandas as pd
from nlp_utils import clean_text, extract_skills
from matcher import rank_candidates
import warnings
warnings.filterwarnings('ignore')"""

text_data = """## 1. Load Data
Let's load our synthetic resumes and job descriptions."""

code_data = """resumes_df = pd.read_csv('data/resumes.csv')
jds_df = pd.read_csv('data/job_descriptions.csv')
print("Resumes loaded:", len(resumes_df))
display(resumes_df.head(2))"""

text_nlp = """## 2. Text Preprocessing & Skill Extraction
We clean the text by removing stopwords and special characters. We also extract skills using `spaCy`."""

code_nlp = """sample_text = resumes_df.iloc[0]['text']
print("Original Text:")
print(sample_text)

print("\\nCleaned Text:")
print(clean_text(sample_text))

print("\\nExtracted Skills:")
print(extract_skills(sample_text))"""

text_match = """## 3. Scoring and Ranking
We use TF-IDF and Cosine Similarity to score how well the resumes match the Job Description."""

code_match = """test_jd = jds_df.iloc[0]['description']
print("Testing against JD:", jds_df.iloc[0]['job_title'])

results = rank_candidates(test_jd, resumes_df)
display(results)"""

nb['cells'] = [
    nbf.v4.new_markdown_cell(text_intro),
    nbf.v4.new_code_cell(code_imports),
    nbf.v4.new_markdown_cell(text_data),
    nbf.v4.new_code_cell(code_data),
    nbf.v4.new_markdown_cell(text_nlp),
    nbf.v4.new_code_cell(code_nlp),
    nbf.v4.new_markdown_cell(text_match),
    nbf.v4.new_code_cell(code_match)
]

with open('resume_screening_walkthrough.ipynb', 'w') as f:
    nbf.write(nb, f)
    
print("Notebook generated.")
