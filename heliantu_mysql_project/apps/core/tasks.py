from celery import shared_task
from .models import Especie
from .inat_client import get_inat_species

@shared_task
def sync_inaturalist_species():
    especies = get_inat_species()
    count = 0
    for e in especies:
        obj, created = Especie.objects.get_or_create(
            nombre_cientifico=e.get('scientific_name', 'Desconocido'),
            defaults={
                'nombre_comun': e.get('preferred_common_name', ''),
                'reino': e.get('iconic_taxon_name', ''),
                'url_imagen': e.get('default_photo', {}).get('medium_url', '')
            }
        )
        if created:
            count += 1
    return f"{count} especies sincronizadas."
