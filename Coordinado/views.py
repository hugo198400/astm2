from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.http import JsonResponse, HttpResponseForbidden
from .models import RelacionAO, Coordinador, Acuerdo, Instancia, reunion
from .forms import ReunionForm, AcuerdoFormSet, RegistroAvanceForm
from django.contrib.auth.decorators import login_required
import shutil
import datetime
from django.conf import settings
from pathlib import Path

@login_required
def crear_reunion(request):
    
    coordinador=Coordinador.objects.get(user=request.user)  
    
    if request.method == 'POST':
        #reunion_form = ReunionForm(request.POST)
        reunion_form = ReunionForm(
            request.POST,coordinador=coordinador
        )
        acuerdo_formset = AcuerdoFormSet(request.POST, prefix='acuerdo')

        if reunion_form.is_valid() and acuerdo_formset.is_valid():
            # Guardar reunión
            reunion_obj = reunion_form.save(commit=False)
            reunion_obj.coordinador = Coordinador.objects.get(user=request.user)
            reunion_obj.save()


            # Guardar acuerdos
            acuerdos = acuerdo_formset.save(commit=False)

            for form, acuerdo in zip(acuerdo_formset.forms, acuerdos):
                acuerdo.reunion = reunion_obj
                acuerdo.save()

                # Guardar relación Acuerdo ↔ Objetivos
                objetivos = form.cleaned_data.get('objetivos', [])
                for obj in objetivos:
                    RelacionAO.objects.create(
                        acuerdo=acuerdo,
                        objetivo=obj
                    )

            return redirect('Index')

    else:
        #reunion_form = ReunionForm()
        reunion_form = ReunionForm(coordinador=coordinador)
        acuerdo_formset = AcuerdoFormSet(prefix='acuerdo')

    context = {
        'reunion_form': reunion_form,
        'acuerdo_formset': acuerdo_formset,
        'coordinador': coordinador,
    }


    #print("Coordinador:", coordinador.id)
    #print(
   #     Instancia.objects.filter(coordinador=coordinador).values_list('id', 'nombre')
   # )
    return render(request, 'crear_reunion.html', context)

@login_required
def MatrizAcuerdos(request):
    
    if request.user.is_superuser:
        acuerdos= Acuerdo.objects.all()
    else:     
        acuerdos= Acuerdo.objects.all().filter(reunion__coordinador__user=request.user).select_related('reunion').prefetch_related('relacionao_set__objetivo')


    context = {
        'acuerdos': acuerdos
    }

    return render(request, 'matriz_Acuerdos.html', context)

@login_required
@transaction.atomic
def registrar_avance(request):
    if request.method == 'POST':
        acuerdo_id = request.POST.get('acuerdo_id')
        acuerdo = get_object_or_404(Acuerdo, id=acuerdo_id)

        form = RegistroAvanceForm(request.POST)
        if form.is_valid():
            avance = form.save(commit=False)
            avance.acuerdo = acuerdo
            avance.save()

            # 🔥 ACTUALIZAR ESTADO DEL ACUERDO
            acuerdo.estado = avance.descripcion
            acuerdo.save(update_fields=['estado'])

    return redirect('matriz_acuerdos')

def datos_instancia(request):
    instancia_id = request.GET.get('instancia_id')
    try:
        instancia = Instancia.objects.get(id=instancia_id)
        data = {
            'nombre': instancia.nombre,
            'norma': instancia.Norma,
            'temporal': instancia.temporal,
            'entidad': instancia.entidad,
            'acreditacion': instancia.acreditacion,
        }
    except Instancia.DoesNotExist:
        data = {}

    return JsonResponse(data)

@login_required
def crear_instancia(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        norma = request.POST.get('norma')
        temporal1 = request.POST.get('temporal')
        entidad = request.POST.get('entidad')
        acreditacion = request.POST.get('acreditacion')

        coordinador = Coordinador.objects.get(user=request.user)

        nueva_instancia = Instancia.objects.create(
            coordinador=coordinador,
            nombre=nombre,
            Norma=norma,
            temporal=True if temporal1 == 'True' else False,
            entidad=entidad,
            acreditacion=True if acreditacion == 'True' else False,
        )
        #print(temporal1)
        return redirect('crear_reunion')


    return JsonResponse({'error': 'Método no permitido'}, status=405)

@login_required
def datos_matriz(request):
    acuerdos = Acuerdo.objects.select_related(
        'reunion',
        'reunion__instancia',
        'reunion__coordinador'
    )

    data = []

    for a in acuerdos:
        data.append({
            'acuerdo': a.descripcion,
            'estado': a.estado,
            'fecha': a.reunion.fecha if a.reunion else None,
            'instancia': str(a.reunion.instancia) if a.reunion else None,
            'coordinador': str(a.reunion.coordinador) if a.reunion else None,
            'departamento': str(a.reunion.coordinador.departamento) if a.reunion else None,
        })

    return JsonResponse(data, safe=False)






@transaction.atomic
@login_required
def editar_reunion(request, reunion_id):

    if request.user.is_superuser:
        
        reunion_obj=get_object_or_404(reunion,id=reunion_id)
    else:     
        coordinador = Coordinador.objects.get(user=request.user)
        reunion_obj = get_object_or_404(
            reunion,
            id=reunion_id,
            coordinador=coordinador
        )





    if request.method == 'POST':
        
        if request.user.is_superuser:
            reunion_form = ReunionForm(
                request.POST,
                instance=reunion_obj
            )
        else:    
            reunion_form = ReunionForm(
                request.POST,
                instance=reunion_obj,
                coordinador=coordinador
            )

        acuerdo_formset = AcuerdoFormSet(
            request.POST,
            instance=reunion_obj,
            prefix='acuerdo'
        )

        if reunion_form.is_valid() and acuerdo_formset.is_valid():
            reunion_form.save()
            acuerdo_formset.save()
            return redirect('Index')

    else:
        if request.user.is_superuser:
            reunion_form = ReunionForm(
            instance=reunion_obj
            )
        else:
            reunion_form = ReunionForm(
            instance=reunion_obj,
            coordinador=coordinador
            )

        acuerdo_formset = AcuerdoFormSet(
            instance=reunion_obj,
            prefix='acuerdo'
        )

    context = {
        'reunion_form': reunion_form,
        'acuerdo_formset': acuerdo_formset,
        'reunion': reunion_obj
    }

    return render(request, 'editar_reunion.html', context)
