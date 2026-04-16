from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from blogs.models import Post

# Create your views here.

def home_view(request:HttpRequest):
    #takes only the records with true for published
    posts = Post.objects.filter(is_published=True).order_by('-published_at')
    
    return render(request, 'main/home.html', {'posts': posts})


