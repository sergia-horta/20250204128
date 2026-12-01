from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Profile(models.Model):
    full_name = models.CharField("Naran kompletu", max_length=120)
    title = models.CharField("Títulu / Profisaun", max_length=120)
    photo = models.ImageField("Fotografia perfil", upload_to="profile/", blank=True)
    short_intro = models.CharField("Introdusaun badak", max_length=255)
    biography = models.TextField("Biografia", blank=True)
    birth_date = models.DateField("Data moris (opsionál)", null=True, blank=True)
    birth_place = models.CharField("Fatin moris", max_length=120, blank=True)
    email = models.EmailField("Email")
    phone = models.CharField("Telefone", max_length=40, blank=True)
    about_description = models.TextField("Deskrisaun kona-ba an rasik", blank=True)
    github = models.URLField("GitHub", blank=True)
    linkedin = models.URLField("LinkedIn", blank=True)
    facebook = models.URLField("Facebook", blank=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Education(models.Model):
    LEVELS = [
        ("Ensino Sekundáriu", "Ensino Sekundáriu"),
        ("Diploma (D3)", "Diploma (D3)"),
        ("Licenciatura (S1)", "Licenciatura (S1)"),
        ("Mestrado (S2)", "Mestrado (S2)"),
        ("Kursu / Sertifikadu", "Kursu / Sertifikadu"),
    ]
    institution = models.CharField("Naran instituisaun", max_length=150)
    level = models.CharField("Nivel edukasaun", max_length=40, choices=LEVELS)
    field_of_study = models.CharField("Área estudu", max_length=150, blank=True)
    start_year = models.PositiveSmallIntegerField("Tinan hahú")
    end_year = models.PositiveSmallIntegerField(
        "Tinan remata", null=True, blank=True, help_text="Husik mamuk se seidauk remata."
    )

    class Meta:
        ordering = ["-start_year"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.institution} ({self.level})"


class Skill(models.Model):
    CATEGORIES = [
        ("Backend", "Backend"),
        ("Frontend", "Frontend"),
        ("Database", "Database"),
        ("Tools", "Tools"),
        ("Other", "Seluk"),
    ]
    name = models.CharField("Naran abilidade", max_length=60)
    category = models.CharField("Kategoria", max_length=20, choices=CATEGORIES, default="Other")
    level = models.PositiveSmallIntegerField(
        "Nivel (0–100%)",
        default=50,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        ordering = ["category", "-level", "name"]

    def __str__(self):
        return f"{self.name} ({self.level}%)"


class Project(models.Model):
    title = models.CharField("Naran projetu", max_length=150)
    description = models.TextField("Deskrisaun projetu")
    image = models.ImageField("Fotografia projetu", upload_to="projects/", blank=True)
    technologies = models.CharField(
        "Teknolojia ne'ebé uza", max_length=255, help_text="Hatuur ho vírgula: Python, Django, MySQL"
    )
    link = models.URLField("Link projetu", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]


class Experience(models.Model):
    institution = models.CharField("Instituisaun / Empresa", max_length=150)
    position = models.CharField("Kargu servisu", max_length=120)
    start_date = models.DateField("Data hahú")
    end_date = models.DateField("Data remata", null=True, blank=True, help_text="Husik mamuk se seidauk remata.")
    description = models.TextField("Deskrisaun esperiénsia", blank=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.position} · {self.institution}"


class ContactMessage(models.Model):
    name = models.CharField("Naran", max_length=120)
    email = models.EmailField("Email")
    subject = models.CharField("Assuntu", max_length=200)
    message = models.TextField("Mensajen")
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField("Lee ona", default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
