from gaucher_ross_avocats.config.base import *  # noqa


ALLOWED_HOSTS = ['localhost', '127.0.0.1']

INSTALLED_APPS += [
    'django_extensions',
]

ENV_NAME = 'local'

DEBUG = True
THUMBNAIL_DEBUG = True

ADMINS = [('Your Name', 'youremail@examplecom'), ]
