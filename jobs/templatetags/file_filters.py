from django import template

register = template.Library()

@register.filter
def endswith(value, arg):
    """Check if a string ends with the specified value"""
    if not value:
        return False
    return str(value).lower().endswith(arg.lower()) 