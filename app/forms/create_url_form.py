from django import forms
from django.core.validators import RegexValidator

class UrlCreateForm(forms.Form):
    original_url = forms.URLField(required=True, max_length=2000)
    custom_code = forms.CharField(
        required=False, 
        max_length=6,
        min_length=6,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z0-9]+$', 
                message="Invalid custom code"
            )
        ]
    )