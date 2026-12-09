# JAFR Student & Teacher Management System

Django multi-app portal built with PostgreSQL, pgAdmin 4, Bootstrap 5, and Render deployment support.

## Structure
- `student_information_system/` — Primary portal project + `students` app (`/`, `/students/...`, `/admin/`)
- `teacher_information_system/` — `teachers` app (`/teachers/...`)
- `render.yaml` & `build.sh` — Render Blueprint deployment (`JAFR_student_teacher_management_system`)

## Local Run (PostgreSQL)
```powershell
cd C:\xampp\htdocs\JAFR_student_teacher_management_system
python student_information_system\manage.py migrate
python student_information_system\manage.py seed_jafr_data
python student_information_system\manage.py runserver
```
