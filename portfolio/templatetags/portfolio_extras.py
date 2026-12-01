from django import template

register = template.Library()


@register.filter
def get_attr(obj, name):
    """Foti valór atributu husi objetu (ba tabela jenerika iha dashboard)."""
    value = getattr(obj, name, "")
    if callable(value):
        value = value()
    if value in (None, ""):
        return "—"
    if hasattr(value, "strftime"):
        return value.strftime("%d/%m/%Y %H:%M") if hasattr(value, "hour") else value.strftime("%d/%m/%Y")
    if value is True:
        return "Sim"
    if value is False:
        return "Lae"
    return value
