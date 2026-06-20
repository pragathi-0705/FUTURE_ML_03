import re
import spacy
from nltk.corpus import stopwords
import nltk

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    # Fallback if model not loaded, though we'll ensure it is downloaded in setup
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

stop_words = set(stopwords.words('english'))

# A predefined list of common technical and soft skills for accurate extraction
# In a real system, this would be a much larger database or taxonomy.
SKILLS_DB = [
    "python", "java", "c++", "c", "c#", "go", "ruby", "javascript", "typescript", "html", "css", "html5", "css3",
    "react", "vue.js", "angular", "django", "flask", "fastapi", "spring boot", "node.js",
    "sql", "postgresql", "mysql", "mongodb", "nosql", "redis", "elasticsearch",
    "aws", "gcp", "azure", "docker", "kubernetes", "ci/cd", "git", "jenkins", "terraform",
    "machine learning", "deep learning", "natural language processing", "nlp", "computer vision", 
    "scikit-learn", "tensorflow", "pytorch", "pandas", "numpy", "matplotlib", "tableau",
    "agile", "scrum", "communication", "leadership", "problem solving", "teamwork", "rest apis",
    "microservices", "predictive modeling", "text classification"
]

def clean_text(text):
    """
    Cleans raw text by removing non-alphanumeric characters, lowercasing,
    and removing standard English stopwords.
    """
    if not isinstance(text, str):
        return ""
    
    # Lowercase
    text = text.lower()
    
    # Remove URLs, emails, special characters (keep alphabets and spaces)
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-z\s]', ' ', text)
    
    # Tokenize and remove stopwords
    tokens = text.split()
    cleaned_tokens = [word for word in tokens if word not in stop_words]
    
    return ' '.join(cleaned_tokens)

def extract_skills(text):
    """
    Extracts skills from text using phrase matching against our SKILLS_DB.
    """
    text_lower = text.lower()
    extracted = set()
    
    for skill in SKILLS_DB:
        # Use regex to find whole words only, so 'c' doesn't match inside 'react'
        # re.escape handles skills like c++ or vue.js
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            extracted.add(skill)
            
    return list(extracted)
