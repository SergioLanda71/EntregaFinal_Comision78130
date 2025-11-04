from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

def post_image_path(instance, filename):
    return f"posts/{instance.id or 'new'}/{filename}"

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=280)
    code = models.IntegerField(unique=True)
    image = models.ImageField(upload_to=post_image_path, blank=True, null=True)
    published_at = models.DateField()
    slug = models.SlugField(max_length=220, unique=True, blank=True)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return f"{self.title} ({self.code})"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.title}-{self.code}")
        super().save(*args, **kwargs)
