from django import forms
from .models import Post
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title","summary","code","image","published_at")
        widgets = {"published_at": forms.DateInput(attrs={"type":"date"})}
