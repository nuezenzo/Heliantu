from django.db import models


class Usuario(models.Model):
    user_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150)
    email = models.CharField(max_length=150, unique=True)
    contraseña = models.CharField(max_length=255)
    rol = models.CharField(max_length=20)
    fecha_registro = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'usuarios'

class Especie(models.Model):
    nombre_cientifico = models.CharField(max_length=200, primary_key=True)
    nombre_comun = models.CharField(max_length=200, blank=True)
    reino = models.CharField(max_length=100, blank=True)
    categoria_ods = models.CharField(max_length=50, default='Nativa')
    descripcion = models.TextField(blank=True)
    estado_conservacion = models.CharField(max_length=50, blank=True, null=True)

    # AHORA ImageField real
    foto = models.ImageField(upload_to='fotos_especies/', blank=True, null=True)

    class Meta:
        db_table = 'especies'
        managed = False
class Ecosistema(models.Model):
    ecosistema_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    tipo = models.CharField(
        max_length=20,
        choices=[
            ('Terrestre', 'Terrestre'),
            ('Marino', 'Marino'),
            ('Acuifero', 'Acuifero'),
            ('Mixto', 'Mixto')
        ]
    )
    region = models.CharField(max_length=150, blank=True, null=True)

    class Meta:
        db_table = 'ecosistemas'
        managed = False


class Observacion(models.Model):
    observacion_id = models.AutoField(primary_key=True)
    especie = models.ForeignKey(Especie, db_column='especie_id', on_delete=models.DO_NOTHING)
    usuario = models.ForeignKey(Usuario, db_column='usuario_id', on_delete=models.DO_NOTHING)
    fecha_hora = models.DateTimeField()
    latitud = models.DecimalField(max_digits=9, decimal_places=6)
    longitud = models.DecimalField(max_digits=9, decimal_places=6)
    medio = models.CharField(max_length=20)
    habitat = models.CharField(max_length=150, null=True)
    foto_url = models.CharField(max_length=255, null=True)
    notas = models.TextField(null=True)
    privacidad = models.CharField(max_length=10, default='Publico')

    class Meta:
        managed = False
        db_table = 'observaciones'

class CondicionAmbiental(models.Model):
    condicion_id = models.AutoField(primary_key=True)
    observacion = models.ForeignKey(Observacion, db_column='observacion_id', on_delete=models.DO_NOTHING)
    temperatura = models.DecimalField(max_digits=4, decimal_places=1, null=True)
    humedad = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    ph_agua = models.DecimalField(max_digits=3, decimal_places=2, null=True)
    ciclo_lunar = models.CharField(max_length=50, null=True)
    marea = models.CharField(max_length=50, null=True)

    class Meta:
        managed = False
        db_table = 'condiciones_ambientales'

class Publicacion(models.Model):
    publicacion_id = models.AutoField(primary_key=True)
    usuario = models.ForeignKey(Usuario, db_column='usuario_id', on_delete=models.DO_NOTHING)
    titulo = models.CharField(max_length=255)
    resumen = models.TextField(null=True)
    fecha_publicacion = models.DateField(null=True)
    acceso = models.CharField(max_length=10, default='Publico')

    class Meta:
        managed = False
        db_table = 'publicaciones'

