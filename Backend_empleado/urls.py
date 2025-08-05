# Backend_empleado/urls.py
from django.contrib import admin
from django.urls import path, include  # <-- Importar 'include'

# Para servir archivos de medios en desarrollo
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Cuando alguien visite la URL raíz, Django buscará en app_empleado/urls.py
    path('', include('app_empleado.urls')),
]

# Esto es solo para el entorno de desarrollo (DEBUG=True)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)