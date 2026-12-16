from django.contrib import admin
from django.urls import path, include

urlpatterns=[
    path("admin/", admin.site.urls),
    #sending the homepage to the jobs app
    path("", include("jobs.urls")),
]