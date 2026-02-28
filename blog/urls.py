from django.urls import path
from blog import views

urlpatterns = [
   path("", views.article_list, name="article_list"),
   path("articles/<slug:slug>/", views.article_detail, name="article_detail"),
   path("article/create/", views.article_create, name="article_create"),
   path("articles/<slug:slug>/edit/", views.article_edit, name="article_edit"),
   path("articles/<slug:slug>/delete/", views.article_delete, name="article_delete"),
   path("articles/<slug:slug>/like/", views.article_like, name="article_like"),
   path("articles/<slug:slug>/dislike/", views.article_dislike, name="article_dislike"),
   path("articles/<slug:slug>/comment/", views.add_comment, name="add_comment"),
]
