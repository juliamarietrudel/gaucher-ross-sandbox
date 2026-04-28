"""URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.utils.translation import gettext_lazy as _
from django.views.generic.base import TemplateView
from django.views.generic.base import RedirectView
from django.views.i18n import JavaScriptCatalog
from gaucher_ross_avocats.apps.blog.sitemaps import BlogSitemap
from gaucher_ross_avocats.apps.contents import views as contents_views
from gaucher_ross_avocats.apps.contents.sitemaps import OthersViewSitemap, StaticViewSitemap, TeamSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'team': TeamSitemap,
    'others': OthersViewSitemap,
    'blog': BlogSitemap,
}

urlpatterns = [
    path('', RedirectView.as_view(url='/fr/', permanent=True)),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type="text/plain")),
    path("i18n/", include("django.conf.urls.i18n")),
    path('tinymce/', include('tinymce.urls')),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

urlpatterns += i18n_patterns(
    path('', contents_views.IndexView.as_view(), name='index'),
    path(_('team/'), contents_views.TeamView.as_view(), name='team'),
    path(_('team/<slug:slug>'), contents_views.TeamView.as_view(), name='team'),
    path(_('blog/'), include('gaucher_ross_avocats.apps.blog.urls')),
    path('social/', contents_views.SocialView.as_view()),
    path('contact/', contents_views.ContactView.as_view(), name='contact'),
    path(_('privacy-policy/'), contents_views.PrivacyPolicyView.as_view(), name='privacy-policy'),
    path('mail-signature/<pk>', login_required(contents_views.MailSignatureView.as_view()), name='mail-signature'),
    path(settings.ADMIN_BASE_PATH, admin.site.urls),
    path('jsi18n/', JavaScriptCatalog.as_view(), name='javascript-catalog'),
) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    from django.views.defaults import page_not_found, server_error  # noqa

    urlpatterns += i18n_patterns(
        path('404', lambda r: page_not_found(r, None)),
        path('500', lambda r: server_error(r)),
    )
