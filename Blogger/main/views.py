from django.shortcuts import render
from django.http import HttpRequest,HttpResponse
from .models import Post
# Create your views here.

def home_view(request:HttpRequest):
     posts=Post.objects.all()

     return render(request,'main/index.html', context={"posts":posts})

def create_view(request:HttpRequest):

     print(request.POST)

     if request.method=="POST":
          new_post=Post(title=request.POST['title'] ,content=request.POST['content'], image = request.FILES.get('image'))
          new_post.save()

     return render(request,'main/create_post.html')

