from django.contrib import admin
from django.conf import settings
from django.urls import path, include
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
                  path('admin/', admin.site.urls),
                  path('', include('user.urls')),
                  path(
                      "robots.txt",
                      TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
                  ),
                  path('administration/', include('administration.urls')),
              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL,
                                                                                         document_root=settings.STATIC_ROOT)
if settings.DEBUG:
    urlpatterns += path("__reload__/", include("django_browser_reload.urls")),
