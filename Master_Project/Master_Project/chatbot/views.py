from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def chat_query(request):
    if request.method == 'POST':
        user_message = request.POST.get('message', '').lower()
        # Your AI logic here
        reply = "Nexus AI: Connected! How can I help you today?"
        return JsonResponse({'reply': reply})
    return JsonResponse({'error': 'Invalid request'}, status=400)