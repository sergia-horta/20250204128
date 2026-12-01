from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Portofóliu · Administrasaun"
admin.site.site_title = "Portofóliu Admin"
admin.site.index_title = "Jere kontéudu website"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("portfolio.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
