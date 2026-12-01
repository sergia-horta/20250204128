from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Education, Profile, Skill


class PublicTests(TestCase):
    def test_home_loads_without_profile(self):
        self.assertEqual(self.client.get(reverse("portfolio:home")).status_code, 200)

    def test_contact_form_saves_message(self):
        r = self.client.post(reverse("portfolio:home"), {
            "name": "Maria", "email": "m@x.com", "subject": "Ola", "message": "Bondia"})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_form_invalid(self):
        r = self.client.post(reverse("portfolio:home"), {"name": "", "email": "bad"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)


class DashboardTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_user("adm", password="pw12345!x", is_staff=True)
        self.visitor = User.objects.create_user("vis", password="pw12345!x")

    def test_dashboard_requires_login(self):
        r = self.client.get(reverse("portfolio:dashboard"))
        self.assertEqual(r.status_code, 302)
        self.assertIn(reverse("portfolio:login"), r.url)

    def test_non_staff_blocked(self):
        self.client.login(username="vis", password="pw12345!x")
        self.assertEqual(self.client.get(reverse("portfolio:education_list")).status_code, 302)

    def test_education_crud(self):
        self.client.login(username="adm", password="pw12345!x")
        r = self.client.post(reverse("portfolio:education_add"), {
            "institution": "UNTL", "level": "Licenciatura (S1)", "field_of_study": "Informatika",
            "start_year": 2023})
        self.assertEqual(r.status_code, 302)
        e = Education.objects.get()
        self.assertEqual(self.client.get(reverse("portfolio:education_list")).status_code, 200)
        self.client.post(reverse("portfolio:education_edit", args=[e.pk]), {
            "institution": "UNTL 2", "level": "Licenciatura (S1)", "start_year": 2023})
        e.refresh_from_db()
        self.assertEqual(e.institution, "UNTL 2")
        self.client.post(reverse("portfolio:education_delete", args=[e.pk]))
        self.assertEqual(Education.objects.count(), 0)

    def test_skill_and_profile(self):
        self.client.login(username="adm", password="pw12345!x")
        self.client.post(reverse("portfolio:skill_add"), {"name": "Python", "category": "Backend", "level": 80})
        self.assertEqual(Skill.objects.count(), 1)
        self.client.post(reverse("portfolio:profile_edit"), {
            "full_name": "A B", "title": "Dev", "short_intro": "Hi", "email": "a@b.com"})
        self.assertEqual(Profile.objects.count(), 1)

    def test_message_read_flow(self):
        m = ContactMessage.objects.create(name="X", email="x@x.com", subject="S", message="M")
        self.client.login(username="adm", password="pw12345!x")
        self.client.get(reverse("portfolio:message_detail", args=[m.pk]))
        m.refresh_from_db()
        self.assertTrue(m.is_read)
