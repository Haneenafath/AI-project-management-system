from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from openai import OpenAI
from django.conf import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


@csrf_exempt
def generate_tasks(request):
    return JsonResponse({"message": "tasks working"})


@csrf_exempt
def generate_sprints(request):
    return JsonResponse({"message": "sprints working"})