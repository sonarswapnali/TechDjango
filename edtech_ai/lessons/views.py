from django.http import JsonResponse
from .models import Lesson

def get_lessons(request):
    grade = request.GET.get("grade")
    subject = request.GET.get("subject")

    lessons = Lesson.objects.filter(
        grade=grade,
        subject=subject
    )

    data = []
    for l in lessons:
        data.append({
            "chapter": l.chapter,
            "audio": l.audio_file.url if l.audio_file else None,
            "video": l.video_file.url if l.video_file else None,
        })

    return JsonResponse(data, safe=False)
