from django.contrib import admin
from django.urls import path
from apps.noticias.views import plantilla_base  
from apps.noticias.views import *
from blogNoticias.view import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('prueba-base/', plantilla_base, name='plantilla_base'), 
    path('test/', test_view, name='test_view'),
    path('', Home, name='PathHome'),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)