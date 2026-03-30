from django import forms

class UrlCreateForm(forms.Form):
    original_url = forms.URLField(required=True, max_length=2000)