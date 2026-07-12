from rest_framework.viewsets import ModelViewSet

from .models import Category, Subcategory, Type, Status
from .serializers import (
    CategorySerializer,
    SubcategorySerializer,
    TypeSerializer,
    StatusSerializer,
)


class StatusViewSet(ModelViewSet):
    """API для статусов операций."""
    queryset = Status.objects.order_by("name")
    serializer_class = StatusSerializer


class TypeViewSet(ModelViewSet):
    """API для типов операций."""
    queryset = Type.objects.order_by("name")
    serializer_class = TypeSerializer


class CategoryViewSet(ModelViewSet):
    """API для категорий."""
    queryset = (
        Category.objects
        .select_related("type")
        .order_by("type__name", "name")
    )
    serializer_class = CategorySerializer


class SubcategoryViewSet(ModelViewSet):
    """API для подкатегорий."""
    queryset = (
        Subcategory.objects
        .select_related(
            "category",
            "category__type",
        )
        .order_by("category__name", "name")
    )
    serializer_class = SubcategorySerializer
