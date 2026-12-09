from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentSystemTests(TestCase):
    def setUp(self):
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

    def test_portal_home_and_student_list(self):
        self.assertEqual(self.client.get(reverse('portal_home')).status_code, 200)
        resp = self.client.get(reverse('student_list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, '23-SC-1001')

    def test_student_crud_and_filters(self):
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
