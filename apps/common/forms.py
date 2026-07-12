from django import forms


class BootstrapFormMixin:
    """
    Автоматически добавляет CSS-классы Bootstrap 5 всем полям формы.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            existing_classes = widget.attrs.get("class", "")

            if isinstance(widget, forms.CheckboxInput):
                bootstrap_class = "form-check-input"
            elif isinstance(widget, (forms.Select, forms.SelectMultiple)):
                bootstrap_class = "form-select"
            else:
                bootstrap_class = "form-control"

            widget.attrs["class"] = f"{
                existing_classes
            } {bootstrap_class}".strip()
