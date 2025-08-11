from django.db import models
from django.utils.text import slugify
from autoslug import AutoSlugField
from django.utils.timezone import now


class PostCategory(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    emoji = models.CharField(max_length=100)
    slug = AutoSlugField(populate_from="title", unique=True)

    def __str__(self):
        return f"{self.emoji} {self.title}"

    def url(self):
        return f"/projects/category/{self.slug}/"


class Post(models.Model):
    title = models.CharField(max_length=100)
    category = models.ForeignKey(
        PostCategory,
        related_name="category",
        on_delete=models.SET_DEFAULT,
        default=None,
        null=True,
    )
    students = models.CharField(max_length=150)
    image = models.ImageField(upload_to="images/project", null=True)
    content = models.TextField()
    description = models.CharField(max_length=150)
    date = models.DateField(auto_now_add=True)
    complete = models.BooleanField(default=False)
    slug = AutoSlugField(populate_from="title", unique=True)

    def __str__(self):
        return f"{self.title}"


class PostComment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    name = models.CharField(max_length=100)
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}: {self.content}"


class PostLink(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="links")
    title = models.CharField(max_length=20)
    url = models.URLField()

    def __str__(self):
        return self.title
