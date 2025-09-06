from django.db import models
from django.contrib.auth.models import User

class Blog(models.Model):
    '''A blog for various topics'''
    title  = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    
    def __str__(self):
        '''Return the title which is a string representation of the model'''
        return self.title

class Post(models.Model):
    '''Create a post'''
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_at = models.DateTimeField(auto_now_add=True)
     
    
    def __str__(self):
        return f"{self.title} - {self.published_at} /n {self.content}"