from rest_framework.routers import DefaultRouter

from .api_views import TransactionViewSet

app_name = "transactions_api"

router = DefaultRouter()

router.register(
    "",
    TransactionViewSet,
    basename="transactions",
)

urlpatterns = router.urls
