import os
import sys
from pathlib import Path

from django.core.asgi import get_asgi_application

PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'JAFR_STUDENT_TEACHER_MANAGEMENT_SYSTEM.settings',
)
application = get_asgi_application()
