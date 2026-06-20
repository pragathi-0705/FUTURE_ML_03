# AI Resume Screening & Ranking System

This project is a Machine Learning-based resume screening system designed to automate the initial hiring process. It reads unstructured resume text, extracts relevant skills, compares candidates against a given Job Description (JD), and ranks them based on role fit. It also identifies skill gaps for each candidate.

## 🎯 Features

- **Text Preprocessing:** Cleans and normalizes unstructured text from resumes and job descriptions using NLTK (removing stopwords, special characters).
- **Skill Extraction:** Utilizes `spaCy` and phrase matching to identify technical and soft skills from a predefined database.
- **Similarity Scoring:** Implements TF-IDF vectorization and Cosine Similarity (via `scikit-learn`) to calculate a percentage match score between a candidate and the JD.
- **Candidate Ranking:** Ranks all candidates based on their similarity score to highlight top applicants.
- **Skill Gap Analysis:** Compares extracted skills from the JD to the candidate's skills to show what the candidate is missing.
- **Interactive UI:** A Streamlit web dashboard for HR managers to easily screen candidates.

## 🛠️ Technology Stack

- **Python:** Core language
- **spaCy & NLTK:** Natural Language Processing (cleaning, tokenization, skill extraction)
- **Scikit-learn:** TF-IDF, Cosine Similarity scoring
- **Pandas:** Data handling and manipulation
- **Streamlit:** Web Interface

## 🚀 How to Run

1. **Clone the repository** (or download the files).
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install spacy nltk scikit-learn pandas streamlit jupyter
   python -m spacy download en_core_web_sm
   ```
4. **Generate Synthetic Data:**
   Run the data generator to create sample resumes and job descriptions.
   ```bash
   python data_generator.py
   ```
5. **Run the Streamlit App:**
   ```bash
   streamlit run app.py
   ```

## 🧠 How the Scoring Works

1. **Vectorization:** Both the JD and the candidate resumes are converted into vectors using TF-IDF. This ensures that rare, important keywords carry more weight than common words.
2. **Cosine Similarity:** We measure the cosine of the angle between the JD vector and the resume vector. A higher similarity (closer to 1.0 or 100%) means the candidate's text closely matches the job requirements.
3. **Skill Gaps:** We extract specific skills (like 'Python', 'AWS', 'Agile') from both texts. Any skill present in the JD but missing from the resume is flagged as a gap.

## 📁 Project Structure

- `app.py`: Streamlit dashboard implementation.
- `matcher.py`: Core logic for TF-IDF vectorization, scoring, and ranking.
- `nlp_utils.py`: Helper functions for text cleaning and skill extraction using spaCy/NLTK.
- `data_generator.py`: Script to generate synthetic sample data.
- `data/`: Folder containing the CSV files for resumes and JDs.
- `resume_screening_walkthrough.ipynb`: Jupyter notebook providing a step-by-step technical explanation.
