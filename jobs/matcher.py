from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#ranking listings against a student's profile text using keyword overlap
def rank_listings(profile_text, listings):
    #returning nothing when there is no profile text or no listings
    if not profile_text.strip() or not listings:
        return[]

    #building the text the matcher reads for each listing, title plus description
    job_texts=[f"{job.title}. {job.description}" for job in listings]
    #turning the jobs and the profile into TF-IDF vectors, the profile placed last
    tfidf=TfidfVectorizer(stop_words="english").fit_transform(job_texts + [profile_text])

    #comparing the profile (the last row) against every job
    sims=cosine_similarity(tfidf[-1], tfidf[:-1])[0]

    #turning each score into a 0 to 100 percentage and pairing it with its listing
    results=[(round(float(score)*100),listing)for score, listing in zip(sims,listings)]

    #sorting from best match to worst
    results.sort(key=lambda pair:pair[0], reverse=True)
    return results
