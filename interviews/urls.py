from django.urls import path
from .views import SubmitInterviewView, InterviewHistoryView, InterviewDetailView

urlpatterns = [
    path('submit', SubmitInterviewView.as_view(), name='interview-submit'),
    path('history', InterviewHistoryView.as_view(), name='interview-history'),
    path('<int:pk>', InterviewDetailView.as_view(), name='interview-detail'),
]
