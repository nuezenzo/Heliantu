import os
from celery import Celery
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'heliantu.settings')
app = Celery('heliantu')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
