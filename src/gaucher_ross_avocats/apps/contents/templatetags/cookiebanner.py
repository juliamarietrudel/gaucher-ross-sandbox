from urllib.parse import unquote

from django import template

register = template.Library()


# --- COPYRIGHTS NOTICE ---
# Original code by sinnwerkstatt
# Source: https://github.com/sinnwerkstatt/django-cookiebanner
# License: GPLv3


@register.simple_tag(takes_context=True)
def cookie_accepted(context, cookie_group):
    allowed_cookies = context['request'].COOKIES.get('cookiebanner')
    if not allowed_cookies:
        return False
    return cookie_group in unquote(allowed_cookies).split(',')
