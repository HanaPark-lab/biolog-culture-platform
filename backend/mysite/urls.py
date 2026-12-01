from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    path("experiments/", include("apps.experiments.urls")),
    path("cultures/", include("apps.cultures.urls")),
    path("culture-logs/", include("apps.culture_logs.urls")),
    path("api/users/", include("apps.accounts.urls")),
]