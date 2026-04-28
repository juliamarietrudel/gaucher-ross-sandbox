import os

from gaucher_ross_avocats.config.base import *  # noqa


ENV_NAME = 'render'
DEBUG = False

RENDER_HOST = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
ALLOWED_HOSTS = [host for host in [RENDER_HOST, 'localhost', '127.0.0.1'] if host]

SECRET_KEY = os.environ.get('SECRET_KEY', SECRET_KEY)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ['DATABASE_NAME'],
        'USER': os.environ['DATABASE_USER'],
        'PASSWORD': os.environ['DATABASE_PASSWORD'],
        'HOST': os.environ['DATABASE_HOST'],
        'PORT': os.environ.get('DATABASE_PORT', '5432'),
    }
}

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True
