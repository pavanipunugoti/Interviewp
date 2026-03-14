from django.urls import path
from .views import RecommendedJobsView, AllJobsView

urlpatterns = [
    path('recommended/<int:user_id>', RecommendedJobsView.as_view(), name='recommended-jobs'),
    path('all', AllJobsView.as_view(), name='all-jobs'),
]
