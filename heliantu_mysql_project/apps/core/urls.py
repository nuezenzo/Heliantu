from django.urls import path
from . import views  
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
   
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),
    path('', views.home, name='home'),
    path('especies/', views.especies_view, name='especies'),
    path('ecosistemas/', views.ecosistemas_view, name='ecosistemas'),
    path('observaciones/', views.observaciones, name='observaciones'),
    path('acerca/', views.acerca, name='acerca'),
    path('contacto/', views.contacto, name='contacto'),

    # Login, registro, logout
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # API iNaturalist
    path('taxa/', views.InaturalistTaxaView.as_view(), name='taxa'),
    path('sync/', views.InaturalistSyncView.as_view(), name='sync'),
    path('add_especie/', views.AddEspecieView.as_view(), name='add_especie'),
]
from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:
     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)