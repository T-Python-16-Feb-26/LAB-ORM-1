from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Post
from django.views.decorators.http import require_POST

# Create your views here.

def add_post_view(request: HttpRequest):
    #getting the input
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_published = request.POST.get('is_published') == 'on'
        image = request.FILES.get('image')

        #check user input
        if not title or not content:
            return render(request, 'blogs/add_post.html', {'error': 'Title and content are required'})

        #new record
        if image:
            Post.objects.create(
                title=title,
                content=content,
                is_published=is_published,
                image=image
            )
        else:
            Post.objects.create(
                title=title,
                content=content,
                is_published=is_published
                # image will use the default value
            )

        return redirect('main:home_view')

    return render(request, "blogs/add_post.html")


@require_POST
def delete_post_view(request: HttpRequest, pk:int):
    #handles if ID dosnt exist
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('main:home_view')


def update_post_view(request: HttpRequest, pk: int):

    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_published = request.POST.get('is_published') == 'on'

        if not title or not content:
            return render(request, 'blogs/update_post.html', {'post': post, 'error': 'Title and content are required',})

        post.title = title
        post.content = content
        post.is_published = is_published
        post.save()

        return redirect('main:home_view')

    return render(request, 'blogs/update_post.html', {'post': post})