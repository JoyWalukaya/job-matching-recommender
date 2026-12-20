import math
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer, CrossEncoder

#keeping the two models in memory so they load once, not on every request
_embedder = None
_reranker = None

#loading the models the first time they are needed
def get_models():
    global _embedder, _reranker
    if _embedder is None:
        _embedder = SentenceTransformer("all-MiniLM-L6-v2")
    if _reranker is None:
        _reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
    return _embedder, _reranker

#scaling a list of scores to a 0-1 range
def normalize(values):
    low = min(values)
    high = max(values)

    #guarding against every score being equal, which would divide by 0
    if high - low< 1e-9:
        return[0.0 for _ in values]
    return[(v-low)/(high-low) for v in values]

#ranking listings against a student's profile text using keyword overlap
def rank_listings(profile_text, listings):
    #returning nothing when there is no profile text or no listings
    if not profile_text.strip() or not listings:
        return[]
    embedder,reranker = get_models()

    #building the text the matcher reads for each listing, title plus description
    job_texts=[f"{job.title}. {job.description}" for job in listings]

    #stage 1a:TFIDF keyword overlapbetween the profile and each job
    tfidf=TfidfVectorizer(stop_words="english").fit_transform(job_texts + [profile_text])
    tfidf_sims = cosine_similarity(tfidf[-1], tfidf[:-1])[0]
    #stage 1b: embeddings, comparing meanings instead of the exact words
    job_embeddings = embedder.encode(job_texts)
    profile_embedding = embedder.encode([profile_text])
    emb_sims = cosine_similarity(profile_embedding, job_embeddings)[0]

    #blending the two halves after scaling each to 0 to 1 so they are comparable
    tfidf_norm = normalize(list(tfidf_sims))
    emb_norm = normalize(list(emb_sims))
    hybrid = [0.8*e + 0.2 * t for e, t in zip(emb_norm, tfidf_norm )]
    #ordering by the hybrid score to form the shortlist the reranker will re-score
    shortlist =[job for score, job in sorted(zip(hybrid, listings), key=lambda pair: pair[0], reverse=True)]
    #stage 2: the cross-encoder reads the profile and each job together and scores the fit
    pairs = [(profile_text, f"{job.title}. {job.description}") for job in shortlist]
    rerank_scores = reranker.predict(pairs)

    #turning each raw score into a 0 to 100 percentage with a sigmoid
    results =[(round(1/(1 + math.exp(-score))*100),job) for score, job in zip(rerank_scores, shortlist)]

    #sorting by that perscentage, best first
    results.sort(key=lambda pair:pair[0], reverse=True)
    return results

