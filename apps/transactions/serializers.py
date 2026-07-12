from django.core.exceptions import ValidationError as DjangoValidationError

from rest_framework import serializers

from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    """
    Serializer для операций ДДС.

    Важно:
    Вызывает model.full_clean(), чтобы бизнес-валидация модели
    работала одинаково через:
    - HTML-формы;
    - Django Admin;
    - REST API.
    """

    class Meta:
        model = Transaction
        fields = [
            "id",
            "date",
            "status",
            "type",
            "category",
            "subcategory",
            "amount",
            "comment",
            "created_at",
            "updated_at",
        ]
        read_only_fields = (
            "id",
            "created_at",
            "updated_at",
        )

    def validate(self, attrs):
        """
        Запускает model.full_clean() до сохранения объекта
        """

        instance = self.instance or Transaction()

        for field, value in attrs.items():
            setattr(instance, field, value)

        try:
            instance.full_clean()

        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.message_dict)

        return attrs
