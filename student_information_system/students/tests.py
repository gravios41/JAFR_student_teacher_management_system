from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from teachers.models import Teacher

from .models import Student

User = get_user_model()


class StudentSystemTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_superuser(
            username='admin',
            email='admin@jafr.edu.ph',
            password='testpassword123',
        )
        teacher_group, _ = Group.objects.get_or_create(name='Teacher')
        student_group, _ = Group.objects.get_or_create(name='Student')

        self.teacher_user = User.objects.create_user(username='teacher', password='testpassword123')
        self.teacher_user.groups.add(teacher_group)

        self.student_user = User.objects.create_user(username='student', password='testpassword123')
        self.student_user.groups.add(student_group)
        self.student = Student.objects.create(
            student_id='23-SC-1001',
            first_name='Juan',
            middle_name='Santos',
            last_name='Dela Cruz',
            age=20,
            course='BSIT',
            email='juan@jafr.edu.ph',
            year_level=2,
        )
        self.teacher = Teacher.objects.create(
            first_name='Ana',
            last_name='Lim',
            email='ana@jafr.edu.ph',
            department='BSIT',
        )

    def test_authentication_required_and_login_logout(self):
        anon_resp = self.client.get(reverse('portal_home'))
        self.assertRedirects(anon_resp, f"{reverse('login')}?next={reverse('portal_home')}")

        anon_list = self.client.get(reverse('student_list'))
        self.assertRedirects(anon_list, f"{reverse('login')}?next={reverse('student_list')}")

        login_page = self.client.get(reverse('login'))
        self.assertEqual(login_page.status_code, 200)
        self.assertContains(login_page, 'Sign In')

        bad_login = self.client.post(
            reverse('login'),
            {'username': 'admin', 'password': 'wrong-password'},
        )
        self.assertEqual(bad_login.status_code, 200)
        self.assertContains(bad_login, 'Invalid username or password')

        good_login = self.client.post(
            reverse('login'),
            {'username': 'admin', 'password': 'testpassword123'},
        )
        self.assertRedirects(good_login, reverse('portal_home'))

        logout_resp = self.client.post(reverse('logout'))
        self.assertRedirects(logout_resp, reverse('login'))

    def test_role_permissions_and_seed_accounts(self):
        # Student account has read-only access
        self.client.force_login(self.student_user)
        student_list_resp = self.client.get(reverse('student_list'))
        self.assertContains(student_list_resp, 'View Only')
        self.assertNotContains(student_list_resp, '+ Add Student')
        denied_create = self.client.get(reverse('student_create'))
        self.assertRedirects(denied_create, reverse('student_list'))

        # Teacher account can manage students but is view-only for teachers
        self.client.force_login(self.teacher_user)
        self.assertEqual(self.client.get(reverse('student_create')).status_code, 200)
        teacher_list_resp = self.client.get(reverse('teacher_list'))
        self.assertContains(teacher_list_resp, 'View Only')
        self.assertNotContains(teacher_list_resp, '+ Add Teacher')
        denied_teacher_create = self.client.get(reverse('teacher_create'))
        self.assertRedirects(denied_teacher_create, reverse('teacher_list'))

        # Seed command creates exactly one Admin, Teacher, and Student account
        User.objects.all().delete()
        call_command('seed_jafr_data')
        self.assertTrue(User.objects.filter(username='admin', is_superuser=True).exists())
        self.assertTrue(User.objects.filter(username='teacher', groups__name='Teacher').exists())
        self.assertTrue(User.objects.filter(username='student', groups__name='Student').exists())

    def test_portal_home_and_student_list(self):
        self.client.force_login(self.user)
        portal_resp = self.client.get(reverse('portal_home'))
        self.assertEqual(portal_resp.status_code, 200)
        self.assertEqual(portal_resp.context['total_students'], 1)
        self.assertEqual(portal_resp.context['total_teachers'], 1)
        self.assertContains(portal_resp, '1 student')
        self.assertContains(portal_resp, '1 teacher')

        resp = self.client.get(reverse('student_list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, '23-SC-1001')
        self.assertContains(resp, 'Year 2')

        create_page = self.client.get(reverse('student_create'))
        self.assertEqual(create_page.status_code, 200)

    def test_student_crud_and_filters(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            reverse('student_create'),
            {
                'last_name': 'Hopper',
                'first_name': 'Grace',
                'middle_name': '',
                'age': 21,
                'course': 'BSED-ENG',
                'email': 'grace@jafr.edu.ph',
                'year_level': 3,
                'student_id': '23-SC-1002',
            },
        )
        self.assertRedirects(resp, reverse('student_list'))
        created = Student.objects.get(student_id='23-SC-1002')

        filtered = self.client.get(reverse('student_list') + '?course=BSED-ENG&year_level=3')
        self.assertContains(filtered, '23-SC-1002')
        self.assertNotContains(filtered, '23-SC-1001')

        self.client.post(
            reverse('student_update', kwargs={'pk': created.pk}),
            {
                'last_name': 'Hopper',
                'first_name': 'Grace',
                'middle_name': 'Brewster',
                'age': 22,
                'course': 'BSED-ENG',
                'email': 'grace@jafr.edu.ph',
                'year_level': 4,
                'student_id': '23-SC-1002',
            },
        )
        created.refresh_from_db()
        self.assertEqual(created.year_level, 4)

        self.client.post(reverse('student_delete', kwargs={'pk': created.pk}))
        self.assertFalse(Student.objects.filter(pk=created.pk).exists())
