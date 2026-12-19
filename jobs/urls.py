from django.urls import path
from . import views

#mapping the page address to the view that builds it
urlpatterns = [
    path("", views.listing_list, name="listing_list"),
    path("find-your-fit/", views.find_your_fit, name="find_your_fit"),
 ]