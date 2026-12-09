import os

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand

from students.models import Student
from teachers.models import Teacher

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed sample students, teachers, and one Admin, Teacher, and Student login account.'

    def handle(self, *args, **options):
        admin_username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin').strip() or 'admin'
        admin_email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@jafr.edu.ph').strip() or 'admin@jafr.edu.ph'
        env_pw = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '').strip()
        admin_user, created = User.objects.get_or_create(
            username=admin_username,
            defaults={'email': admin_email, 'is_staff': True, 'is_superuser': True, 'is_active': True},
        )
        if created:
            admin_user.set_password(env_pw or 'admin1234')
            admin_user.save()

        teacher_group, _ = Group.objects.get_or_create(name='Teacher')
        student_group, _ = Group.objects.get_or_create(name='Student')

        teacher_username = os.environ.get('DJANGO_TEACHER_USERNAME', 'teacher').strip() or 'teacher'
        teacher_pw = os.environ.get('DJANGO_TEACHER_PASSWORD', '').strip() or 'teacher1234'
        teacher_user, t_created = User.objects.get_or_create(
            username=teacher_username,
            defaults={
                'email': 'marco.villanueva@jafr.edu.ph',
                'first_name': 'Marco',
                'last_name': 'Villanueva',
                'is_staff': False,
                'is_superuser': False,
                'is_active': True,
            },
        )
        if t_created:
            teacher_user.set_password(teacher_pw)
            teacher_user.save()
        teacher_user.groups.add(teacher_group)

        student_username = os.environ.get('DJANGO_STUDENT_USERNAME', 'student').strip() or 'student'
        student_pw = os.environ.get('DJANGO_STUDENT_PASSWORD', '').strip() or 'student1234'
        student_user, s_created = User.objects.get_or_create(
            username=student_username,
            defaults={
                'email': 'juan.delacruz@jafr.edu.ph',
                'first_name': 'Juan',
                'last_name': 'Dela Cruz',
                'is_staff': False,
                'is_superuser': False,
                'is_active': True,
            },
        )
        if s_created:
            student_user.set_password(student_pw)
            student_user.save()
        student_user.groups.add(student_group)

        students_spec = [
            ('23-SC-0001', 'Juan', 'Santos', 'Dela Cruz', 20, 'BSIT', 'juan.delacruz@jafr.edu.ph', 2),
            ('23-SC-0002', 'Bianca', 'Reyes', 'Torres', 20, 'BSIT', 'bianca.torres@jafr.edu.ph', 2),
            ('24-SC-0003', 'Miguel', '', 'Fernandez', 19, 'BSBA', 'miguel.fernandez@jafr.edu.ph', 1),
            ('22-SC-0004', 'Andrea', 'Cruz', 'Garcia', 21, 'BSBA', 'andrea.garcia@jafr.edu.ph', 3),
            ('23-SC-0005', 'Carlo', '', 'Ramos', 20, 'BSED-SOCSTUD', 'carlo.ramos@jafr.edu.ph', 2),
            ('23-SC-0006', 'Liza', '', 'Mercado', 20, 'BSED-FIL', 'liza.mercado@jafr.edu.ph', 2),
            ('22-SC-0007', 'Kevin', '', 'Castro', 21, 'BSED-SCI', 'kevin.castro@jafr.edu.ph', 3),
            ('24-SC-0008', 'Sofia', '', 'Morales', 19, 'BSED-ENG', 'sofia.morales@jafr.edu.ph', 1),
            ('23-SC-0009', 'Daniel', '', 'Perez', 20, 'BSED-MAPEH', 'daniel.perez@jafr.edu.ph', 2),
        ]
        for sid, first, middle, last, age, course, email, year_lvl in students_spec:
            Student.objects.get_or_create(
                student_id=sid,
                defaults={
                    'first_name': first,
                    'middle_name': middle,
                    'last_name': last,
                    'age': age,
                    'course': course,
                    'email': email,
                    'year_level': year_lvl,
                },
            )

        teachers_spec = [
            ('Marco', 'Villanueva', 'marco.villanueva@jafr.edu.ph', 'BSIT', '09171234501'),
            ('Clarisse', 'Mendoza', 'clarisse.mendoza@jafr.edu.ph', 'BSBA', '09171234502'),
            ('Ramon', 'Bautista', 'ramon.bautista@jafr.edu.ph', 'BSED-SOCSTUD', '09171234503'),
            ('Marites', 'Santos', 'marites.santos@jafr.edu.ph', 'BSED-FIL', '09171234504'),
            ('Elena', 'Reyes', 'elena.reyes@jafr.edu.ph', 'BSED-SCI', '09171234505'),
            ('Gabriel', 'Navarro', 'gabriel.navarro@jafr.edu.ph', 'BSED-ENG', '09171234506'),
            ('Paolo', 'Aquino', 'paolo.aquino@jafr.edu.ph', 'BSED-MAPEH', '09171234507'),
        ]
        for first, last, email, dept, phone in teachers_spec:
            Teacher.objects.get_or_create(
                email=email,
                defaults={
                    'first_name': first,
                    'last_name': last,
                    'department': dept,
                    'contact_number': phone,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Seeded {Student.objects.count()} students and {Teacher.objects.count()} teachers.'
            )
        )
