from django.shortcuts import render, redirect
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
            new_blog = Blog(title = query['title'], content = query['content'], blog_image = request.FILES['blog_image'])
            new_blog.save()
            return redirect('main:home_view')
    
            
    return render(request, 'main/add_post.html')

def detail_view(request: HttpRequest , blog_id):
    query = Blog.objects.get(id = blog_id)

    print(query.title)
    return render(request, 'main/blog_detail.html',{'blog': query})

def update_blog_view(request:HttpRequest, blog_id):
    blog = Blog.objects.get(id = blog_id)
    if request.method == 'POST':
        blog.title = request.POST['title']
        blog.content = request.POST['content']
        blog.published_at = request.POST['published_at']
        if 'blog_image' in request.FILES:  
            blog.blog_image = request.FILES['blog_image']
        blog.save()
        return redirect('main:home_view')
    
    return render(request, 'main/update_blog.html',{'blog': blog})
    
def delete_blog(request:HttpRequest, blog_id):

    blog = Blog.objects.get(pk = blog_id)
    blog.delete()

    return redirect('main:home_view')