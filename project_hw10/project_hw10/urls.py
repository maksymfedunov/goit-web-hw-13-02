from django.contrib import admin
from django.urls import include, path

app_name = "project_hw10"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("quotes.urls")),
    path("users/", include("users.urls",namespace="users")),
]
