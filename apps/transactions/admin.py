from django.contrib import admin

from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        "date",
        "status",
        "type",
        "category",
        "subcategory",
        "amount",
        "short_comment",
    )
    list_filter = ("status", "type", "category", "subcategory", "date")
    search_fields = ("comment",)
    date_hierarchy = "date"
    list_select_related = ("type", "category", "subcategory")
    autocomplete_fields = ("type", "category", "subcategory")
    readonly_fields = ("created_at", "updated_at")

    @admin.display(description="Комментарий")
    def short_comment(self, obj: Transaction) -> str:
        if not obj.comment:
            return "—"
        return (
            obj.comment if len(obj.comment) <= 40 else f"{obj.comment[:40]}…"
        )
