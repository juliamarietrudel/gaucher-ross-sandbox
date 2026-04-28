from gaucher_ross_avocats.config.base import *  # noqa


ALLOWED_HOSTS = ['gaucher-ross.com', 'www.gaucher-ross.com']

ENV_NAME = 'prod'

DEBUG = False

ADMIN_BASE_PATH = 'admin907285/'

# Logging

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}
