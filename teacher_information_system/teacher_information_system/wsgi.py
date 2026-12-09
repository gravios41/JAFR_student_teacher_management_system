import os
import sys
from pathlib import Path

from django.core.wsgi import get_wsgi_application

BASE_DIR = Path(__file__).resolve().parent.parent
STUDENT_PROJECT_DIR = BASE_DIR.parent / 'student_information_system'
if str(STUDENT_PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(STUDENT_PROJECT_DIR))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teacher_information_system.settings')
application = get_wsgi_application()
