from django import forms

from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class PhotoInput(forms.ClearableFileInput):
    """Render only the file input; create.html draws the preview and remove button."""
    template_name = 'django/forms/widgets/input.html'


class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content', 'photo']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 2,
                'aria-label': 'Tweet text',
                'placeholder': "What's happening?",
                'class': 'field-sizing-content min-h-16 w-full resize-none py-1.5 text-xl '
                         'outline-none placeholder:text-gray-500',
            }),
            'photo': PhotoInput(attrs={
                'accept': 'image/*',
                'aria-label': 'Add photo',
                'class': 'sr-only',
            }),
        }

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'field-sizing-content w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring focus:ring-indigo-500 focus:ring-opacity-50',
        'placeholder': 'Email address',
    }))

    class Meta:
        model = User
        fields =  ('username', 'email', 'password1', 'password2')