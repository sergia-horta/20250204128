from .models import ContactMessage, Profile


def site_profile(request):
    ctx = {"site_profile": Profile.objects.first()}
    user = getattr(request, "user", None)
    if user is not None and user.is_authenticated and user.is_staff:
        ctx["unread_count"] = ContactMessage.objects.filter(is_read=False).count()
    return ctx
