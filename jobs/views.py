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