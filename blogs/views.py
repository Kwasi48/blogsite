from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Blog, Post
from django.http import Http404
from .forms import BlogForm, PostForm



def home(request):
    '''the home page of blog'''
    return render(request, 'blogs/home.html')


def blog_topic(request):
    '''Return all blogs'''
    blog = Blog.objects.order_by('date_added')
    context = {'blog': blog}
    return render(request, 'blogs/blog_topic.html', context)



def blog_post(request, blog_id):
    blog  = Blog.objects.get(id=blog_id)
    post = blog.post_set.order_by('-published_at')
    context = {'blog':blog, 'post':post}
    return render(request, 'blogs/blog_post.html', context)

@login_required
def new_blog(request):
    '''Add a new blog'''
    if request.method != 'POST':
        # no data is being submitted
        form = BlogForm()
    else:
        #POST data submiited; process data
        form = BlogForm(data=request.POST)
        if form.is_valid():
            new_blog = form.save(commit=False)
            new_blog.owner = request.user
            new_blog.save()
            return redirect('blogs:blog_topic')
    
    #Display a blank invalid form 
    context = {'form': form}
    return render(request, 'blogs/new_blog.html', context)

@login_required
def new_post(request, blog_id):
    '''Add a new post'''
    blog = Blog.objects.get(id=blog_id)
    
    if request.method != 'POST':
        form = PostForm()
    else:
        form = PostForm(data=request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.blog = blog
            new_post.save()
            return redirect('blogs:blog_post', blog_id=blog.id)

    context = {'blog':blog, 'form':form}
    return render(request, 'blogs/new_post.html', context)

@login_required
def edit_post(request, post_id):
    '''Edit post'''
    post = Post.objects.get(id=post_id)
    blog = post.blog
    
    if request.method != 'POST':
        form = PostForm(instance=post)
    else:
        form = PostForm(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('blogs:blog_post', post_id=post.id)
    
    context  = {'post':post, 'blog':blog, 'form':form}
    return render(request, 'blogs/edit_post.html', context)