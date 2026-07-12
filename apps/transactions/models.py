from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models

from apps.common.mixins import TimeStampedModel
from apps.directories.models import Category, Subcategory, Type


class Transaction(TimeStampedModel):
    """Операция движения денежных средств"""

    class Status(models.TextChoices):
        """Статус операции"""

        BUSINESS = "business", "Бизнес"
        PERSONAL = "personal", "Личное"
        TAX = "tax", "Налог"

    date = models.DateField(
        verbose_name="Дата операции",
    )
    status = models.CharField(
        verbose_name="Статус",
        max_length=20,
        choices=Status.choices,
    )
    type = models.ForeignKey(
        Type,
        verbose_name="Тип",
        related_name="transactions",
        on_delete=models.PROTECT,
    )
    category = models.ForeignKey(
        Category,
        verbose_name="Категория",
        related_name="transactions",
        on_delete=models.PROTECT,
    )
    subcategory = models.ForeignKey(
        Subcategory,
        verbose_name="Подкатегория",
        related_name="transactions",
        on_delete=models.PROTECT,
    )
    amount = models.DecimalField(
        verbose_name="Сумма",
        max_digits=14,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    comment = models.TextField(
        verbose_name="Комментарий",
        blank=True,
    )

    class Meta:
        verbose_name = "Операция"
        verbose_name_plural = "Операции"
        ordering = ["-date", "-created_at"]
        indexes = [
            models.Index(fields=["date"]),
            models.Index(fields=["status"]),
            models.Index(fields=["type", "category", "subcategory"]),
        ]

    def __str__(self) -> str:
        return f"{self.date} | {self.get_status_display()} | {self.amount}"

    def clean(self):
        """
        Проверка целостности иерархии Type -> Category -> Subcategory.

        Ошибки собираются в единый словарь {поле: сообщение} и поднимаются
        одним ValidationError
        """
        super().clean()
        errors: dict[str, str] = {}

        if (
            self.type_id
            and self.category_id
            and self.category.type_id != self.type_id
        ):
            errors["category"] = (
                "Выбранная категория не принадлежит указанному типу."
            )

        if (
            self.category_id
            and self.subcategory_id
            and self.subcategory.category_id != self.category_id
        ):
            errors["subcategory"] = (
                "Выбранная подкатегория не принадлежит указанной категории."
            )

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        """
        Принудительно вызываем full_clean() перед каждым сохранением.
        """
        self.full_clean()
        super().save(*args, **kwargs)
