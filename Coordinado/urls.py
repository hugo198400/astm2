from django.urls import path
from .views import crear_reunion, MatrizAcuerdos,registrar_avance,datos_instancia, crear_instancia,datos_matriz, editar_reunion
from . import views


urlpatterns = [
    path('crear_reunion/', crear_reunion, name='crear_reunion'),
    path('matriz_acuerdos/', MatrizAcuerdos, name='matriz_acuerdos'),
    path('acuerdo/avance/', registrar_avance, name='registrar_avance'),
    path('ajax/datos-instancia/', datos_instancia, name='get_instancia_details'),
    path('ajax/guardar-instancia/', crear_instancia, name='crear_instancia'),
    path('matriz_dato_acuerdos/', datos_matriz, name='matriz_datos_acuerdos'),
    path('reunion/editar/<int:reunion_id>/',editar_reunion, name='editar_reunion'),


    #path('crear_acuerdo/<int:reunion_id>/', crear_acuerdo, name='crear_acuerdo'),
]