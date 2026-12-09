from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Teacher

User = get_user_model()


class TeacherSystemTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_superuser(
            username='admin',
            email='admin@jafr.edu.ph',
            password='testpassword123',
        )
        self.teacher = Teacher.objects.create(
            first_name='Marco',
            last_name='Villanueva',
            email='marco@jafr.edu.ph',
            department='BSIT',
            contact_number='09171234567',
        )

    def test_teacher_id_auto_generated_and_crud(self):
        anon_resp = self.client.get(reverse('teacher_list'))
        self.assertRedirects(anon_resp, f"{reverse('login')}?next={reverse('teacher_list')}")

        self.client.force_login(self.user)
        self.assertTrue(self.teacher.teacher_id.startswith('TC-'))
        resp = self.client.get(reverse('teacher_list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, self.teacher.teacher_id)

        create_page = self.client.get(reverse('teacher_create'))
        self.assertEqual(create_page.status_code, 200)

        create_resp = self.client.post(
            reverse('teacher_create'),
            {
                'first_name': 'Elena',
                'last_name': 'Reyes',
                'email': 'elena@jafr.edu.ph',
                'department': 'BSED-SCI',
                'contact_number': '09179998888',
            },
        )
        self.assertRedirects(create_resp, reverse('teacher_list'))
        created = Teacher.objects.get(email='elena@jafr.edu.ph')
        self.assertTrue(created.teacher_id.startswith('TC-'))

        filtered = self.client.get(reverse('teacher_list') + '?department=BSED-SCI')
        self.assertContains(filtered, created.teacher_id)
        self.assertNotContains(filtered, self.teacher.teacher_id)

        self.client.post(reverse('teacher_delete', kwargs={'pk': created.pk}))
        self.assertFalse(Teacher.objects.filter(pk=created.pk).exists())
