import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from students.models import Student
from teachers.models import Teacher

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed sample students and teachers (BSIT, BSBA, BSED majors) and ensure admin superuser exists.'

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
