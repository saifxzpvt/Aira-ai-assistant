from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import subprocess

@csrf_exempt
def chat(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            message = data.get("message", "")

            if not message:
                return JsonResponse({"error": "Message is required"}, status=400)

            # 🧠 Call Ollama (Phi-3) via command line
            result = subprocess.run(
                ["ollama", "run", "phi3", message],
                capture_output=True,
                text=True
            )

            # Extract response
            reply = result.stdout.strip() if result.stdout else "No response from AI"

            return JsonResponse({"reply": reply})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Only POST requests allowed"}, status=405)
