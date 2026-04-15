from django.urls import path
from . import views
app_name = "blogs"

urlpatterns = [

    path("add_blog/", views.add_blog_view, name="add_blog_view"),
    path("delete/<int:pk>/", views.delete_blog_view, name="delete_blog_view"),
    path("update/<int:pk>/", views.update_blog_view, name="update_blog_view"),

]