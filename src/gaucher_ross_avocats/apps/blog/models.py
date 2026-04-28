from django.utils.translation import gettext_lazy as _
from django.db import models

class Article(models.Model):
    CATEGORY_CHOICES = [
        ('litigation_conflict', _('Litigation and conflict resolution')),
        ('disciplinary_law', _('Disciplinary law')),
        ('administrative_law', _('Administrative law')),
        ('family_law', _('Family law')),
        ('real_estate_law', _('Real estate law')),
        ('labour_law', _('Labour law')),
        ('corporate_law', _('Corporate law')),
        ('immigration_law', _('Immigration law')),
        ('succession_law', _('Succession law')),
        ('estate_litigation', _('Estate Litigation')),
        ('other', _('Other')),
    ]
    # meta info
    meta_title_en = models.CharField(max_length=200, blank=True)
    meta_title_fr = models.CharField(max_length=200, blank=True)
    meta_description_en = models.CharField(max_length=200, blank=True)
    meta_description_fr = models.CharField(max_length=200, blank=True)

    # body info
    title_en = models.CharField(max_length=200, blank=True)
    title_fr = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(unique=True, blank=True)
    answer_en = models.TextField(blank=True)
    answer_fr = models.TextField(blank=True)
    subheader_1_en = models.TextField(default='', blank=True)
    subheader_1_fr = models.TextField(default='', blank=True)
    paragraph_1_en = models.TextField(default='', blank=True)
    paragraph_1_fr = models.TextField(default='', blank=True)
    subheader_2_en = models.TextField(default='', blank=True)
    subheader_2_fr = models.TextField(default='', blank=True)
    paragraph_2_en = models.TextField(default='', blank=True)
    paragraph_2_fr = models.TextField(default='', blank=True)
    subheader_3_en = models.TextField(default='', blank=True)
    subheader_3_fr = models.TextField(default='', blank=True)
    paragraph_3_en = models.TextField(default='', blank=True)
    paragraph_3_fr = models.TextField(default='', blank=True)
    subheader_4_en = models.TextField(default='', blank=True)
    subheader_4_fr = models.TextField(default='', blank=True)
    paragraph_4_en = models.TextField(default='', blank=True)
    paragraph_4_fr = models.TextField(default='', blank=True)
    subheader_5_en = models.TextField(default='', blank=True)
    subheader_5_fr = models.TextField(default='', blank=True)
    paragraph_5_en = models.TextField(default='', blank=True)
    paragraph_5_fr = models.TextField(default='', blank=True)
    subheader_6_en = models.TextField(default='', blank=True)
    subheader_6_fr = models.TextField(default='', blank=True)
    paragraph_6_en = models.TextField(default='', blank=True)
    paragraph_6_fr = models.TextField(default='', blank=True)
    subheader_7_en = models.TextField(default='', blank=True)
    subheader_7_fr = models.TextField(default='', blank=True)
    paragraph_7_en = models.TextField(default='', blank=True)
    paragraph_7_fr = models.TextField(default='', blank=True)
    subheader_8_en = models.TextField(default='', blank=True)
    subheader_8_fr = models.TextField(default='', blank=True)
    paragraph_8_en = models.TextField(default='', blank=True)
    paragraph_8_fr = models.TextField(default='', blank=True)
    subheader_9_en = models.TextField(default='', blank=True)
    subheader_9_fr = models.TextField(default='', blank=True)
    paragraph_9_en = models.TextField(default='', blank=True)
    paragraph_9_fr = models.TextField(default='', blank=True)
    subheader_10_en = models.TextField(default='', blank=True)
    subheader_10_fr = models.TextField(default='', blank=True)
    paragraph_10_en = models.TextField(default='', blank=True)
    paragraph_10_fr = models.TextField(default='', blank=True)
    subheader_11_en = models.TextField(default='', blank=True)
    subheader_11_fr = models.TextField(default='', blank=True)
    paragraph_11_en = models.TextField(default='', blank=True)
    paragraph_11_fr = models.TextField(default='', blank=True)
    subheader_12_en = models.TextField(default='', blank=True)
    subheader_12_fr = models.TextField(default='', blank=True)
    paragraph_12_en = models.TextField(default='', blank=True)
    paragraph_12_fr = models.TextField(default='', blank=True)
    featured_image = models.ImageField(upload_to='blog_photos/', blank=True, null=True)
    featured_image_alt = models.CharField(max_length=255, blank=True, null=True)
    category = models.CharField(max_length=50, default='Other', choices=CATEGORY_CHOICES )
    published_at = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.title_fr
