from django import forms
from .models import Application, Job

class JobSearchForm(forms.Form):
    keyword = forms.CharField(required=False)
    location = forms.CharField(required=False)


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["resume"]
