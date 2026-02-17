from django.contrib import admin
from .models import Responsable, Objetivo, Servicio, Problema, Actor, Alternativa, Accion
# Register your models here.

admin.site.register(Responsable)
admin.site.register(Objetivo)
admin.site.register(Servicio)
admin.site.register(Problema)   
admin.site.register(Actor)
admin.site.register(Alternativa)
admin.site.register(Accion)