from django.contrib import admin
from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    # Columns shown in list view
    list_display = (
        'grade',
        'subject',
        'chapter',
        'created_at',
    )

    # Filters on right side
    list_filter = (
        'grade',
        'subject',
        'created_at',
    )

    # Search box
    search_fields = (
        'chapter',
    )

    # Fields order in edit page
    fieldsets = (
        ("Lesson Info", {
            "fields": ("grade", "subject", "chapter")
        }),
        ("Media Files", {
            "fields": ("audio_file", "video_file")
        }),
        ("Time", {
            "fields": ("created_at",),
        }),
    )

    readonly_fields = ("created_at",)
