from django import forms
from .models import Vaga


class VagaForm(forms.ModelForm):
    class Meta:
        model = Vaga
        fields = [
            'empresa', 'cargo', 'link', 'status',
            'nota', 'observacoes', 'curriculo',
        ]
        widgets = {
            'empresa': forms.TextInput(attrs={'class': 'form-control'}),
            'cargo': forms.TextInput(attrs={'class': 'form-control'}),
            'link': forms.URLInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'nota': forms.NumberInput(
                attrs={'min': 0, 'max': 10, 'class': 'form-control'}
            ),
            'observacoes': forms.Textarea(
                attrs={'rows': 3, 'class': 'form-control'}
            ),
            'curriculo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
