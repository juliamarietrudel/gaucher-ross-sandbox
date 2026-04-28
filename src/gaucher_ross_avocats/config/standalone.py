import os
from pathlib import Path


WORKTREE_DIR = Path(__file__).resolve().parents[3]

# Satisfy base settings without relying on Docker-specific environment files.
os.environ.setdefault('SECRET_KEY', 'local-only-insecure-secret-key')
os.environ.setdefault('DATABASE_NAME', 'unused-in-standalone-mode')
os.environ.setdefault('DATABASE_USER', 'unused-in-standalone-mode')
os.environ.setdefault('DATABASE_PASSWORD', 'unused-in-standalone-mode')
os.environ.setdefault('DATABASE_HOST', 'localhost')
os.environ.setdefault('DATABASE_PORT', '5432')

from gaucher_ross_avocats.config.base import *  # noqa


ALLOWED_HOSTS = ['127.0.0.1', 'localhost']
ENV_NAME = 'standalone'
DEBUG = True
THUMBNAIL_DEBUG = True

INSTALLED_APPS += [
    'django_extensions',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': WORKTREE_DIR / 'local.sqlite3',
    }
}

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
EMAIL_HOST = 'localhost'
EMAIL_PORT = 1025
EMAIL_FROM = 'local@gaucher-ross.test'
CONTACT_FORM_TO = ['local@gaucher-ross.test']

STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'
STATIC_ROOT = WORKTREE_DIR / 'static'
MEDIA_ROOT = WORKTREE_DIR / 'uploads'

STATICFILES_DIRS = [
    entry for entry in STATICFILES_DIRS
    if (isinstance(entry, tuple) and Path(entry[1]).exists())
    or (not isinstance(entry, tuple) and Path(entry).exists())
]
