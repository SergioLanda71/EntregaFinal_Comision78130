from django.contrib import admin
from .models import Profile

admin.site.site_header = "Fonda Café — Administración"
admin.site.site_title = "Fonda Café Admin"
admin.site.index_title = "Panel de control"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user","first_name","last_name","birthday")
