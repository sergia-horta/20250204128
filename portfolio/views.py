from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import (
    ContactForm,
    EducationForm,
    ExperienceForm,
    ProfileForm,
    ProjectForm,
    SkillForm,
)
from .models import ContactMessage, Education, Experience, Profile, Project, Skill


# ------------------------------------------------------------------ Public
def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Mensajen haruka ona. Obrigadu!")
            return redirect(reverse("portfolio:home") + "#contact")
        messages.error(request, "Mensajen la haruka. Hare fali kampu ne'ebé sala.")
    else:
        form = ContactForm()

    skills = Skill.objects.all()
    skill_groups = {}
    for s in skills:
        skill_groups.setdefault(s.get_category_display(), []).append(s)

    context = {
        "profile": Profile.objects.first(),
        "educations": Education.objects.all(),
        "skill_groups": skill_groups,
        "projects": Project.objects.all(),
        "experiences": Experience.objects.all(),
        "form": form,
    }
    return render(request, "portfolio/home.html", context)


# --------------------------------------------------------------- Dashboard
class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Admin de'it (is_staff) mak bele tama dashboard."""

    login_url = reverse_lazy("portfolio:login")

    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(self.request, "Konta ida-ne'e la iha asesu ba dashboard.")
            return redirect("portfolio:login")
        return super().handle_no_permission()


def staff_required(view):
    """Decorator ba function view."""
    from functools import wraps

    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect(f"{reverse('portfolio:login')}?next={request.path}")
        if not request.user.is_staff:
            messages.error(request, "Konta ida-ne'e la iha asesu ba dashboard.")
            return redirect("portfolio:login")
        return view(request, *args, **kwargs)

    return wrapper


@staff_required
def dashboard(request):
    context = {
        "counts": [
            ("Edukasaun", Education.objects.count(), "portfolio:education_list"),
            ("Skills", Skill.objects.count(), "portfolio:skill_list"),
            ("Projetu", Project.objects.count(), "portfolio:project_list"),
            ("Esperiénsia", Experience.objects.count(), "portfolio:experience_list"),
            ("Mensajen", ContactMessage.objects.count(), "portfolio:message_list"),
        ],
        "latest_messages": ContactMessage.objects.all()[:5],
        "profile": Profile.objects.first(),
        "active": "dashboard",
    }
    return render(request, "dashboard/index.html", context)


@staff_required
def profile_edit(request):
    profile = Profile.objects.first()
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil salva ona.")
            return redirect("portfolio:profile_edit")
    else:
        form = ProfileForm(instance=profile)
    return render(
        request,
        "dashboard/form.html",
        {"form": form, "title": "Perfil pessoál", "active": "profile", "multipart": True,
         "back_url": reverse("portfolio:dashboard")},
    )


def make_crud(model, form_class, key, label, columns):
    """Kria view List/Create/Update/Delete ba modelu ida (halo CRUD lalais)."""
    list_url = reverse_lazy(f"portfolio:{key}_list")

    class Base(StaffRequiredMixin):
        def get_context_data(self, **kwargs):
            ctx = super().get_context_data(**kwargs)
            ctx.update(active=key, label=label, key=key, back_url=list_url)
            return ctx

    class List(Base, ListView):
        template_name = "dashboard/list.html"
        context_object_name = "items"

        def get_queryset(self):
            qs = model.objects.all()
            q = self.request.GET.get("q", "").strip()
            if q:
                from django.db.models import Q

                text_fields = [
                    f.name for f in model._meta.fields
                    if f.get_internal_type() in ("CharField", "TextField")
                ]
                cond = Q()
                for name in text_fields:
                    cond |= Q(**{f"{name}__icontains": q})
                qs = qs.filter(cond)
            return qs

        def get_context_data(self, **kwargs):
            ctx = super().get_context_data(**kwargs)
            ctx["columns"] = columns
            ctx["q"] = self.request.GET.get("q", "")
            return ctx

    class Create(Base, CreateView):
        template_name = "dashboard/form.html"
        form_class = None
        success_url = list_url

        def get_form_class(self):
            return form_class

        def get_context_data(self, **kwargs):
            ctx = super().get_context_data(**kwargs)
            ctx["title"] = f"Adisiona {label.lower()}"
            ctx["multipart"] = True
            return ctx

        def form_valid(self, form):
            messages.success(self.request, f"{label} adisiona ona.")
            return super().form_valid(form)

    class Update(Base, UpdateView):
        template_name = "dashboard/form.html"
        success_url = list_url

        def get_form_class(self):
            return form_class

        def get_queryset(self):
            return model.objects.all()

        def get_context_data(self, **kwargs):
            ctx = super().get_context_data(**kwargs)
            ctx["title"] = f"Edita {label.lower()}"
            ctx["multipart"] = True
            return ctx

        def form_valid(self, form):
            messages.success(self.request, f"{label} atualiza ona.")
            return super().form_valid(form)

    class Delete(Base, DeleteView):
        template_name = "dashboard/confirm_delete.html"
        success_url = list_url

        def get_queryset(self):
            return model.objects.all()

        def form_valid(self, form):
            messages.success(self.request, f"{label} hamoos ona.")
            return super().form_valid(form)

    return List, Create, Update, Delete


EducationList, EducationCreate, EducationUpdate, EducationDelete = make_crud(
    Education, EducationForm, "education", "Edukasaun",
    [("Instituisaun", "institution"), ("Nivel", "level"), ("Área", "field_of_study"),
     ("Hahú", "start_year"), ("Remata", "end_year")],
)
SkillList, SkillCreate, SkillUpdate, SkillDelete = make_crud(
    Skill, SkillForm, "skill", "Skill",
    [("Naran", "name"), ("Kategoria", "category"), ("Nivel (%)", "level")],
)
ProjectList, ProjectCreate, ProjectUpdate, ProjectDelete = make_crud(
    Project, ProjectForm, "project", "Projetu",
    [("Naran", "title"), ("Teknolojia", "technologies"), ("Link", "link"), ("Kria iha", "created_at")],
)
ExperienceList, ExperienceCreate, ExperienceUpdate, ExperienceDelete = make_crud(
    Experience, ExperienceForm, "experience", "Esperiénsia",
    [("Kargu", "position"), ("Instituisaun", "institution"), ("Hahú", "start_date"), ("Remata", "end_date")],
)


# ---------------------------------------------------------------- Messages
class MessageList(StaffRequiredMixin, ListView):
    model = ContactMessage
    template_name = "dashboard/messages.html"
    context_object_name = "items"
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        flt = self.request.GET.get("filter")
        if flt == "unread":
            qs = qs.filter(is_read=False)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(active="message", filter=self.request.GET.get("filter", ""))
        return ctx


@staff_required
def message_detail(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    if not msg.is_read:
        msg.is_read = True
        msg.save(update_fields=["is_read"])
    return render(request, "dashboard/message_detail.html", {"msg": msg, "active": "message"})


@staff_required
def message_toggle(request, pk):
    if request.method == "POST":
        msg = get_object_or_404(ContactMessage, pk=pk)
        msg.is_read = not msg.is_read
        msg.save(update_fields=["is_read"])
    return redirect("portfolio:message_list")


class MessageDelete(StaffRequiredMixin, DeleteView):
    model = ContactMessage
    template_name = "dashboard/confirm_delete.html"
    success_url = reverse_lazy("portfolio:message_list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update(active="message", label="Mensajen", back_url=self.success_url)
        return ctx

    def form_valid(self, form):
        messages.success(self.request, "Mensajen hamoos ona.")
        return super().form_valid(form)
