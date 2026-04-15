from django.shortcuts import render, redirect
from .models import Post
from django.http import HttpRequest, HttpResponse

def home_view(request:HttpRequest):
    posts = Post.objects.all().order_by('-published_at')
    return render(request, 'blog/home.html', {'posts': posts})


def add_post_view(request:HttpRequest):
    if request.method == "POST":
        new_post = Post(
            title=request.POST.get("title"),
            content=request.POST.get("content"),
            is_published=request.POST.get("is_published") == "on",
            image=request.FILES.get("image")
        )
        new_post.save()
        return redirect("blog:home_view")
    
    return render(request, 'blog/add_post.html')