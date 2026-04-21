from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from blog.models import Post
# Create your views here.

def home_view(request:HttpRequest):
    posts = Post.objects.all().order_by('-published_at')
    return render(request, 'main/home.html', {'posts': posts})
