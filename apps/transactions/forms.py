from django import forms
from datetime import date
from apps.common.forms import BootstrapFormMixin

from .models import Transaction


class TransactionForm(BootstrapFormMixin, forms.ModelForm):

    date = forms.DateField(
        initial=date.today,
        label="Дата операции",
        localize=False,
        widget=forms.DateInput(
            format="%Y-%m-%d",
            attrs={"type": "date"},
        ),
    )

    class Meta:
        model = Transaction
        fields = [
            "date",
            "status",
            "type",
            "category",
            "subcategory",
            "amount",
            "comment",
        ]
        widgets = {
            "amount": forms.NumberInput(attrs={"step": "0.01", "min": "0.01"}),
            "comment": forms.Textarea(attrs={"rows": 3}),
        }
