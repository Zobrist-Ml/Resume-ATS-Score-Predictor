from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

# Classical ML
tfidf = TfidfVectorizer(stop_words="english")

# Semantic ML
semantic_model = SentenceTransformer("all-MiniLM-L6-v2")

def tfidf_score(resume_text, job_desc):
    vectors = tfidf.fit_transform([resume_text, job_desc])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(score * 100, 2)

def semantic_score(resume_text, job_desc):
    emb = semantic_model.encode([resume_text, job_desc])
    score = cosine_similarity([emb[0]], [emb[1]])[0][0]
    return round(score * 100, 2)

def skill_score(skills):
    return min(len(skills) * 12, 100)

def hybrid_ml_score(resume_text, job_desc, skills):
    tfidf_s = tfidf_score(resume_text, job_desc)
    semantic_s = semantic_score(resume_text, job_desc)
    skill_s = skill_score(skills)

    final = round(
        0.45 * tfidf_s +
        0.40 * semantic_s +
        0.15 * skill_s, 2
    )

    return {
        "tfidf": tfidf_s,
        "semantic": semantic_s,
        "skill": skill_s,
        "final": final
    }
