from django.shortcuts import render

from django.views.generic import ListView
from django.views.generic import DetailView
from .models import Article

class BlogIndexView(ListView):
    model = Article
    template_name = 'blog/index.html'
    context_object_name = 'articles'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["minimal_header"] = True
        return context

    def get_queryset(self):
        return Article.objects.filter(active=True).order_by('-published_at')

class BlogDetailView(DetailView):
    model = Article
    template_name = 'blog/detail.html'
    context_object_name = 'article'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["minimal_header"] = True
        return context
