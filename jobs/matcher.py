from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

#keeping the model in memory so it loads once not on every request
_embedder = None

def get_embedder():
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformer("all-MiniLM-L6-v2")
    return _embedder
#ranking listings against the profile by meaning, returning a 0 to 100 match for each
def rank_listings(profile_text, listings):
    #returning nothing when theres no profile text or no listings
    if not profile_text.strip() or not listings:
        return[]
    
    embedder = get_embedder()
    #building the text the matcher reads for each listing
    job_texts = [f"{job.title}. {job.description}" for job in listings]
    #turning the jobs and the profile into meaning vectors
    job_embeddings = embedder.encode(job_texts)  
    profile_embedding = embedder.encode([profile_text])
    #measuring how close the profile is to each job, 0 to 1
    sims = cosine_similarity( profile_embedding, job_embeddings)[0]  
    #turning each into a percentage and pairing it with its listing
    results= [(round(float(s) * 100), job) for s, job in zip(sims, listings)]
    #ordering best first
    results.sort(key=lambda pair: pair[0], reverse=True)
    #handing the ranked list back to the view
    return results