from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from shows import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/TvShow", views.tvshow_list),
    path("api/TvShow/", views.tvshow_list),
    path("api/TvShow/<int:pk>", views.tvshow_detail),
    path("api/TvShow/<int:pk>/", views.tvshow_detail),
]

if settings.DEBUG:
    urlpatterns += static("/images/", document_root=settings.BASE_DIR / "images")