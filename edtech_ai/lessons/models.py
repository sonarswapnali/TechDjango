from django.db import models

class Lesson(models.Model):
    grade = models.CharField(max_length=10)
    subject = models.CharField(max_length=50)
    chapter = models.CharField(max_length=200)

    audio_file = models.FileField(upload_to="audio/", null=True, blank=True)
    video_file = models.FileField(upload_to="videos/", null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Grade {self.grade} - {self.subject} - {self.chapter}"
