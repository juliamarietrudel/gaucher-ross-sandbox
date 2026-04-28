from django import template
from django.conf import settings
from gaucher_ross_avocats.apps.contents.constants import SITE_CONTENTS
import phonenumbers

register = template.Library()

# settings value


@register.simple_tag
def settings_value(name):
    return getattr(settings, name, '')


@register.simple_tag
def get_site_contents():
    return SITE_CONTENTS


@register.filter
def format_phone(phone):
    try:
        return phonenumbers.format_number(
            phonenumbers.parse(phone, 'CA'), phonenumbers.PhoneNumberFormat.NATIONAL
        ).replace('(', '').replace(')', '')
    except:
        return phone
