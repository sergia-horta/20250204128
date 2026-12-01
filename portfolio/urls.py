from django.contrib.auth import views as auth_views
from django.urls import path

from . import views as v

app_name = "portfolio"


def crud_paths(key, List, Create, Update, Delete):
    return [
        path(f"dashboard/{key}/", List.as_view(), name=f"{key}_list"),
        path(f"dashboard/{key}/add/", Create.as_view(), name=f"{key}_add"),
        path(f"dashboard/{key}/<int:pk>/edit/", Update.as_view(), name=f"{key}_edit"),
        path(f"dashboard/{key}/<int:pk>/delete/", Delete.as_view(), name=f"{key}_delete"),
    ]


urlpatterns = [
    path("", v.home, name="home"),
    # autentikasaun
    path(
        "dashboard/login/",
        auth_views.LoginView.as_view(template_name="dashboard/login.html"),
        name="login",
    ),
    path("dashboard/logout/", auth_views.LogoutView.as_view(), name="logout"),
    # dashboard
    path("dashboard/", v.dashboard, name="dashboard"),
    path("dashboard/profile/", v.profile_edit, name="profile_edit"),
    *crud_paths("education", v.EducationList, v.EducationCreate, v.EducationUpdate, v.EducationDelete),
    *crud_paths("skill", v.SkillList, v.SkillCreate, v.SkillUpdate, v.SkillDelete),
    *crud_paths("project", v.ProjectList, v.ProjectCreate, v.ProjectUpdate, v.ProjectDelete),
    *crud_paths("experience", v.ExperienceList, v.ExperienceCreate, v.ExperienceUpdate, v.ExperienceDelete),
    # mensajen visitante
    path("dashboard/messages/", v.MessageList.as_view(), name="message_list"),
    path("dashboard/messages/<int:pk>/", v.message_detail, name="message_detail"),
    path("dashboard/messages/<int:pk>/toggle/", v.message_toggle, name="message_toggle"),
    path("dashboard/messages/<int:pk>/delete/", v.MessageDelete.as_view(), name="message_delete"),
]
