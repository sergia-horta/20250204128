from datetime import date

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from portfolio.models import Education, Experience, Profile, Project, Skill


class Command(BaseCommand):
    help = "Hatama dadus ezemplu (profile, edukasaun, skills, projetu) no kria admin. Troka liu dashboard."

    def add_arguments(self, parser):
        parser.add_argument("--admin-user", default="admin")
        parser.add_argument("--admin-password", default="Admin12345!")

    def handle(self, *args, **opts):
        if not Profile.objects.exists():
            Profile.objects.create(
                full_name="Ita-nia Naran Kompletu",
                title="Estudante Engenharia Informática · Web Developer",
                photo="profile/foto_perfil.jpg",
                short_intro="Ha'u dezenvolve website no aplikasaun web ho Python Django no MySQL.",
                biography="Ha'u estudante Engenharia Informática iha Universidade Nacional Timor Lorosa'e (UNTL). "
                          "Ha'u gosta aprende teknolojia foun no kria solusaun ne'ebé utuliza ba komunidade.",
                birth_place="Dili, Timor-Leste",
                email="ita@example.com",
                phone="+670 7700 0000",
                about_description="Troka testu ida-ne'e iha Dashboard > Perfil.",
            )
        if not Education.objects.exists():
            Education.objects.create(institution="Universidade Nacional Timor Lorosa'e (UNTL)",
                level="Licenciatura (S1)", field_of_study="Engenharia Informática", start_year=2023)
            Education.objects.create(institution="Eskola Sekundáriu Jerál",
                level="Ensino Sekundáriu", field_of_study="Siénsia Naturais", start_year=2020, end_year=2023)
        if not Skill.objects.exists():
            for name, cat, lvl in [
                ("Python", "Backend", 80), ("Django", "Backend", 75), ("PHP", "Backend", 60),
                ("HTML", "Frontend", 90), ("CSS", "Frontend", 80), ("JavaScript", "Frontend", 70),
                ("MySQL", "Database", 75),
            ]:
                Skill.objects.create(name=name, category=cat, level=lvl)
        if not Project.objects.exists():
            Project.objects.create(title="Website Portofóliu Pessoál",
                description="Website portofóliu ho Django, MySQL, Bootstrap 5 no dashboard admin ba jere kontéudu.",
                technologies="Python, Django, MySQL, Bootstrap")
        if not Experience.objects.exists():
            Experience.objects.create(institution="Laboratóriu Informátika UNTL", position="Asistente Laboratóriu",
                start_date=date(2025, 3, 1), description="Ajuda estudante iha pratika programasaun.")

        User = get_user_model()
        if not User.objects.filter(username=opts["admin_user"]).exists():
            User.objects.create_superuser(opts["admin_user"], "admin@example.com", opts["admin_password"])
            self.stdout.write(self.style.WARNING(
                f"Admin kria: {opts['admin_user']} / {opts['admin_password']}  (troka password!)"))
        self.stdout.write(self.style.SUCCESS("Seed remata."))
