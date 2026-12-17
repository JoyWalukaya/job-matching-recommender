from django.contrib import admin
from django.urls import path, include

urlpatterns=[
    path("admin/", admin.site.urls),
    #signup page
    path("accounts/", include("accounts.urls")),
    #djangos ready made login and logout
    path("accounts/", include("django.contrib.auth.urls")),
    #sending the homepage to the jobs app
    path("", include("jobs.urls")),
]