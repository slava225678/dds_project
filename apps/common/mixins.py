from django.db import models


class TimeStampedModel(models.Model):
    """
    Абстрактный миксин, добавляющий поля аудита времени.
    """

    created_at = models.DateTimeField(
        verbose_name="Создано",
        auto_now_add=True,
    )
    updated_at = models.DateTimeField(
        verbose_name="Изменено",
        auto_now=True,
    )

    class Meta:
        abstract = True
