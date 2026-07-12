from django import forms
import django_filters

from .models import Transaction


class TransactionFilter(django_filters.FilterSet):
    """
    Фильтрация списка операций.
    """

    date_from = django_filters.DateFilter(
        field_name="date",
        lookup_expr="gte",
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    date_to = django_filters.DateFilter(
        field_name="date",
        lookup_expr="lte",
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = Transaction
        fields = [
            "status",
            "type",
            "category",
            "subcategory",
        ]
