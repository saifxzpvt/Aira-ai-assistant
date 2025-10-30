from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .utils.ollama_handler import get_ollama_response
from .utils.tts_handler import generate_voice
from django.http import FileResponse
import os

@api_view(['POST'])
def chat_api(request):
    user_input = request.data.get('message')
    if not user_input:
        return Response({"error": "No message provided"}, status=400)
    
    ai_reply = get_ollama_response(user_input)
    return Response({"reply": ai_reply})


@api_view(['POST'])
def voice_api(request):
    text = request.data.get('text')
    lang = request.data.get('lang', 'en')

    filepath = generate_voice(text, lang)
    if filepath and os.path.exists(filepath):
        return FileResponse(open(filepath, 'rb'), content_type='audio/mpeg')
    else:
        return Response({"error": "Failed to generate voice"}, status=500)
