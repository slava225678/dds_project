from rest_framework.viewsets import ModelViewSet

from .models import Transaction
from .serializers import TransactionSerializer


class TransactionViewSet(ModelViewSet):
    """
    REST API для операций ДДС.
    """

    serializer_class = TransactionSerializer

    queryset = (
        Transaction.objects
        .select_related(
            "type",
            "category",
            "subcategory",
        )
        .order_by("-date", "-id")
    )
