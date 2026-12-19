from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .matcher import rank_listings
from django.shortcuts import render
from .models import Listing



#building the view that shows listings, optionally filtered by type
def listing_list(request):
    #reading the chosen type from the web address eg ?type=job
    selected_type = request.GET.get("type", "all")

    #starting with every listing newest first
    listings = Listing.objects.all().order_by("-created_at")

    #narrowing to one type only when a real type was chosen
    if selected_type != "all":
        listings = listings.filter(listing_type = selected_type)

    #passing the listings and the active type to the template
    context= {
        "listings":listings,
        "selected_type":selected_type, 
     }
    return render(request, "jobs/listing_list.html", context)    

#ranking all listings for the logged in student
@login_required
def find_your_fit(request):
    #getting this student's profile
    profile, created =Profile.objects.get_or_create(user=request.user)
    #joining the headline and skills into one text to match on
    profile_text =f"{profile.headline} {profile .skills}"
    #pulling every listing
    listings = list(Listing.objects.all())
    #ranking them against the profile
    results = rank_listings(profile_text, listings)
    return render (request, "jobs/find_your_fit.html", {"results":results, "profile":profile})