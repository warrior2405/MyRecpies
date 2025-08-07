from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Recipe

class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['name', 'ingredients', 'servings', 'prep_time', 'steps', 'nutritional_value', 'image']
        widgets = {
            'ingredients': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter ingredients, one per line'}),
            'steps': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Enter cooking steps'}),
            'nutritional_value': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional nutritional information'}),
            'name': forms.TextInput(attrs={'placeholder': 'Recipe name'}),
            'servings': forms.NumberInput(attrs={'min': 1, 'placeholder': 'Number of servings'}),
            'prep_time': forms.NumberInput(attrs={'min': 1, 'placeholder': 'Minutes'}),
        }