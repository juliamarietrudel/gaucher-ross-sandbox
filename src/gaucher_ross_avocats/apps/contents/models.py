from fractions import Fraction
from math import isclose
import smtplib

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.core.mail import EmailMessage
from django.db import models
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.html import escape
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _

from .utils import validate_phone


# Image validators


def validate_image(image, max_size, ratio):
    RATIO_TOLERANCE = 0.01
    if image.size > max_size:
        raise ValidationError(_('Image size must not exceed {}mb.').format(max_size / 1024 / 1024))
    elif not isclose(ratio, image.width / image.height, abs_tol=RATIO_TOLERANCE):
        raise ValidationError(_('Image must have an aspect ratio of {}.').format(Fraction(str(ratio))))


def validate_carousel_image(image):
    RATIO = 0.5  # 1/2 ratio (w/h)
    MAX_SIZE = 524288  # 500kb
    validate_image(image, MAX_SIZE, RATIO)

def validate_presentation_image(image):
    RATIO = 0.9  # 9/10 ratio (w/h)
    MAX_SIZE = 524288  # 500kb
    validate_image(image, MAX_SIZE, RATIO)

def validate_social_logo(image):
    RATIO = 1  # 1/1
    MAX_SIZE = 524288  # 500kb
    validate_image(image, MAX_SIZE, RATIO)


class TimeStampModel(models.Model):
    created_at = models.DateTimeField(_('Creation'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Modification'), auto_now=True)

    class Meta:
        abstract = True


class TeamMember(TimeStampModel):
    active = models.BooleanField(_('Active'), default=True)
    title = models.CharField(_('Title'), max_length=50, blank=True, null=True)
    profession = models.CharField(_('Profession'), max_length=200, blank=True, null=True)
    firstname = models.CharField(_('First name'), max_length=100)
    lastname = models.CharField(_('Last name'), max_length=100)
    email = models.CharField(_('Email address'), max_length=100)
    phone = models.CharField(_('Phone'), validators=[validate_phone], max_length=100)
    phone_extension = models.CharField(_('Extension'), max_length=50, blank=True)
    linkedin = models.URLField(_('LinkedIn page'), blank=True)
    facebook = models.URLField(_('Facebook page'), blank=True)
    presentation_fr = models.TextField(_('Presentation (french)'))
    presentation_en = models.TextField(_('Presentation (english)'))
    order = models.IntegerField(_('Display order'), null=True, blank=True)

    carousel_image = models.ImageField(_('Carousel image'), validators=[validate_carousel_image])
    presentation_image = models.ImageField(_('Presentation image'), validators=[validate_presentation_image])

    slug = models.SlugField(_('Slug'), max_length=50, unique=True)

    def get_email_signature_html(self):
        return mark_safe(
            f'<iframe src="{reverse("mail-signature", args=[self.pk])}" width="500" height="200" style="border:none;">'
            '</iframe>'
        )
    get_email_signature_html.short_description = _('Email signature preview')

    def get_email_signature_html_code(self, request=None):
        context = {'member': self, 'request': request}
        rendered = render_to_string('mail_signature.html', context=context)
        return escape(rendered)
    get_email_signature_html_code.short_description = _('Email signature code')

    def carousel_image_thumbnail(self):
        if self.carousel_image and not isinstance(self.carousel_image.file, InMemoryUploadedFile):
            return mark_safe(
                f'<a href="{self.carousel_image.url}"><img width="200" src="{self.carousel_image.url}"/></a>'
            )
        return ''
    carousel_image_thumbnail.short_description = _('Thumbnail')

    def presentation_image_thumbnail(self):
        if self.presentation_image and not isinstance(self.presentation_image.file, InMemoryUploadedFile):
            return mark_safe(
                f'<a href="{self.presentation_image.url}"><img width="200" src="{self.presentation_image.url}"/></a>'
            )
        return ''
    presentation_image_thumbnail.short_description = _('Thumbnail')

    def get_absolute_url(self):
        return reverse('team', args=[self.slug])

    def __str__(self):
        fields = [self.firstname, self.lastname]
        fields = [self.title] + fields if self.title else fields
        return ' '.join(fields)

    class Meta:
        verbose_name = _('Team member')
        verbose_name_plural = _('Team members')


class Contact(TimeStampModel):
    name = models.CharField(_('Name'), max_length=200)
    email = models.EmailField(_('Email address'), blank=True, null=True)
    phone = models.CharField(_('Phone'), validators=[validate_phone], max_length=200, blank=True, null=True)
    message = models.TextField(_('Message'))

    date = models.DateTimeField(_('Reception date'), auto_now=False, auto_now_add=True)
    not_spam = models.BooleanField(_('Not spam'), default=True)

    def send_mail(self, force_send=False):
        to_address = settings.CONTACT_FORM_TO

        if force_send or self.not_spam:
            message = "\n".join([
                '{}: {}'.format(Contact._meta.get_field(f).verbose_name, getattr(self, f))
                for f in ['name', 'email', 'phone', 'message'] if getattr(self, f, None)
            ])

            try:
                email = EmailMessage(
                    _('[info] New message from Gaucher-Ross Website'),
                    _("Hi, a new message has been sent from Gaucher-Ross Website.\n\n{}").format(message),
                    settings.EMAIL_FROM,
                    to_address,
                    [],
                )
                if self.email:
                    email.reply_to = [self.email]
                email.send()
            except smtplib.SMTPException:
                return False
        return True

    def __str__(self):
        return f'{self.name} - {self.date}'

    class Meta:
        verbose_name = _('Contact form entry')
        verbose_name_plural = _(' Contact form entries')


class Expertise(TimeStampModel):
    active = models.BooleanField(_('Active'), default=True)
    order = models.PositiveIntegerField(_('Display order'), null=True, blank=True)
    language = models.CharField(_('Language'), max_length=2, choices=settings.LANGUAGES)
    title = models.CharField(_('Title'), max_length=40)
    description = models.TextField(_('Description'), max_length=170)
    link_url = models.URLField("Link to blog article", max_length=500, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Area of practice')
        verbose_name_plural = _('Areas of practice')


class SocialLink(TimeStampModel):
    active = models.BooleanField(_('Active'), default=True)
    order = models.PositiveIntegerField(_('Display order'), null=True, blank=True)
    name = models.CharField(_('Name'), max_length=40)
    logo = models.ImageField(_('Logo light'), validators=[validate_social_logo])
    logo_dark = models.ImageField(_('Logo dark'), validators=[validate_social_logo])
    link_url = models.URLField(_('Link to social page'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Social media link')
        verbose_name_plural = _('Social media links')
