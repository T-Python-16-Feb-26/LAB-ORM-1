from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home_view, name='home_view'),
    path('add_blog/', views.add_blog, name='add_blog'),
    path('detail/<blog_id>', views.detail_view, name='detail_view'),
    path('update/<blog_id>', views.update_blog_view, name='update_blog_view'),
    path('delete_blog/<blog_id>', views.delete_blog, name='delete_blog'),
]