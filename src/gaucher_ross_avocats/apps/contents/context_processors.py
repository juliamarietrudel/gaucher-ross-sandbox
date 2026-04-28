import json
from urllib.parse import urljoin

from django.conf import settings
from django.core.serializers.json import DjangoJSONEncoder
from django.utils.encoding import force_str
from django.utils.functional import Promise


class LazyEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, Promise):
            return force_str(obj)
        return super(LazyEncoder, self).default(obj)


def cookiebanner(request):
    cb_settings = settings.COOKIEBANNER
    return {
        'cb_settings': cb_settings,
        'cookiegroups_json': json.dumps(cb_settings['groups'], cls=LazyEncoder),
    }


def seo_i18n_urls(request):
    supported_languages = [code for code, _label in settings.LANGUAGES]
    path = request.path or '/'
    path_parts = path.split('/', 2)

    current_lang = None
    if len(path_parts) > 1 and path_parts[1] in supported_languages:
        current_lang = path_parts[1]

    if current_lang:
        suffix = ''
        if len(path_parts) > 2:
            suffix = '/' + path_parts[2]
        localized_paths = {
            code: f'/{code}{suffix or "/"}'
            for code in supported_languages
        }
    else:
        localized_paths = {}

    root_url = request.build_absolute_uri('/')
    canonical_url = request.build_absolute_uri(request.path)
    hreflang_urls = {
        code: request.build_absolute_uri(localized_path)
        for code, localized_path in localized_paths.items()
    }
    hreflang_urls['x-default'] = urljoin(root_url, 'fr/')

    return {
        'canonical_url': canonical_url,
        'hreflang_urls': hreflang_urls,
    }
