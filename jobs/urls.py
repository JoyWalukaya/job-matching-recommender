from django.urls import path
from . import views

#mapping the page address to the view that builds it
urlpatterns = [
    path("", views.listing_list, name="listing_list"),
 ]