from django.urls import path
from . import views
app_name = "blogs"

urlpatterns = [

    path("add_post/", views.add_post_view, name="add_post_view"),
    path("delete/<int:pk>/", views.delete_post_view, name="delete_post_view"),
    path("update/<int:pk>/", views.update_post_view, name="update_post_view"),

]