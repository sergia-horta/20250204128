from django import forms

from .models import ContactMessage, Education, Experience, Profile, Project, Skill


class BootstrapMixin:
    """Tau class Bootstrap ba kampu hotu-hotu."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            w = field.widget
            if isinstance(w, forms.CheckboxInput):
                w.attrs["class"] = "form-check-input"
            elif isinstance(w, (forms.Select, forms.SelectMultiple)):
                w.attrs["class"] = "form-select"
            elif isinstance(w, forms.ClearableFileInput):
                w.attrs["class"] = "form-control"
            else:
                w.attrs["class"] = "form-control"


class ContactForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        labels = {"name": "Ita-nia naran", "email": "Email", "subject": "Assuntu", "message": "Mensajen"}
        widgets = {"message": forms.Textarea(attrs={"rows": 5})}


class ProfileForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Profile
        fields = "__all__"
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "biography": forms.Textarea(attrs={"rows": 4}),
            "about_description": forms.Textarea(attrs={"rows": 4}),
        }


class EducationForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Education
        fields = "__all__"


class SkillForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Skill
        fields = "__all__"
        widgets = {"level": forms.NumberInput(attrs={"min": 0, "max": 100})}


class ProjectForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Project
        fields = ["title", "description", "image", "technologies", "link"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class ExperienceForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Experience
        fields = "__all__"
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "end_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "description": forms.Textarea(attrs={"rows": 4}),
        }
