from django import forms

from .models import Tweet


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
