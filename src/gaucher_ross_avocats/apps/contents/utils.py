from django.core.exceptions import FieldDoesNotExist
import phonenumbers


def get_verbose(instance, attribute):
    try:
        verbose = instance._meta.get_field(attribute).verbose_name
    except FieldDoesNotExist:
        verbose = getattr(instance, attribute).short_description
    return verbose


def get_field(instance, field):
    field_path = field.split('__')
    attr = instance
    for elem in field_path:
        try:
            attr = getattr(attr, elem)
        except AttributeError:
            return None
    return attr


def validate_phone(value):
    try:
        return phonenumbers.is_valid_number(phonenumbers.parse(value, 'CA'))
    except:
        return False
