# blog/forms.py

from django import forms


class CommentForm(forms.Form):
    author = forms.CharField(
        max_length=60,
        label="Your name",
        widget=forms.TextInput(
            attrs={
                "placeholder": "e.g. Jordan",
                "autocomplete": "name",
            }
        ),
    )
    body = forms.CharField(
        label="Your comment",
        widget=forms.Textarea(
            attrs={
                "placeholder": "Leave a comment!",
                "rows": 5,
            }
        ),
    )
