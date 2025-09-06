'''Defines the URL patterns for Blog site'''

from django.urls import path

from .import views

app_name = 'blogs'
urlpatterns = [
    #blogs home
    path('', views.home, name="home"),
    #Shows the blogs
    path('blog_topic/', views.blog_topic , name='blog_topic'),
    #Show the blog posts
    path('blog_post/<int:blog_id>/', views.blog_post, name='blog_post'),
    #Enter a new blog 
    path('new_blog/', views.new_blog, name='new_blog'),
    #enter a new post
    path('new_post/<int:blog_id>/', views.new_post, name='new_post'),
    #edit post
    path('edit_post/<int:post_id>/', views.edit_post, name='edit_post')
]
