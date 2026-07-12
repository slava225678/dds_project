from django.http import JsonResponse
from django.views import View

from .models import Category, Subcategory


class CategoryByTypeView(View):
    """
    Возвращает категории выбранного типа.
    """

    def get(self, request, *args, **kwargs):
        type_id = request.GET.get("type")

        categories = list(
            Category.objects.filter(
                type_id=type_id
            )
            .order_by("name")
            .values("id", "name")
        )

        return JsonResponse(list(categories), safe=False)


class SubcategoryByCategoryView(View):
    """
    Возвращает подкатегории выбранной категории.
    """

    def get(self, request, *args, **kwargs):
        category_id = request.GET.get("category")

        subcategories = list(
            Subcategory.objects.filter(
                category_id=category_id
            )
            .order_by("name")
            .values("id", "name")
        )

        return JsonResponse(list(subcategories), safe=False)
