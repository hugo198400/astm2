from django.urls import path
from .views import CustomLoginView, cargar_servicios, crear_problema,inicio
from . import views

urlpatterns = [
    # temporalmente vacío
    path('', inicio, name='login'),
    path('log', CustomLoginView.as_view(), name='login'),
    path('crear-problema/', crear_problema, name='crear_problema'),
    path('ajax/servicios/', cargar_servicios, name='cargar_servicios'),
    path('index/', views.index, name='Index'),
    path('matriz/', views.matriz, name='matriz'),
    path('logout/', views.logout_view, name='logout'),
]
