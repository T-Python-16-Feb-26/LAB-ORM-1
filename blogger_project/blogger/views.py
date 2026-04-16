from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm


def home(request):
    posts = Post.objects.filter(is_published=True).order_by('-published_at')
    return render(request, 'blogger/index.html', {'posts': posts})


def drafts(request):
    posts = Post.objects.filter(is_published=False).order_by('-published_at')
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



def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'blogger/detail.html', {'post': post})

def about(request):
    return render(request, 'blogger/about.html')


def contact(request):
    return render(request, 'blogger/contact.html')

def search(request):
    query = request.GET.get('q')
    results = []

    if query:
        results = Post.objects.filter(title__icontains=query)

    return render(request, 'blogger/search.html', {
        'query': query,
        'results': results
    })