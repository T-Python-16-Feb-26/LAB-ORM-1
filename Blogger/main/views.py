from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Blog

# Create your views here.

def home_view(request:HttpRequest):
    
    query = Blog.objects.all()

    return render(request, 'main/home.html', {"blogs": query})


def add_blog(request:HttpRequest):

    if request.method == 'POST':
        query = request.POST
        if query:
            new_blog = Blog(title = query['title'], content = query['content'])
            new_blog.save()
            
    return render(request, 'main/add_post.html')