from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Problema, Objetivo, Servicio

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Usuario'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Contraseña'})
    )




class ProblemaForm(forms.ModelForm):
    objetivo = forms.ModelChoiceField(
        queryset=Objetivo.objects.all(),
        empty_label="Seleccione un objetivo", 
        label="Objetivo"
    )

    servicio = forms.ModelChoiceField(
        queryset=Servicio.objects.none(),
        empty_label="Seleccione un servicio"
    )

    class Meta:
        model = Problema
        fields = ['servicio', 'descripcionp']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if 'objetivo' in self.data:
            try:
                objetivo_id = int(self.data.get('objetivo'))
                self.fields['servicio'].queryset = Servicio.objects.filter(
                    Objetivo_id=objetivo_id
                )
            except (ValueError, TypeError):
                pass



class AlternativaForm(forms.Form):
    descripcion = forms.CharField(max_length=200)

MESES = [
    ('m01', 'Enero'),
    ('m02', 'Febrero'),
    ('m03', 'Marzo'),
    ('m04', 'Abril'),
    ('m05', 'Mayo'),
    ('m06', 'Junio'),
    ('m07', 'Julio'),
    ('m08', 'Agosto'),
    ('m09', 'Septiembre'),
    ('m10', 'Octubre'),
    ('m11', 'Noviembre'),
    ('m12', 'Diciembre'),
]

class AccionActorForm(forms.Form):
    # Acción
    descripcion = forms.CharField(label="Acción", required=False)
    unidad_medida = forms.CharField(required=False)
    meta = forms.IntegerField(required=False)
    ptto = forms.FloatField(required=False, label="Presupuesto")
    encargado = forms.CharField(required=False, label="Responsable")
    programacion = forms.CharField(required=False)

    # Meses
    m01 = forms.FloatField(label='Enero', required=False, initial=0)
    m02 = forms.FloatField(label='Febrero', required=False, initial=0)
    m03 = forms.FloatField(label='Marzo', required=False, initial=0)
    m04 = forms.FloatField(label='Abril', required=False, initial=0)
    m05 = forms.FloatField(label='Mayo', required=False, initial=0)
    m06 = forms.FloatField(label='Junio', required=False, initial=0)
    m07 = forms.FloatField(label='Julio', required=False, initial=0)
    m08 = forms.FloatField(label='Agosto', required=False, initial=0)
    m09 = forms.FloatField(label='Septiembre', required=False, initial=0)
    m10 = forms.FloatField(label='Octubre', required=False, initial=0)
    m11 = forms.FloatField(label='Noviembre', required=False, initial=0)
    m12 = forms.FloatField(label='Diciembre', required=False, initial=0)

    # Actor
    actor_nombre = forms.CharField(label="Actores", required=False)
    actor_descripcion = forms.CharField(label="Observaciones", required=False)