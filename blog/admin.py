from django.contrib import admin
from blog.models import Article, Comment
# Register your models here.

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
   list_display = ("title", "slug", "author", "created_at")
   prepopulated_fields = {"slug": ("title",)}

admin.site.register(Comment)
