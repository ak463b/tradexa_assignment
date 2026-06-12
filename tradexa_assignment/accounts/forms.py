from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Post, User


class PostForm(forms.ModelForm):
    """Form used by an authenticated user to create a Post."""

    class Meta:
        model = Post
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': "What's on your mind?",
                'class': 'form-control',
            }),
        }


class SignUpForm(UserCreationForm):
    """
    Registration form covering all the fields required by the
    assignment: first_name, last_name, email, username, password.
    """

    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
