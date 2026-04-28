from django.utils.translation import gettext_lazy as _
from django.utils.translation import pgettext_lazy

# Contents
SITE_CONTENTS = {
    'menu': {
        'items': (
            (_('About'), pgettext_lazy('slug', 'about'), None),
            (_('Areas of Practice'), pgettext_lazy('slug', 'areas-of-practice'), None),
            (_('Team'), pgettext_lazy('slug', 'team'), None),
            (_('Career'), pgettext_lazy('slug', 'career'), None),
            (_('Blog'), pgettext_lazy('slug', 'blog'), None),
            (_('Contact'), pgettext_lazy('slug', 'contact'), None),
        ),
    },
}
