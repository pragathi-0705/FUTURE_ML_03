import streamlit as st
import pandas as pd
from matcher import rank_candidates
import os
import PyPDF2

st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

st.title("📄 AI Resume Screener & Ranker")
st.markdown("Automate your screening process by matching resumes against job descriptions using NLP.")

# Initialize session state for data
if 'resumes_df' not in st.session_state:
    if os.path.exists("data/resumes.csv"):
        st.session_state.resumes_df = pd.read_csv("data/resumes.csv")
    else:
        st.session_state.resumes_df = pd.DataFrame(columns=["candidate_name", "text"])

# Cache the data loading to prevent the app from slowing down on the massive 1.7GB dataset
@st.cache_data
def load_user_jds():
    # DIRECTLY point to the user's provided dataset
    dataset_path = "C:\\Users\\praga\\.gemini\\antigravity\\scratch\\resume-screening-system\\job_descriptions.csv"
    if os.path.exists(dataset_path):
        # We read a large sample (5000 rows) and sample 50 from them, since 1.6M rows would crash the browser UI
        df = pd.read_csv(dataset_path, nrows=5000)
        df = df.rename(columns={'Job Title': 'job_title', 'Job Description': 'description'})
        df = df[['job_title', 'description']].drop_duplicates(subset=['job_title'])
        return df.sample(n=min(50, len(df)), random_state=42)
    return pd.DataFrame(columns=["job_title", "description"])

if 'jds_df' not in st.session_state:
    st.session_state.jds_df = load_user_jds()

# Sidebar for controls
st.sidebar.header("Configuration")
mode = st.sidebar.radio("Select Mode", ["Rank Candidates", "View Resumes", "Submit Application", "How it Works"])

if mode == "Rank Candidates":
    st.header("Job Role Setup")
    
    # Let user pick an existing JD or enter a new one
    jd_options = ["Enter Custom JD..."] + st.session_state.jds_df['job_title'].tolist()
    selected_jd_title = st.selectbox("Select a Job Description", jd_options)
    
    if selected_jd_title == "Enter Custom JD...":
        jd_text = st.text_area("Paste Job Description Here", height=200)
    else:
        jd_text = st.session_state.jds_df[st.session_state.jds_df['job_title'] == selected_jd_title].iloc[0]['description']
        st.text_area("Job Description Preview", value=jd_text, height=200, disabled=True)
        
    st.markdown("---")
    
    if st.button("Screen and Rank Candidates 🚀"):
        if not jd_text.strip():
            st.warning("Please provide a job description.")
        elif st.session_state.resumes_df.empty:
            st.warning("No resumes found in the database. Please generate synthetic data.")
        else:
            with st.spinner("Analyzing resumes using NLP..."):
                results = rank_candidates(jd_text, st.session_state.resumes_df.copy())
                
                st.success("Analysis Complete!")
                st.subheader("Candidate Rankings")
                
                # Format dataframe for display
                display_df = results.copy()
                display_df['similarity_score'] = (display_df['similarity_score'] * 100).round(2).astype(str) + '%'
                display_df['extracted_skills'] = display_df['extracted_skills'].apply(lambda x: ", ".join(x))
                display_df['missing_skills'] = display_df['missing_skills'].apply(lambda x: ", ".join(x) if x else "None")
                display_df['jd_skills_required'] = display_df['jd_skills_required'].apply(lambda x: ", ".join(x))
                
                # Show required skills at the top
                st.info(f"**Skills found in Job Description:** {display_df['jd_skills_required'].iloc[0]}")
                
                # Hide jd_skills_required from the main table for cleaner view
                display_df = display_df.drop(columns=['jd_skills_required'])
                
                # Rename columns for presentation
                display_df.columns = ["Rank", "Candidate Name", "Match Score", "Candidate Skills", "Missing Skills"]
                
                st.dataframe(
                    display_df,
                    column_config={
                        "Match Score": st.column_config.ProgressColumn(
                            "Match Score",
                            help="Cosine similarity score between resume and JD",
                            format="%f",
                            min_value=0,
                            max_value=100,
                        ),
                    },
                    hide_index=True,
                    use_container_width=True
                )
                
                st.markdown("### 🔍 Detailed Analysis")
                for index, row in results.iterrows():
                    with st.expander(f"#{row['rank']} - {row['candidate_name']} ({row['similarity_score']*100:.1f}% Match)"):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("**Skills Found:**")
                            for skill in row['extracted_skills']:
                                st.markdown(f"- ✅ {skill.title()}")
                        with col2:
                            st.markdown("**Skills Missing (Gap):**")
                            if row['missing_skills']:
                                for skill in row['missing_skills']:
                                    st.markdown(f"- ❌ {skill.title()}")
                            else:
                                st.success("No missing skills identified based on JD!")

elif mode == "View Resumes":
    st.header("Resume Database")
    st.dataframe(st.session_state.resumes_df, use_container_width=True)

elif mode == "Submit Application":
    st.header("Upload Your Resume")
    st.markdown("Candidates can submit their resumes here in **PDF format**. The text will be extracted and added to the database instantly.")
    
    with st.form("application_form"):
        candidate_name = st.text_input("Candidate Name", placeholder="John Doe")
        uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
        submitted = st.form_submit_button("Submit Application 📤")
        
        if submitted:
            if not candidate_name.strip() or uploaded_file is None:
                st.error("Please provide both your name and upload a PDF resume.")
            else:
                try:
                    # Extract text from the PDF
                    pdf_reader = PyPDF2.PdfReader(uploaded_file)
                    resume_text = ""
                    for page in pdf_reader.pages:
                        extracted = page.extract_text()
                        if extracted:
                            resume_text += extracted + " "
                            
                    if not resume_text.strip():
                        st.error("Could not extract any text from the uploaded PDF. Make sure it is not just scanned images.")
                    else:
                        new_resume = pd.DataFrame([{"candidate_name": candidate_name, "text": resume_text.strip()}])
                        st.session_state.resumes_df = pd.concat([st.session_state.resumes_df, new_resume], ignore_index=True)
                        
                        # Save to CSV
                        os.makedirs("data", exist_ok=True)
                        st.session_state.resumes_df.to_csv("data/resumes.csv", index=False)
                        
                        st.success(f"Application submitted successfully for {candidate_name}!")
                        st.balloons()
                except Exception as e:
                    st.error(f"Failed to process PDF: {str(e)}")

elif mode == "How it Works":
    st.header("🧠 Under the Hood")
    st.markdown("""
    This system mimics enterprise resume screening tools using Natural Language Processing (NLP).
    
    ### Pipeline:
    1. **Text Preprocessing**: Both the Job Description (JD) and resumes are cleaned. Stopwords (like 'and', 'the'), URLs, and special characters are removed using NLTK to focus on meaningful words.
    2. **Skill Extraction**: We use `spaCy` and phrase matching against a predefined tech/soft skill database to extract actual skills from the text.
    3. **Vectorization**: The cleaned texts are converted into numerical vectors using **TF-IDF (Term Frequency-Inverse Document Frequency)**. This gives higher weight to rare, important keywords (like 'PyTorch') and lower weight to common words.
    4. **Similarity Scoring**: We calculate the **Cosine Similarity** between the JD vector and each resume vector. This generates a score from 0 to 1 (or 0% to 100%), representing how closely the resume aligns with the JD.
    5. **Skill Gap Analysis**: The extracted skills from the JD are compared against the extracted skills from the candidate to identify missing requirements.
    
    *Built with Python, Streamlit, Scikit-learn, spaCy, and NLTK.*
    """)
