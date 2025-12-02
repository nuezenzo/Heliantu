Heliantu - MySQL + iNaturalist sync
----------------------------------
Contenido:
  - settings.py con conexión MySQL (lee variables desde .env)
  - Modelos Django (managed=False) mapeando tus tablas existentes
  - Endpoint GET /api/especies/inaturalist/?q=Helianthus
  - Endpoint POST /api/especies/inaturalist/sync/ to sync into especies table (uses raw SQL insert)
  - Celery task sync_inat_taxa and management command sync_inat_mysql

Quick start (local)
  1. Copia .env.example -> .env y configura credenciales MySQL y Redis.
  2. Instala dependencias: pip install -r requirements.txt
     Note: on many systems you need to install MySQL client dev libs (e.g., libmysqlclient-dev)
  3. Ejecuta Django: python manage.py runserver
  4. Probar consulta: GET /api/especies/inaturalist/?q=Helianthus
  5. Sincronizar (sin Celery): POST to /api/especies/inaturalist/sync/ with JSON {"q":"Helianthus","per_page":20}
  6. Para usar Celery: start redis, then run: celery -A heliantu worker -l info
     and launch: python manage.py sync_inat_mysql --q Helianthus --per_page 50
