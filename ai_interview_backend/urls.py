from django.contrib import admin
from django.urls import path, include
from interviews.views import GetQuestionsView, SubmitInterviewView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('users.urls')),
    
    # Simple endpoints as requested
    path('api/questions', GetQuestionsView.as_view(), name='questions'),
    path('api/submit-answer', SubmitInterviewView.as_view(), name='submit-answer'),
    
    # Keep legacy for stability if needed, or remove. I'll remove for "clean" goal.
    path('api/interview/', include('interviews.urls')),
]
