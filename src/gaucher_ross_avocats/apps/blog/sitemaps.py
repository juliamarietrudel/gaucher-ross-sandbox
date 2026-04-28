from django.contrib import sitemaps
from django.urls import reverse
from .models import Article

class BlogSitemap(sitemaps.Sitemap):
    changefreq = 'weekly'
    priority = 0.7
    i18n = True

    def items(self):
        return Article.objects.filter(active=True)

    def lastmod(self, obj):
        return obj.published_at

    def location(self, obj):
        return reverse('blog-detail', kwargs={'slug': obj.slug})
