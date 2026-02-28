from django.shortcuts import render, get_object_or_404, redirect
from blog.models import Article, Comment, ArticleView

from django.contrib.auth.decorators import login_required
from .forms import ArticleForm, CommentForm

from django.http import HttpResponseForbidden
from django.db.models import Q

def article_list(request):
   articles = Article.objects.all()
   q = request.GET.get("q")
   if q:
       articles = articles.filter(
           Q(title__icontains=q) | Q(content__icontains=q)
       )
   mine = request.GET.get("mine")
   if mine == "1" and request.user.is_authenticated:
       articles = articles.filter(author=request.user)
   articles = articles.order_by("-created_at")
   return render(request, "blog/article_list.html", {
       "articles": articles,
       "q": q,
       "mine": mine,
   })

def article_detail(request, slug):
   article = get_object_or_404(Article, slug=slug)
   likes = article.likes.count()
   dislikes = article.dislikes.count()
   is_liked = False
   is_disliked = False
   form = CommentForm(request.POST)
   if request.user.is_authenticated:
       is_liked = request.user in article.likes.all()
       is_disliked = request.user in article.dislikes.all()
   if request.user.is_authenticated:
        obj, created = ArticleView.objects.get_or_create(
            user=request.user,
            article=article
        )

        if created:
            article.views += 1
            article.save()
   return render(request, "blog/article_detail.html", {
       "article": article,
       "likes": likes,
       "dislikes": dislikes,
       "is_liked": is_liked,
       "is_disliked": is_disliked,
       "form": form,
   })


@login_required
def article_create(request):
   form = ArticleForm(request.POST or None, request.FILES)
   if request.method == "POST" and form.is_valid():
       article = form.save(commit=False)
       article.author = request.user
       article.save()
       return redirect("article_detail", slug=article.slug)
   return render(request, "blog/article_form.html", {"form": form, 'is_edit':False})


@login_required
def article_edit(request, slug):
   article = get_object_or_404(Article, slug=slug)
   if article.author != request.user:
       return HttpResponseForbidden("Ruxsat yo‘q")
   form = ArticleForm(request.POST or None, request.FILES or None, instance=article,  )
   if request.method == "POST" and form.is_valid():
       form.save()
       return redirect("article_detail", slug=article.slug)
   return render(request, "blog/article_form.html", {"form": form, 'is_edit':True})

@login_required
def article_delete(request, slug):
   article = get_object_or_404(Article, slug=slug)
   if article.author != request.user:
       return HttpResponseForbidden("Ruxsat yo‘q")
   if request.method == "POST":
       article.delete()
       return redirect("article_list")
   return render(request, "blog/article_confirm_delete.html", {"article": article})


@login_required
def article_like(request, slug):
#    if request.method != "POST":
#        return redirect("article_detail", slug=slug)
   article = get_object_or_404(Article, slug=slug)
   user = request.user
   if user in article.likes.all():
       article.likes.remove(user)
   else:
       article.likes.add(user)
       article.dislikes.remove(user)
   return redirect("article_detail", slug=slug)


@login_required
def article_dislike(request, slug):
#    if request.method != "POST":
#        return redirect("article_detail", slug=slug)
   article = get_object_or_404(Article, slug=slug)
   user = request.user
   if user in article.dislikes.all():
       article.dislikes.remove(user)
   else:
       article.dislikes.add(user)
       article.likes.remove(user)
   return redirect("article_detail", slug=slug)


@login_required
def add_comment(request, slug):
   article = get_object_or_404(Article, slug=slug)

   if request.method == "POST":
       form = CommentForm(request.POST)
       if form.is_valid():
           comment = form.save(commit=False)
           comment.user = request.user
           comment.article = article
           comment.save()

   return redirect("article_detail", slug=slug)

