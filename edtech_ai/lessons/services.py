from django.core.files import File
from .models import Lesson

def save_lesson_media(
    grade,
    subject,
    chapter,
    audio_path=None,
    video_path=None
):
    lesson = Lesson.objects.create(
        grade=grade,
        subject=subject,
        chapter=chapter
    )

    if audio_path:
        with open(audio_path, "rb") as f:
            lesson.audio_file.save(
                audio_path.split("/")[-1],
                File(f),
                save=False
            )

    if video_path:
        with open(video_path, "rb") as f:
            lesson.video_file.save(
                video_path.split("/")[-1],
                File(f),
                save=False
            )

    lesson.save()
    return lesson
