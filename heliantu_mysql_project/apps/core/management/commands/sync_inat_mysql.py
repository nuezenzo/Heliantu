from django.core.management.base import BaseCommand
from apps.core.tasks import sync_inat_taxa
class Command(BaseCommand):
    help = 'Lanza tarea Celery para sincronizar taxones desde iNaturalist (MySQL)'
    def add_arguments(self, parser):
        parser.add_argument('--q', type=str, default='Helianthus')
        parser.add_argument('--per_page', type=int, default=50)
    def handle(self, *args, **options):
        res = sync_inat_taxa.delay(q=options['q'], per_page=options['per_page'])
        self.stdout.write(self.style.SUCCESS(f'Tarea lanzada: {res.id}'))
