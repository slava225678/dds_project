from rest_framework.routers import DefaultRouter

from .api_views import (
    CategoryViewSet,
    SubcategoryViewSet,
    TypeViewSet,
    StatusViewSet,
)

app_name = "directories_api"

router = DefaultRouter()

router.register(
    "statuses",
    StatusViewSet,
    basename="statuses",
)

router.register(
    "types",
    TypeViewSet,
    basename="types",
)

router.register(
    "categories",
    CategoryViewSet,
    basename="categories",
)

router.register(
    "subcategories",
    SubcategoryViewSet,
    basename="subcategories",
)

urlpatterns = router.urls
