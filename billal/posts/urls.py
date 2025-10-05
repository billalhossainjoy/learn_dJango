from django.urls import path

from . import views

app_name = 'posts'

urlpatterns = [
    path("", views.postList, name="list"),
    path("new-posts/", views.newPost, name="new"),
    path("<slug:slug>", views.postDetail, name="page"),
]
