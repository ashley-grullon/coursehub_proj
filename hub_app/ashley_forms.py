from django import forms
from django.core.validators import FileExtensionValidator
from .models import WeeklyTopic


class WeeklyTopicForm(forms.ModelForm):
    week_number = forms.IntegerField(min_value=1, max_value=14)
    title = forms.CharField(max_length=200)
    pdf_file = forms.FileField(
        label="Lecture PDF",
        validators=[FileExtensionValidator(["pdf"])]
    )

    class Meta:
        model = WeeklyTopic
        fields = ["week_number", "title", "pdf_file"]