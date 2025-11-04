from django.contrib import admin
from .models import Post

admin.site.site_header = "Fonda Café — Administración"
admin.site.site_title = "Fonda Café Admin"
admin.site.index_title = "Panel de control"

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title","code","published_at","user")
    search_fields = ("title","summary","code")
    list_filter = ("published_at",)
    prepopulated_fields = {"slug": ("title",)}
