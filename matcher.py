import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nlp_utils import clean_text, extract_skills

def rank_candidates(jd_text, resumes_df):
    """
    Ranks candidates in the resumes_df based on similarity to jd_text.
    Returns a DataFrame with ranking, score, and skill gaps.
    """
    # 1. Clean the JD text
    cleaned_jd = clean_text(jd_text)
    jd_skills = extract_skills(jd_text)
    
    # 2. Clean the resumes
    resumes_df['cleaned_text'] = resumes_df['text'].apply(clean_text)
    
    # 3. Vectorization
    # We combine JD and resumes into one list for consistent vectorization
    corpus = [cleaned_jd] + resumes_df['cleaned_text'].tolist()
    
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # 4. Calculate Cosine Similarity
    # jd vector is the 0th index, resumes start from index 1
    jd_vector = tfidf_matrix[0]
    resume_vectors = tfidf_matrix[1:]
    
    similarities = cosine_similarity(jd_vector, resume_vectors).flatten()
    
    # 5. Extract skills from resumes and calculate gaps
    resumes_df['extracted_skills'] = resumes_df['text'].apply(extract_skills)
    
    def find_missing_skills(candidate_skills):
        return list(set(jd_skills) - set(candidate_skills))
        
    resumes_df['missing_skills'] = resumes_df['extracted_skills'].apply(find_missing_skills)
    resumes_df['similarity_score'] = similarities
    resumes_df['jd_skills_required'] = [jd_skills] * len(resumes_df)
    
    # 6. Rank candidates
    ranked_df = resumes_df.sort_values(by='similarity_score', ascending=False).reset_index(drop=True)
    ranked_df['rank'] = ranked_df.index + 1
    
    return ranked_df[['rank', 'candidate_name', 'similarity_score', 'extracted_skills', 'missing_skills', 'jd_skills_required']]

if __name__ == "__main__":
    # Quick test
    jds_df = pd.read_csv("data/job_descriptions.csv")
    resumes_df = pd.read_csv("data/resumes.csv")
    
    test_jd = jds_df.iloc[1]['description'] # Data Scientist JD
    print(f"Testing against JD: {jds_df.iloc[1]['job_title']}")
    
    results = rank_candidates(test_jd, resumes_df)
    print(results)
