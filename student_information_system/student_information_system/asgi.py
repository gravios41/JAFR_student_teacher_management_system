import os
import sys
from pathlib import Path

from django.core.asgi import get_asgi_application

BASE_DIR = Path(__file__).resolve().parent.parent
TEACHER_APP_DIR = BASE_DIR.parent / 'teacher_information_system'
if str(TEACHER_APP_DIR) not in sys.path:
    sys.path.insert(0, str(TEACHER_APP_DIR))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_information_system.settings')
application = get_asgi_application()
