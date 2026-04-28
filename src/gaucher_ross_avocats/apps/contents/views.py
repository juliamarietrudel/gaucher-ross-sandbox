from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.clickjacking import xframe_options_sameorigin
from django.views.generic import DetailView, TemplateView, View

from .forms import ContactForm
from .models import Expertise, SocialLink, TeamMember


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)

        context['team_members'] = TeamMember.objects.filter(active=True).order_by('order')
        context['expertises'] = Expertise.objects.filter(
            active=True, language=self.request.LANGUAGE_CODE,
        ).order_by('order')
        context['social_links'] = SocialLink.objects.filter(active=True).order_by('order')
        return context


class TeamView(TemplateView):
    template_name = 'team.html'

    def get_context_data(self, slug=None, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)

        members = list(TeamMember.objects.filter(active=True).order_by('order'))
        context['team_members'] = members
        context['social_links'] = SocialLink.objects.filter(active=True).order_by('order')
        if slug:
            selected_member = get_object_or_404(TeamMember, slug=slug, active=True)
            context['selected_index'] = members.index(selected_member)
        return context


class PrivacyPolicyView(TemplateView):
    template_name = 'privacy_policy.html'

    def get_context_data(self, slug=None, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context['social_links'] = SocialLink.objects.filter(active=True).order_by('order')
        return context

class ContactView(TemplateView):
    template_name = 'contact.html'

    def get_context_data(self, slug=None, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context['social_links'] = SocialLink.objects.filter(active=True).order_by('order')
        return context

    def post(self, request, *args, **kwargs):
        data = dict(request.POST)
        for key, value in data.items():
            data[key] = value[0]

        # Honeypot and time to fill the form
        data['not_spam'] = not data.pop('terms', False)
        time = data.get('time')
        if not time or int(time) < 5000:
            data['not_spam'] = False

        contact_form = ContactForm(data)

        if not contact_form.is_valid():
            return JsonResponse(contact_form.errors, status=400)
        instance = contact_form.save()

        if not instance.send_mail():
            return HttpResponse(status_code=503)
        return HttpResponse(status=200)


class MailSignatureView(DetailView):
    model = TeamMember
    template_name = 'mail_signature_page.html'
    context_object_name = 'member'

    @method_decorator(xframe_options_sameorigin)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)


class SocialView(TemplateView):
    template_name = 'social.html'

    def get_context_data(self, slug=None, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context['social_links'] = SocialLink.objects.filter(active=True).order_by('order')
        return context
