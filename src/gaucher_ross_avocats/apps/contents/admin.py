from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .forms import TeamMemberAdminForm
from .models import Contact, Expertise, SocialLink, TeamMember


@admin.action(description=_('Force send by email'))
def force_send_contact_mail(modeladmin, request, queryset):
    for contact in queryset.all():
        contact.send_mail(force_send=True)


# Team members
@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    form = TeamMemberAdminForm
    list_display = ('lastname', 'firstname', 'email', 'phone', 'phone_extension', 'slug', 'order', 'active')
    list_display_links = ('lastname', 'firstname')
    list_filter = ('active',)
    ordering = ('-active', 'order', 'lastname', 'firstname')
    readonly_fields = (
        'get_email_signature_html', 'get_email_signature_html_code', 'carousel_image_thumbnail',
        'presentation_image_thumbnail'
    )
    fieldsets = [
        (
            None,
            {
                'fields': [
                    'active', 'title', 'profession', 'firstname', 'lastname',
                    ('carousel_image', 'carousel_image_thumbnail'),
                    ('presentation_image', 'presentation_image_thumbnail'),
                    'presentation_fr', 'presentation_en',
                ]
            },
        ),
        (
            _('Contact infos'),
            {
                'fields': ['email', 'phone', 'phone_extension', 'linkedin', 'facebook']
            },
        ),
        (
            _('Others'),
            {
                'fields': ['order', 'slug']
            }
        ),
        (
            _('Email signature'),
            {
                'classes': ['collapse'],
                'fields': ['get_email_signature_html', 'get_email_signature_html_code']
            }
        ),
    ]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        self.request = request
        return qs

    def get_email_signature_html_code(self, obj):
        return obj.get_email_signature_html_code(self.request)
    get_email_signature_html_code.short_description = _('Email signature code')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'date', 'not_spam')
    ordering = ('-date',)
    readonly_fields = (
        'name', 'email', 'phone', 'message', 'date', 'not_spam'
    )
    actions = [force_send_contact_mail]


@admin.register(Expertise)
class ExpertiseAdmin(admin.ModelAdmin):
    list_display = ('title', 'language', 'order', 'active')
    ordering = ('-active', 'language', 'order', 'title')
    list_filter = ('active', 'language')


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'link_url', 'order', 'active')
    ordering = ('-active', 'order', 'name')
    list_filter = ('active', 'name')
