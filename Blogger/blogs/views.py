from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Blog
from django.views.decorators.http import require_POST

# Create your views here.

def add_blog_view(request: HttpRequest):
    #getting the input
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_published = request.POST.get('is_published') == 'on'

        #check user input
        if not title or not content:
            return render(request, 'blogs/add_blog.html', {'error': 'Title and content are required'})

        #new record
        Blog.objects.create(
            title=title,
            content=content,
            is_published=is_published
        )

        return redirect('main:home_view')

    return render(request, "blogs/add_blog.html")


@require_POST
def delete_blog_view(request: HttpRequest, pk:int):
    #handles if ID dosnt exist
    blog = get_object_or_404(Blog, pk=pk)
    blog.delete()
    return redirect('main:home_view')


def update_blog_view(request: HttpRequest, pk: int):

    blog = get_object_or_404(Blog, pk=pk)

    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_published = request.POST.get('is_published') == 'on'

        if not title or not content:
            return render(request, 'blogs/update_blog.html', {'blog': blog, 'error': 'Title and content are required',})

        blog.title = title
        blog.content = content
        blog.is_published = is_published
        #not .update??
        blog.save()

        return redirect('main:home_view')

    return render(request, 'blogs/update_blog.html', {'blog': blog})