from django.contrib import admin
from .models import Task, Tag


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "is_done", "due_date")
    list_filter = ("is_done", "tags")
    search_fields = ("title", "description")


admin.site.register(Tag)