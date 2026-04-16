from django.shortcuts import render,redirect
from django.http import HttpRequest,HttpResponse
from .models import Post

# Create your views here.


def create_view(request:HttpRequest):

     print(request.POST)

     if request.method=="POST":
          new_post=Post(title=request.POST['title'] ,content=request.POST['content'], image = request.FILES.get('image'))
          new_post.save()
          return redirect('main:home_view')

     return render(request,'posts/create_post.html')

def post_detail_view(request:HttpRequest, post_id):

     post=Post.objects.get(pk=post_id)

     return render(request,'posts/post_detail.html', {"post":post})


def post_update_view(request:HttpRequest, post_id):

     post=Post.objects.get(pk=post_id)

     if request.method=="POST":
          post.title= request.POST['title']
          post.content= request.POST['content']
          if "image" in request.FILES:post.image = request.FILES["image"]  
          post.save()

          return redirect("posts:post_detail_view", post_id=post_id)

     return render(request,'posts/post_update.html', {"post":post})

def post_delete_view(request:HttpRequest, post_id):

     post=Post.objects.get(pk=post_id)
     post.delete()

     return redirect('main:home_view')