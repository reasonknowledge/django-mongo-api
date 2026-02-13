#!/usr/bin/env python
"""Django's command-line utility for administrative tasks with MongoEngine support."""
import os
import sys

def main():
  os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

  try:
    is_migration_command = len(sys.argv) > 1 and sys.argv[1] in ('makemigrations', 'migrate')

    if is_migration_command:
      print("\033[93mNote: MongoDB ne nécessite pas de migrations. Cette commande n'aura pas d'effet.\033[0m")
      return

    from django.core.management import execute_from_command_line

    from mongoengine import connect
    from config.settings import MONGODB_NAME, MONGODB_HOST, MONGODB_PORT

    connect(
      db=MONGODB_NAME,
      host=MONGODB_HOST,
      port=MONGODB_PORT,
      alias='default'
    )

    execute_from_command_line(sys.argv)

  except ImportError as exc:
    raise ImportError(
      "Couldn't import Django. Are you sure it's installed and "
      "available on your PYTHONPATH environment variable? Did you "
      "forget to activate a virtual environment?"
    ) from exc

  except Exception as e:
    print(f"\033[91mErreur lors de la connexion à MongoDB: {str(e)}\033[0m")
    sys.exit(1)

if __name__ == '__main__':
  main()
