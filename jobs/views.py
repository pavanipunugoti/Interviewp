from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Job
from .serializers import JobSerializer
from interviews.models import Interview
from django.contrib.auth import get_user_model

User = get_user_model()

class RecommendedJobsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, user_id):
        if str(request.user.id) != str(user_id) and not request.user.is_staff:
             return Response({"status": "error", "message": "Unauthorized"}, status=status.HTTP_403_FORBIDDEN)

        latest_interview = Interview.objects.filter(user_id=user_id).order_by('-created_at').first()
        
        if not latest_interview:
            return Response({
                "status": "success",
                "message": "No interviews found. Take an interview to get recommendations.",
                "data": []
            }, status=status.HTTP_200_OK)
            
        if latest_interview.score >= 80:
            jobs = Job.objects.all()[:10]
            serializer = JobSerializer(jobs, many=True)
            return Response({
                "status": "success",
                "message": "Recommended jobs based on your excellent score!",
                "data": serializer.data
            }, status=status.HTTP_200_OK)
        else:
             return Response({
                "status": "success",
                "message": "Keep practicing! Score at least 80 to unlock job recommendations. Review your feedback to improve.",
                "data": []
            }, status=status.HTTP_200_OK)

class AllJobsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        jobs = Job.objects.all()
        serializer = JobSerializer(jobs, many=True)
        return Response({
            "status": "success",
            "message": "All jobs retrieved",
            "data": serializer.data
        }, status=status.HTTP_200_OK)
