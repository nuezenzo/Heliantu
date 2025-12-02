from django.shortcuts import render, redirect
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .inat_client import INatClient
from .models import Especie, Ecosistema 
from django.db import connection
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser, JSONParser
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from .models import Especie

# ==============================
# Vistas HTML
# ==============================

def home(request):
    return render(request, 'home.html')
def home(request):
    is_admin = request.user.groups.filter(name="Administradores").exists() if request.user.is_authenticated else False
    return render(request, "home.html", {"is_admin": is_admin})

def especies_view(request):
    if request.method == 'POST':
        nombre_cientifico = request.POST.get('nombre_cientifico')
        nombre_comun = request.POST.get('nombre_comun')
        reino = request.POST.get('reino')
        categoria_ods = request.POST.get('categoria_ods')
        descripcion = request.POST.get('descripcion')
        estado_conservacion = request.POST.get('estado_conservacion')
        foto = request.FILES.get('foto')

        nueva = Especie(
            nombre_cientifico=nombre_cientifico,
            nombre_comun=nombre_comun,
            reino=reino,
            categoria_ods=categoria_ods,
            descripcion=descripcion,
            estado_conservacion=estado_conservacion,
            foto=foto if foto else None
        )
        nueva.save()
        return redirect('especies')

    especies = Especie.objects.all().order_by('-nombre_cientifico')
    return render(request, 'especies.html', {'especies': especies})

def ecosistemas_view(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        tipo = request.POST.get('tipo')
        region = request.POST.get('region')

        if not nombre:
            ecosistemas = Ecosistema.objects.all().order_by('-ecosistema_id')
            return render(request, 'ecosistemas.html', {
                'ecosistemas': ecosistemas,
                'error': 'El nombre del ecosistema es obligatorio.'
            })

        nuevo = Ecosistema(
            nombre=nombre,
            descripcion=descripcion,
            tipo=tipo,
            region=region
        )
        nuevo.save()
        return redirect('ecosistemas')

    ecosistemas = Ecosistema.objects.all().order_by('-ecosistema_id')
    return render(request, 'ecosistemas.html', {'ecosistemas': ecosistemas})

def observaciones(request):
    especies = Especie.objects.all()
    return render(request, "observaciones.html", {"especies": especies})

def acerca(request):
    return render(request, 'acerca.html')

def contacto(request):
    return render(request, 'contacto.html')

# login y w

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")

    return render(request, 'login.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # Validaciones básicas
        if not username or not email or not password1 or not password2:
            messages.error(request, 'Todos los campos son obligatorios.')
        elif password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya está en uso.')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'El correo ya está registrado.')
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            user.save()
            messages.success(request, 'Registro exitoso. ¡Ya puedes iniciar sesión!')
            return redirect('login')

    return render(request, 'register.html')

def contacto(request):
    return render(request, 'contacto.html')

def logout_view(request):
    logout(request)
    return redirect('home')
@login_required(login_url='login')
def panel_view(request):
    return render(request, 'panel.html')

# API: Añadir especie manualmente


@method_decorator(csrf_exempt, name='dispatch')
@method_decorator(csrf_exempt, name='dispatch')
class AddEspecieView(APIView):
    parser_classes = [
        FormParser,
        MultiPartParser,
        JSONParser
    ]

    def post(self, request, *args, **kwargs):
        try:
            data = request.data

            nombre_cientifico = data.get('nombre_cientifico')
            if not nombre_cientifico:
                return Response({'error': 'El nombre científico es obligatorio'}, status=400)

            if Especie.objects.filter(nombre_cientifico=nombre_cientifico).exists():
                return Response({'error': 'La especie ya existe'}, status=400)

            foto_file = request.FILES.get("foto")

            especie = Especie(
                nombre_cientifico=nombre_cientifico,
                nombre_comun=data.get("nombre_comun", ""),
                reino=data.get("reino", ""),
                categoria_ods=data.get("categoria_ods", "Nativa"),
                descripcion=data.get("descripcion", ""),
                estado_conservacion=data.get("estado_conservacion", None),
                foto=foto_file  # se guarda en /media/fotos_especies/
            )
            especie.save()

            return Response({
                'success': True,
                'message': f"Especie '{nombre_cientifico}' registrada correctamente.",
                'foto_url': especie.foto.url if especie.foto else None
            }, status=201)

        except Exception as e:
            return Response({'error': str(e)}, status=500)



# API: Buscar especies desde iNaturalist


class InaturalistTaxaView(APIView):
    def get(self, request):
        q = request.GET.get('q', 'Helianthus')
        params = {'q': q, 'rank': 'species', 'per_page': request.GET.get('per_page', 30)}
        client = INatClient()

        try:
            data = client.get_taxa(**params)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_502_BAD_GATEWAY)

        results = data.get('results', [])
        species_list = []

        for r in results:
            species_list.append({
                'nombre_cientifico': r.get('name'),
                'nombre_comun': r.get('preferred_common_name'),
                'reino': r.get('iconic_taxon_name'),
                'estado_conservacion': (r.get('conservation_status') or {}).get('status', 'Desconocido'),
                'foto': (r.get('default_photo') or {}).get('medium_url')
            })

        return Response(species_list, status=status.HTTP_200_OK)


# ==============================
# API: Sincronizar especies a BD local
# ==============================

class InaturalistSyncView(APIView):
    def post(self, request):
        q = request.data.get('q', 'Helianthus')
        params = {'q': q, 'rank': 'species', 'per_page': request.data.get('per_page', 50)}
        client = INatClient()

        try:
            data = client.get_taxa(**params)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_502_BAD_GATEWAY)

        created = 0
        skipped = 0

        for r in data.get('results', []):
            sci = r.get('name')
            if Especie.objects.filter(nombre_cientifico=sci).exists():
                skipped += 1
                continue

            Especie.objects.create(
                nombre_cientifico=sci,
                nombre_comun=r.get('preferred_common_name') or '',
                reino=r.get('iconic_taxon_name') or '',
                categoria_ods='Nativa',
                descripcion='Sin descripción',
                estado_conservacion=(r.get('conservation_status') or {}).get('status', 'Desconocido')
            )
            created += 1

        return Response({'created': created, 'skipped': skipped}, status=status.HTTP_201_CREATED)
# Función para verificar si el usuario es parte del grupo Administradores
def es_admin(user):
    return user.groups.filter(name='Administradores').exists() or user.is_superuser

@login_required
@user_passes_test(es_admin)
def admin_dashboard(request):
    # Puedes enviar datos para mostrar estadísticas o listas
    return render(request, 'core/admin_dashboard.html', {})

    