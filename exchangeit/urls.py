from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

from accounts.views import home_redirect


urlpatterns = [
    path("", home_redirect, name="home"),
    path("admin/", admin.site.urls),
    path("converter/", include("converter.urls")),
    path("", include("accounts.urls")),
]

# shortcut: Django serves uploads in production too. Render's disk is ephemeral, so
# photos still disappear on redeploy; move to S3/Supabase Storage before real traffic.
urlpatterns += [
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]

handler404 = "django.views.defaults.page_not_found"
handler500 = 'django.views.defaults.server_error'

