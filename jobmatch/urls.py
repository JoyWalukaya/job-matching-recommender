from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path("admin/", admin.site.urls),
    #signup page
    path("accounts/", include("accounts.urls")),
    #djangos ready made login and logout
    path("accounts/", include("django.contrib.auth.urls")),
    #sending the homepage to the jobs app
    path("", include("jobs.urls")),
]
#serving uploaded files during development only
urlpatterns += static(settings.MEDIA_URL, document_root =settings.MEDIA_ROOT)