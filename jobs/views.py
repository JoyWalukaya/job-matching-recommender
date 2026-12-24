from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .matcher import rank_listings
from django.shortcuts import render
from django.db.models import Q
from .models import Listing



#building the view that shows listings, optionally filtered by type
def listing_list(request):
    selected_type = request.GET.get("type", "all")
    # reading the search text from the address, blank if none
    query = request.GET.get("q", "").strip()

    listings = Listing.objects.all().order_by("-created_at")

    # narrowing by type when one is chosen
    if selected_type != "all":
        listings = listings.filter(listing_type=selected_type)

    # narrowing by the search text across title, organisation and description
    if query:
        listings = listings.filter(
            Q(title__icontains=query)
            | Q(organization__icontains=query)
            | Q(description__icontains=query)
        )

    context = {
        "listings": listings,
        "selected_type": selected_type,
        "query": query,
    }
    return render(request, "jobs/listing_list.html", context)   

#ranking all listings for the logged in student
@login_required
def find_your_fit(request):
    #getting this student's profile
    profile, created =Profile.objects.get_or_create(user=request.user)
    #joining the headline and the skills into one text to match on
    profile_text = f"{profile.headline} {profile.skills} {profile.cv_text}"    #pulling every listing
    listings = list(Listing.objects.all())
    ranked = rank_listings(profile_text, listings)

    #keeping only the listings above the relevance bar, then the top 3
    THRESHOLD=25
    matches=[(pct, listing) for pct, listing in ranked if pct>=THRESHOLD][:3]

    return render(request, "jobs/find_your_fit.html", {"matches": matches, "profile":profile})
