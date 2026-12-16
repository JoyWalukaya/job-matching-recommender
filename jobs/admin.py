from django.contrib import admin
from .models import Listing

#customizing how listings look in the admin list
class ListingAdmin(admin.ModelAdmin):
    #choosing which columns to show in the list view
    list_display = ("title", "organization", "listing_type", "location", "verified","deadline")
    #adding filter buttons on the right
    list_filter = ("listing_type", "verified")
    #adding a search box across these fields
    search_fields = ("title","organization","description")

#registering the model so it appears in the admin with the settings above
admin.site.register(Listing, ListingAdmin)