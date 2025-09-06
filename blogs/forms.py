from django import forms

from .models import Blog, Post

class BlogForm(forms.ModelForm):
    '''Add a new Blog'''
    class Meta:
        model = Blog
        fields = ['title', 'description']
        labels = {'title':'', 'description':''}
        
        
        
class PostForm(forms.ModelForm):
    '''Add a new Post'''
    class Meta:
        model = Post
        fields = ['title', 'content']
        labels = {'title':'', 'content':''}
        widgets = {'content': forms.Textarea(attrs={'cols': 80})}
        
