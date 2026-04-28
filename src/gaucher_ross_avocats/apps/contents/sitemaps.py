from django.contrib import sitemaps
from django.urls import reverse

from .models import TeamMember


class StaticViewSitemap(sitemaps.Sitemap):
    priority = 0.1
    changefreq = 'daily'
    i18n = True

    def items(self):
        return ['index']

    def location(self, item):
        return reverse(item)


class TeamSitemap(sitemaps.Sitemap):
    changefreq = 'never'
    priority = 1
    i18n = True

    def items(self):
        return TeamMember.objects.filter(active=True).order_by('order',)

    def lastmod(self, obj):
        return obj.updated_at


class OthersViewSitemap(sitemaps.Sitemap):
    priority = 5
    changefreq = 'never'
    i18n = True

    def items(self):
        return ['privacy-policy']

    def location(self, item):
        return reverse(item)
