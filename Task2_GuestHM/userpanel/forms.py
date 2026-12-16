
from django import forms
from management.models import Issue


class IssueForm(forms.ModelForm):

    class Meta:
        model = Issue

        fields = [
            'category',
            'title',
            'description',
            'photograph'
        ]

        widgets = {
            'category': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter issue title'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Describe your issue',
                    'rows': 5
                }
            ),

            'photograph': forms.ClearableFileInput(
                attrs={'class': 'form-control'}
            )
        }
