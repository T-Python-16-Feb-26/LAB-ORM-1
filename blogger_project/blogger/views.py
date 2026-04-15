from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm


def home(request):
    posts = Post.objects.filter(is_published=True)
    return render(request, 'blogger/index.html', {'posts': posts})


def drafts(request):
    posts = Post.objects.filter(is_published=False)
    return render(request, 'blogger/drafts.html', {'posts': posts})


def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'blogger/add_post.html', {'form': form})


def edit_post(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)

    return render(request, 'blogger/add_post.html', {'form': form})


def delete_post(request, id):
    post = get_object_or_404(Post, id=id)
    post.delete()
    return redirect('home')