from django.shortcuts import render
from django.http import JsonResponse

def home(request):
    return render(request, 'home.html')

def chatbot_response(request):
    if request.method == 'POST':
        user_message = request.POST.get('message', '').lower().strip()
        
        # Exact logic for specific technical questions
        if "hi" in user_message or "hello" in user_message:
            reply = "Hello! Ready to dive into some Full-Stack development?"
        
        elif "define python" in user_message:
            reply = "Python is a high-level, interpreted language known for readability. It's the core of this Django project!"
        
        elif "define java" in user_message:
            reply = "Java is a class-based, object-oriented programming language designed to have as few implementation dependencies as possible."
            
        elif "explain automation" in user_message or "explain" in user_message:
            reply = "Automation involves using technology to perform tasks with reduced human assistance. In your project, this could mean automated testing or CI/CD pipelines."
            
        elif "lms" in user_message:
            reply = "Your Coding LMS manages professional development tracks and is currently hosted on Vercel."

        else:
            reply = f"I've noted your question about '{user_message}'. I'm still learning more about that topic!"
            
        return JsonResponse({'reply': reply})