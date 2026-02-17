
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import ProblemaForm, AlternativaForm, AccionActorForm
from .models import Servicio, Responsable, Actor, Alternativa, Accion
from django.http import JsonResponse
from django.http import HttpResponse

# Create your views here.
from django.contrib.auth.views import LoginView
from .forms import LoginForm

class CustomLoginView(LoginView):
    template_name = 'login.html'
    authentication_form = LoginForm

'''
@login_required
def index(request):
    return render(request, 'index.html')
'''

def inicio(request):
    return render(request, 'inicio.html')



@login_required
def index(request):
    user = request.user

    es_coordinador = user.groups.filter(name='Coordinador').exists()
    es_responsable = user.groups.filter(name='Responsable').exists()

    return render(request, 'index.html', {
        'es_coordinador': es_coordinador,
        'es_responsable': es_responsable,
    })





@login_required
def crear_problema(request):
    MAX_ACCIONES = 3

    if request.method == 'POST':
        problema_form = ProblemaForm(request.POST)
        alternativa_form = AlternativaForm(request.POST)

        # 🔥 CLAVE: recargar servicios según objetivo
        if request.POST.get('objetivo'):
            problema_form.fields['servicio'].queryset = Servicio.objects.filter(
                Objetivo_id=request.POST.get('objetivo')
            )

        acciones_forms = [
            AccionActorForm(request.POST, prefix=str(i))
            for i in range(MAX_ACCIONES)
        ]

        if problema_form.is_valid() and alternativa_form.is_valid():

            acciones_validas = [
                f for f in acciones_forms
                if f.is_valid() and f.cleaned_data.get('descripcion')
            ]

            if acciones_validas:
                # ───────── PROBLEMA ─────────
                problema = problema_form.save(commit=False)
                problema.responsable = Responsable.objects.get(user=request.user)
                problema.save()

                # ───────── ALTERNATIVA ─────────
                alternativa = Alternativa.objects.create(
                    problema=problema,
                    descripcion=alternativa_form.cleaned_data['descripcion']
                )

                # ───────── ACCIONES + ACTORES ─────────
                for form in acciones_validas:
                    accion = Accion.objects.create(
                        alternativa=alternativa,
                        descripcion=form.cleaned_data['descripcion'],
                        unidad_medida=form.cleaned_data.get('unidad_medida'),
                        meta=form.cleaned_data.get('meta'),
                        ptto=form.cleaned_data.get('ptto'),
                        encargado=form.cleaned_data.get('encargado'),
                        programacion=form.cleaned_data.get('programacion'),
                        m01=form.cleaned_data.get('m01') or 0,
                        m02=form.cleaned_data.get('m02') or 0,
                        m03=form.cleaned_data.get('m03') or 0,
                        m04=form.cleaned_data.get('m04') or 0,
                        m05=form.cleaned_data.get('m05') or 0,
                        m06=form.cleaned_data.get('m06') or 0,
                        m07=form.cleaned_data.get('m07') or 0,
                        m08=form.cleaned_data.get('m08') or 0,
                        m09=form.cleaned_data.get('m09') or 0,
                        m10=form.cleaned_data.get('m10') or 0,
                        m11=form.cleaned_data.get('m11') or 0,
                        m12=form.cleaned_data.get('m12') or 0,
                    )

                    # ✔ ACTOR DEPENDIENTE DE ACCIÓN
                    if form.cleaned_data.get('actor_nombre'):
                        Actor.objects.create(
                            accion=accion,
                            nombre=form.cleaned_data['actor_nombre'],
                            descripcion=form.cleaned_data.get('actor_descripcion')
                        )

                return redirect('Index')

    else:
        problema_form = ProblemaForm()
        alternativa_form = AlternativaForm()
        acciones_forms = [
            AccionActorForm(prefix=str(i)) for i in range(3)
        ]

    return render(request, 'crear_problema.html', {
        'problema_form': problema_form,
        'alternativa_form': alternativa_form,
        'acciones_forms': acciones_forms
    })


@login_required
def cargar_servicios(request):
    objetivo_id = request.GET.get('objetivo')
    servicios = Servicio.objects.filter(Objetivo_id=objetivo_id)
    data = [{'id': s.id, 'nombre': s.nombre} for s in servicios]
    return JsonResponse(data, safe=False)


@login_required
def matriz(request):
    acciones = Accion.objects.select_related(
        'alternativa__problema__servicio__Objetivo'
    ).prefetch_related(
        'actor_set'
    ).filter(alternativa__problema__responsable__user=request.user)

    return render(request, 'matriz.html', {
        'acciones': acciones
    })

def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('/')




