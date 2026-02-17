from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Responsable(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    description = models.TextField()
    departamento = models.CharField(max_length=100)
    provincia = models.CharField(max_length=100)
    distrito = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username


class Objetivo(models.Model):
    codigo = models.CharField(max_length=200)
    descripcion = models.CharField(max_length=500)
    
    def __str__(self):
        return self.descripcion

class Servicio(models.Model):
    Objetivo = models.ForeignKey(Objetivo, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=250)
    descripcion = models.CharField(max_length=250, null=True, blank=True)
  
    def __str__(self):
        return self.descripcion

class Problema(models.Model):
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
    descripcionp = models.CharField(max_length=200)
    responsable = models.ForeignKey(Responsable, on_delete=models.CASCADE)

    def __str__(self):
        return self.descripcionp
    


class Alternativa(models.Model):
    problema = models.ForeignKey(Problema, on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=200)

    def __str__(self):
        return self.descripcion


class Accion(models.Model):
    alternativa = models.ForeignKey(Alternativa, on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=200)
    unidad_medida = models.CharField(max_length=100)
    meta=models.IntegerField()
    ptto=models.FloatField()
    encargado=models.CharField(max_length=150, null=True, blank=True)
    programacion=models.CharField(max_length=100, null=True, blank=True)
    m01=models.FloatField(default=0)
    m02=models.FloatField(default=0)
    m03=models.FloatField(default=0)
    m04=models.FloatField(default=0)
    m05=models.FloatField(default=0)
    m06=models.FloatField(default=0)
    m07=models.FloatField(default=0)
    m08=models.FloatField(default=0)
    m09=models.FloatField(default=0)
    m10=models.FloatField(default=0)
    m11=models.FloatField(default=0)
    m12=models.FloatField(default=0)

    def __str__(self):
        return self.descripcion

class Actor(models.Model):
    accion = models.ForeignKey(Accion, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.nombre