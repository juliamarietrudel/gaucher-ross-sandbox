from django.core.exceptions import ValidationError
from django.core.validators import EmailValidator
from django.forms import fields, ModelForm
from django.template.defaultfilters import slugify
from django.utils.translation import gettext_lazy as _
from tinymce.widgets import TinyMCE

from .models import Contact, TeamMember
from .utils import validate_phone


class TeamMemberAdminForm(ModelForm):
    slug = fields.SlugField(
        required=False, help_text=_('Auto-generates in the form `title-firstname-lastname` if left empty')
    )

    def clean_slug(self):
        slug = self.cleaned_data.get('slug')
        if not slug:
            title = self.cleaned_data.get('title')
            firstname = self.cleaned_data.get('firstname')
            lastname = self.cleaned_data.get('lastname')
            if firstname and lastname:
                slug = slugify(list(filter(None, [title, firstname, lastname])))
        return slug

    def clean_phone(self):
        phone = self.data.get('phone')
        if phone and not validate_phone(phone):
            raise ValidationError(_('The provided phone number is not valid. Example : 418-123-1234, ext 123'))
        return phone

    class Meta:
        model = TeamMember
        fields = (
            'active', 'firstname', 'lastname', 'title', 'profession', 'email', 'phone', 'phone_extension', 'linkedin',
            'facebook', 'presentation_fr', 'presentation_en', 'order', 'carousel_image', 'presentation_image', 'slug',
        )
        widgets = {
            'presentation_fr': TinyMCE(mce_attrs={'height': '20em', 'width': '100%'}),
            'presentation_en': TinyMCE(mce_attrs={'height': '20em', 'width': '100%'})
        }


class ContactForm(ModelForm):
    email = fields.EmailField(validators=[EmailValidator(message=_('The provided email address is not valid.'))])

    def clean_phone(self):
        phone = self.data.get('phone')
        if phone and not validate_phone(phone):
            raise ValidationError(_('The provided phone number is not valid. Example : 418-123-1234, ext 123'))
        return phone

    def clean(self):
        email = self.data.get('email')
        phone = self.data.get('phone')

        if not email and not phone:
            self.errors['email'] = [_('This field is required if you do not provide your phone number.')]
            self.errors['phone'] = [_('This field is required if you do not provide your email address.')]

    class Meta:
        model = Contact
        fields = (
            'name', 'email', 'phone', 'message', 'not_spam'
        )
