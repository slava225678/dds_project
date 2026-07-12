from django.db import models

from apps.common.mixins import TimeStampedModel


class Status(TimeStampedModel):
    """
    Статус операции ДДС (например: Бизнес, Личное, Налог).
    Верхний уровень иерархии Status -> Type -> Category -> Subcategory."""

    name = models.CharField(
        verbose_name="Название",
        max_length=100,
        unique=True,
    )

    class Meta:
        verbose_name = "Статус"
        verbose_name_plural = "Статусы"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Type(TimeStampedModel):
    """
    Тип операции ДДС (например: Пополнение, Списание).
    Верхний уровень иерархии Type -> Category -> Subcategory.
    """

    name = models.CharField(
        verbose_name="Название",
        max_length=100,
        unique=True,
    )

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Category(TimeStampedModel):
    """
    Категория операции, например: инфраструктура, маркетинг
    """

    name = models.CharField(
        verbose_name="Название",
        max_length=100,
    )
    type = models.ForeignKey(
        Type,
        verbose_name="Тип",
        related_name="categories",
        on_delete=models.PROTECT,
    )

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["type__name", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["name", "type"],
                name="unique_category_name_per_type",
            )
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.type.name})"


class Subcategory(TimeStampedModel):
    """
    Подкатегория операции, например: VPS, proxy - внутри категории
    "инфраструктура"
    """

    name = models.CharField(
        verbose_name="Название",
        max_length=100,
    )
    category = models.ForeignKey(
        Category,
        verbose_name="Категория",
        related_name="subcategories",
        on_delete=models.PROTECT,
    )

    class Meta:
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"
        ordering = ["category__name", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["name", "category"],
                name="unique_subcategory_name_per_category",
            )
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.category.name})"
