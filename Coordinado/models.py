from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Departamento(models.Model):
    desc = models.CharField(max_length=100)
    Ubigo = models.CharField(max_length=2)
    
    def __str__(self):
        return self.desc

class Coordinador(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nombresApellidos = models.CharField(max_length=200)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username


class Instancia(models.Model):
    coordinador = models.ForeignKey(Coordinador, on_delete=models.CASCADE, null=True, blank=True, default=1)
    nombre = models.CharField(max_length=200)
    Norma = models.CharField(max_length=200)
    temporal = models.BooleanField(default=False)
    entidad = models.CharField(max_length=200)
    acreditacion = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

class reunion(models.Model):

    opciones_estado = [
        ('Oficio', 'Oficio'),
        ('Correo', 'Correo'),
        ('Whatsapp', 'Whatsapp'),
        ('Telefono', 'Telefono'),
    ]

    opciones_estado2 = [
        ('Correo', 'Correo'),
        ('Whatsapp', 'Whatsapp'),
        ('Telefono', 'Telefono'),
    ]

 

    coordinador = models.ForeignKey(Coordinador, on_delete=models.CASCADE)
    instancia = models.ForeignKey(Instancia, on_delete=models.CASCADE)
    fecha = models.DateField()
    horainicio = models.TimeField()
    horafin = models.TimeField()
    modConvocatoria = models.CharField(max_length=200, choices=opciones_estado)
    modConfirmacion = models.CharField(max_length=200, choices=opciones_estado2)
    linkReunion = models.URLField(blank=True, null=True)

    
    def __str__(self):
        return f"Reunión de {self.coordinador.nombresApellidos} el {self.fecha}"

class Acuerdo(models.Model):

    opciones_estado = [
        ('Pendiente', 'Pendiente'),
        ('En proceso', 'En proceso'),
        ('Cumplido', 'Cumplido'),
        ('No aplica','No aplica'),
    ]


    reunion = models.ForeignKey(reunion, on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=300)
    estado = models.CharField(max_length=100, choices=opciones_estado, default='Pendiente')

    def __str__(self):
        return self.descripcion
    

class Objetivo(models.Model):
    descripcion = models.CharField(max_length=200)
    codigo = models.CharField(max_length=10)
    def __str__(self):
        return self.descripcion 
        

class RelacionAO(models.Model):
    acuerdo = models.ForeignKey(Acuerdo, on_delete=models.CASCADE)
    objetivo = models.ForeignKey(Objetivo, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.acuerdo.descripcion} - {self.objetivo.descripcion}"

class RegistroAvance(models.Model):
    
    opciones_estado = [
        ('Pendiente', 'Pendiente'),
        ('En proceso', 'En proceso'),
        ('Cumplido', 'Cumplido'),
        ('No aplica','No aplica'),
    ]
    
    acuerdo = models.ForeignKey(Acuerdo, on_delete=models.CASCADE)
    fecha = models.DateField()
    descripcion = models.CharField(max_length=100, choices=opciones_estado)

    def __str__(self):
        return f"Avance del {self.fecha} - {self.acuerdo.descripcion}"