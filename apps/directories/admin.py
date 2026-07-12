from django.contrib import admin

from .models import Category, Subcategory, Type, Status


class CategoryInline(admin.TabularInline):
    """
    Позволяет создавать/редактировать категории сразу со страницы Типа,
    не переключаясь между разделами админки.
    """

    model = Category
    extra = 0
    show_change_link = True


class SubcategoryInline(admin.TabularInline):
    model = Subcategory
    extra = 0
    show_change_link = True


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)
    inlines = [CategoryInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "type")
    list_filter = ("type",)
    search_fields = ("name",)
    list_select_related = ("type",)
    autocomplete_fields = ("type",)
    inlines = [SubcategoryInline]


@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "get_type")
    list_filter = ("category__type", "category")
    search_fields = ("name",)
    list_select_related = ("category", "category__type")
    autocomplete_fields = ("category",)

    @admin.display(description="Тип", ordering="category__type")
    def get_type(self, obj: Subcategory) -> str:
        return obj.category.type.name
