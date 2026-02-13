"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/wsgi/
"""

import os
import sys
from pathlib import Path

from django.core.wsgi import get_wsgi_application

# Ajouter le répertoire du projet au chemin Python
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

# Charger les variables d'environnement
from dotenv import load_dotenv
load_dotenv(os.path.join(BASE_DIR, '.env'))

# Configuration de l'environnement Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Configuration de MongoEngine
from mongoengine import connect
from config.settings import MONGODB_NAME, MONGODB_HOST, MONGODB_PORT

# Établir la connexion à MongoDB
connect(
    db=MONGODB_NAME,
    host=MONGODB_HOST,
    port=MONGODB_PORT,
    alias='default'
)

# Obtenir l'application WSGI
application = get_wsgi_application()
