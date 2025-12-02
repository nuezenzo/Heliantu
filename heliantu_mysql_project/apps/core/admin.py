from django.contrib import admin
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from apps.core.models import Usuario, Especie, Ecosistema, Observacion, CondicionAmbiental, Publicacion
from .models import Ecosistema
# Crear grupo y asignar permisos a todos los modelos
admin_group, created = Group.objects.get_or_create(name='Administradores')
modelos = [Usuario, Especie, Ecosistema, Observacion, CondicionAmbiental, Publicacion]

for modelo in modelos:
    content_type = ContentType.objects.get_for_model(modelo)
    permisos = Permission.objects.filter(content_type=content_type)
    admin_group.permissions.add(*permisos)

# Registro de modelos en el admin
@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'nombre', 'email', 'rol', 'fecha_registro')
    search_fields = ('nombre', 'email', 'rol')
    list_filter = ('rol',)
    ordering = ('user_id',)

@admin.register(Especie)
class EspecieAdmin(admin.ModelAdmin):
    list_display = ('nombre_cientifico', 'nombre_comun', 'reino', 'estado_conservacion')
    search_fields = ('nombre_cientifico', 'nombre_comun', 'reino')
    list_filter = ('reino', 'categoria_ods')
    ordering = ('nombre_cientifico',)


@admin.register(Ecosistema)
class EcosistemaAdmin(admin.ModelAdmin):
    list_display = ('ecosistema_id', 'nombre', 'tipo', 'region')
    search_fields = ('nombre', 'tipo', 'region')
    list_filter = ('tipo', 'region')
    ordering = ('ecosistema_id',)

@admin.register(Observacion)
class ObservacionAdmin(admin.ModelAdmin):
    list_display = ('observacion_id', 'especie', 'usuario', 'fecha_hora', 'privacidad')
    search_fields = ('especie__nombre_cientifico', 'usuario__nombre')
    list_filter = ('privacidad',)
    ordering = ('observacion_id',)

@admin.register(CondicionAmbiental)
class CondicionAmbientalAdmin(admin.ModelAdmin):
    list_display = ('condicion_id', 'observacion', 'temperatura', 'humedad', 'ph_agua')
    search_fields = ('observacion__observacion_id',)
    ordering = ('condicion_id',)

@admin.register(Publicacion)
class PublicacionAdmin(admin.ModelAdmin):
    list_display = ('publicacion_id', 'usuario', 'titulo', 'fecha_publicacion', 'acceso')
    search_fields = ('titulo', 'usuario__nombre')
    list_filter = ('acceso',)
    ordering = ('publicacion_id',)
