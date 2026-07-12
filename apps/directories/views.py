from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import ProtectedError
from django.http import HttpRequest
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import CategoryForm, SubcategoryForm, TypeForm, StatusForm
from .models import Category, Subcategory, Type, Status


class ProtectedDeleteMixin:
    request: HttpRequest
    """
    Перехватывает ProtectedError при удалении справочника, на который
    ссылаются другие записи (Category -> Type, Subcategory -> Category,
    Transaction -> любой из трёх)
    """

    protected_message = "Нельзя удалить «{object}» — есть связанные записи."

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            messages.error(
                self.request,
                self.protected_message.format(object=self.object),
            )
            return redirect(self.success_url)


class StatusListView(ListView):
    model = Status
    template_name = "directories/status_list.html"
    context_object_name = "statuses"
    paginate_by = 20


class StatusCreateView(SuccessMessageMixin, CreateView):
    model = Status
    form_class = StatusForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:status_list")
    success_message = "Статус «%(name)s» создан."
    extra_context = {
        "title": "Новый статус",
        "back_url": "directories:status_list"}


class StatusUpdateView(SuccessMessageMixin, UpdateView):
    model = Status
    form_class = StatusForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:status_list")
    success_message = "Статус «%(name)s» обновлён."
    extra_context = {
        "title": "Редактирование статуса",
        "back_url": "directories:status_list"
    }


class StatusDeleteView(ProtectedDeleteMixin, DeleteView):
    model = Status
    template_name = "directories/directory_confirm_delete.html"
    success_url = reverse_lazy("directories:status_list")
    extra_context = {"back_url": "directories:status_list"}


class TypeListView(ListView):
    model = Type
    template_name = "directories/type_list.html"
    context_object_name = "types"
    paginate_by = 20


class TypeCreateView(SuccessMessageMixin, CreateView):
    model = Type
    form_class = TypeForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:type_list")
    success_message = "Тип «%(name)s» создан."
    extra_context = {"title": "Новый тип", "back_url": "directories:type_list"}


class TypeUpdateView(SuccessMessageMixin, UpdateView):
    model = Type
    form_class = TypeForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:type_list")
    success_message = "Тип «%(name)s» обновлён."
    extra_context = {
        "title": "Редактирование типа", "back_url": "directories:type_list"
    }


class TypeDeleteView(ProtectedDeleteMixin, DeleteView):
    model = Type
    template_name = "directories/directory_confirm_delete.html"
    success_url = reverse_lazy("directories:type_list")
    extra_context = {"back_url": "directories:type_list"}


class CategoryListView(ListView):
    model = Category
    template_name = "directories/category_list.html"
    context_object_name = "categories"
    paginate_by = 20

    def get_queryset(self):
        return Category.objects.select_related("type")


class CategoryCreateView(SuccessMessageMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:category_list")
    success_message = "Категория «%(name)s» создана."
    extra_context = {
        "title": "Новая категория",
        "back_url": "directories:category_list"
    }


class CategoryUpdateView(SuccessMessageMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:category_list")
    success_message = "Категория «%(name)s» обновлена."
    extra_context = {
        "title": "Редактирование категории",
        "back_url": "directories:category_list"
    }


class CategoryDeleteView(ProtectedDeleteMixin, DeleteView):
    model = Category
    template_name = "directories/directory_confirm_delete.html"
    success_url = reverse_lazy("directories:category_list")
    extra_context = {"back_url": "directories:category_list"}


class SubcategoryListView(ListView):
    model = Subcategory
    template_name = "directories/subcategory_list.html"
    context_object_name = "subcategories"
    paginate_by = 20

    def get_queryset(self):
        return Subcategory.objects.select_related("category", "category__type")


class SubcategoryCreateView(SuccessMessageMixin, CreateView):
    model = Subcategory
    form_class = SubcategoryForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:subcategory_list")
    success_message = "Подкатегория «%(name)s» создана."
    extra_context = {
        "title": "Новая подкатегория",
        "back_url": "directories:subcategory_list"
    }


class SubcategoryUpdateView(SuccessMessageMixin, UpdateView):
    model = Subcategory
    form_class = SubcategoryForm
    template_name = "directories/directory_form.html"
    success_url = reverse_lazy("directories:subcategory_list")
    success_message = "Подкатегория «%(name)s» обновлена."
    extra_context = {
        "title": "Редактирование подкатегории",
        "back_url": "directories:subcategory_list"
    }


class SubcategoryDeleteView(ProtectedDeleteMixin, DeleteView):
    model = Subcategory
    template_name = "directories/directory_confirm_delete.html"
    success_url = reverse_lazy("directories:subcategory_list")
    extra_context = {
        "back_url": "directories:subcategory_list"
    }
