# blog/context_processors.py
from blog.models import Category


def categories(request):
    """Make the full list of categories available to every template,
    so the category browser in the header can always be rendered —
    not just on pages that were explicitly given a category queryset.
    """
    return {
        "all_categories": Category.objects.all().order_by("name"),
    }
