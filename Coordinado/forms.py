from django import forms
from django.forms import inlineformset_factory
from .models import reunion, Acuerdo, Objetivo, RegistroAvance, Instancia


class ReunionForm(forms.ModelForm):


  
   
    class Meta:




        model = reunion
        fields = [
            'instancia',
            'fecha',
            'horainicio',
            'horafin',
            'modConvocatoria',
            'modConfirmacion',
            'linkReunion',
        ]
        
        Instancia_choices = [
        ('Seleccione una instancia', 'Seleccione una instancia'),
        ('Comité de Coordinación', 'Comité de Coordinación'),
        ('Comité Técnico', 'Comité Técnico'),
        ('Mesa de Trabajo', 'Mesa de Trabajo'),
        ('Grupo de Trabajo', 'Grupo de Trabajo'),
        ('Otro', 'Otro'),
        ]



      

        widgets = {'instancia': forms.Select(attrs={'class': 'form-control'}, choices=Instancia_choices), 
                   'fecha': forms.DateInput(attrs={ 'class': 'form-control', 'type': 'date','placeholder':'dd/mm/yyyy' }), 
                   'horainicio': forms.TimeInput(attrs={ 'class': 'form-control', 'type': 'time' }), 
                   'horafin': forms.TimeInput(attrs={ 'class': 'form-control', 'type': 'time' }), 
                   'modConvocatoria': forms.Select(attrs={'class': 'form-control'}), 
                   'modConfirmacion': forms.Select(attrs={'class': 'form-control'}), 
                   'linkReunion': forms.URLInput(attrs={'class': 'form-control'}),
                   }


    def __init__(self, *args, **kwargs):
        coordinador = kwargs.pop('coordinador', None)
        super().__init__(*args, **kwargs)

        if coordinador:
            self.fields['instancia'].queryset = Instancia.objects.filter(
                coordinador=coordinador
            )


        self.fields['instancia'].choices=(
            list(self.fields['instancia'].choices)
            + [('nueva', '➕ NUEVA INSTANCIA')]
        )






class AcuerdoForm(forms.ModelForm):
    objetivos = forms.ModelMultipleChoiceField(
        queryset=Objetivo.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Acuerdo
        fields = ['descripcion'] #'estado']

        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4, 'cols': 120, 'placeholder': 'Describa el acuerdo...'}),
            'estado': forms.Select(attrs={'class': 'form-control', 'default': 'Pendiente'}),
        }


# 🔹 FORMSET Reunión → Acuerdos
AcuerdoFormSet = inlineformset_factory(
    reunion,
    Acuerdo,
    form=AcuerdoForm,
    extra=0,
    can_delete=False,
)




class RegistroAvanceForm(forms.ModelForm):
    class Meta:
        model = RegistroAvance
        fields = ['fecha', 'descripcion']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
        }
