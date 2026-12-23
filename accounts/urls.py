from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.signup, name= "signup"),
    path("profile/", views.profile, name= "profile"),
    path("profile-panel/", views.profile_panel, name="profile_panel"),
]