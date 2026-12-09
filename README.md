# JAFR Student & Teacher Management System

Django multi-app portal built with PostgreSQL, pgAdmin 4, Bootstrap 5, and Render deployment support.

## Structure
- `manage.py` — Django entry point at the repository root
- `JAFR_STUDENT_TEACHER_MANAGEMENT_SYSTEM/` — The single Django project and both applications, without a duplicate nested project folder
- `JAFR_STUDENT_TEACHER_MANAGEMENT_SYSTEM/students/` — Student application
- `JAFR_STUDENT_TEACHER_MANAGEMENT_SYSTEM/teachers/` — Teacher application
- `/` — Portal dashboard
- `/students/...` — Student management
- `/teachers/...` — Teacher management
- `/admin/` — Django administration
- `render.yaml` & `build.sh` — Render Blueprint deployment (`JAFR_student_teacher_management_system`)

## Local Run (PostgreSQL)
```powershell
cd C:\xampp\htdocs\JAFR_student_teacher_management_system
python manage.py migrate
python manage.py seed_jafr_data
python manage.py runserver
```
