from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from .filters import TransactionFilter

from .forms import TransactionForm
from .models import Transaction


class TransactionListView(ListView):
    model = Transaction
    template_name = "transactions/transaction_list.html"
    context_object_name = "transactions"
    paginate_by = 20

    def get_queryset(self):
        queryset = Transaction.objects.select_related(
            "type",
            "category",
            "subcategory",
        )
        self.filterset = TransactionFilter(
            self.request.GET,
            queryset=queryset,
        )
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filter"] = self.filterset
        query_params = self.request.GET.copy()
        query_params.pop("page", None)
        context["query_params"] = query_params.urlencode()
        return context


class TransactionCreateView(SuccessMessageMixin, CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "transactions/transaction_form.html"
    success_url = reverse_lazy("transactions:transaction_list")
    success_message = "Операция от %(date)s создана."
    extra_context = {"title": "Новая операция"}


class TransactionUpdateView(SuccessMessageMixin, UpdateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "transactions/transaction_form.html"
    success_url = reverse_lazy("transactions:transaction_list")
    success_message = "Операция от %(date)s обновлена."
    extra_context = {"title": "Редактирование операции"}


class TransactionDeleteView(DeleteView):
    model = Transaction
    template_name = "transactions/transaction_confirm_delete.html"
    success_url = reverse_lazy("transactions:transaction_list")
