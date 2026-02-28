from django.db import models
from django.utils.text import slugify
from django.conf import settings
class Article(models.Model):
   title = models.CharField(max_length=200, unique=True)
   slug = models.SlugField(max_length=220, unique=True, blank=True)
   image  = models.ImageField(null=True, blank=True, upload_to="article_images/")
   likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="liked_articles", blank=True)
   dislikes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="disliked_articles", blank=True)
   content = models.TextField()
   author = models.ForeignKey(
       settings.AUTH_USER_MODEL, on_delete=models.CASCADE ,null=True, blank=True,
       related_name="articles",)#related names for view
   created_at = models.DateTimeField(auto_now_add=True)
   views = models.PositiveIntegerField(default=0)
   def __str__(self):
       return self.title
   def save(self):
       if not self.slug:
           self.slug = slugify(self.title)
       super().save()
       
   def total_likes(self):
       return self.likes.count()

   def total_dislikes(self):
       return self.dislikes.count()
class ArticleView(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("user", "article")

class Comment(models.Model):
   article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="comments")
   user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
   text = models.TextField()
   created_at = models.DateTimeField(auto_now_add=True)

   def __str__(self):
       return f"{self.user} -> {self.article}"

