from django.shortcuts import render
from .models import Listing

#building the view that shows all listings on a page
def listing_list(request):
    #getting every listing, newest first
    listings= Listing.objects.all().order_by("-created_at")
    #handing them to the template to display
    return render(request, "jobs/listing_list.html",{"listings": listings})