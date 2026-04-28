import os
import sys
import django

# 👇 Adds the 'src' folder to sys.path so imports work
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, 'src')
sys.path.append(SRC_DIR)

# 👇 Set your Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gaucher_ross_avocats.config.local')

# 👇 Load Django
django.setup()

import random
from gaucher_ross_avocats.apps.blog.models import Article
from faker import Faker
from django.utils.text import slugify

fake_en = Faker()
fake_fr = Faker('fr_CA')

categories = [
    ('litigation_conflict', 'Litigation and conflict resolution'),
    ('disciplinary_law', 'Disciplinary law'),
    ('administrative_law', 'Administrative law'),
    ('family_law', 'Family law'),
    ('real_estate_law', 'Real estate law'),
    ('labour_law', 'Labour law'),
    ('corporate_law', 'Corporate law'),
    ('immigration_law', 'Immigration law'),
    ('succession_law', 'Succession law'),
    ('estate_litigation', 'Estate Litigation'),
]
import random
from gaucher_ross_avocats.apps.blog.models import Article
from faker import Faker
from django.utils.text import slugify

fake_en = Faker()
fake_fr = Faker('fr_CA')

categories = [
    ('litigation_conflict', 'Litigation and conflict resolution'),
    ('disciplinary_law', 'Disciplinary law'),
    ('administrative_law', 'Administrative law'),
    ('family_law', 'Family law'),
    ('real_estate_law', 'Real estate law'),
    ('labour_law', 'Labour law'),
    ('corporate_law', 'Corporate law'),
    ('succession_law', 'Succession law'),
    ('estate_litigation', 'Estate Litigation'),
]

def long_paragraph(fake, min_words=140, max_words=160):
    """Generates a paragraph between 140–160 words."""
    paragraph = ''
    while len(paragraph.split()) < min_words:
        paragraph += ' ' + fake.paragraph(nb_sentences=5)
    return paragraph.strip()

def create_article(i):
    category_key, category_label = random.choice(categories)
    title_en = fake_en.sentence(nb_words=5).replace('.', '')
    title_fr = fake_en.sentence(nb_words=7).replace('.', '')
    slug = slugify(title_en) + f"-{i}"

    return Article(
        meta_title_en=f"{title_en} – Legal Insight",
        meta_title_fr=f"{fake_fr.sentence(nb_words=5).replace('.', '')} – Aperçu juridique",
        meta_description_en=fake_en.sentence(nb_words=12),
        meta_description_fr=fake_fr.sentence(nb_words=12),
        title_en=title_en,
        title_fr=title_fr,
        slug=slug,
        answer_en=fake_en.paragraph(nb_sentences=15),
        answer_fr=fake_en.paragraph(nb_sentences=15),

        subheader_1_en=fake_en.sentence(),
        subheader_1_fr=fake_fr.sentence(),
        paragraph_1_en=long_paragraph(fake_en),
        paragraph_1_fr=long_paragraph(fake_fr),

        subheader_2_en=fake_en.sentence(),
        subheader_2_fr=fake_fr.sentence(),
        paragraph_2_en=long_paragraph(fake_en),
        paragraph_2_fr=long_paragraph(fake_fr),

        subheader_3_en=fake_en.sentence(),
        subheader_3_fr=fake_fr.sentence(),
        paragraph_3_en=long_paragraph(fake_en),
        paragraph_3_fr=long_paragraph(fake_fr),

        subheader_4_en=fake_en.sentence(),
        subheader_4_fr=fake_fr.sentence(),
        paragraph_4_en=long_paragraph(fake_en),
        paragraph_4_fr=long_paragraph(fake_fr),

        category=category_key,
        active=random.choice([True, True, True, False])
    )

# Clean slate
Article.objects.all().delete()

# Seed 10 articles
Article.objects.bulk_create([create_article(i) for i in range(1, 11)])

print("✅ 10 articles (≈150 words per paragraph) created with Faker!")
