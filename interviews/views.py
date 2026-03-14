from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Interview
from .serializers import InterviewSerializer

# Simple static question bank
QUESTIONS_DATA = {
    "python": [
        {"id": 1, "text": "What are Python's key features?"},
        {"id": 2, "text": "Explain the difference between a list and a tuple."},
        {"id": 3, "text": "How is memory managed in Python?"},
        {"id": 4, "text": "What is a decorator in Python?"}
    ],
    "javascript": [
        {"id": 5, "text": "What is the difference between var, let, and const?"},
        {"id": 6, "text": "Explain closures in JavaScript."},
        {"id": 7, "text": "What is the event loop?"},
        {"id": 8, "text": "Explain the difference between '==' and '==='."}
    ]
}

class GetQuestionsView(APIView):
    def get(self, request):
        skill = request.query_params.get('skill', '').lower()
        questions = QUESTIONS_DATA.get(skill, [])
        return Response({
            "status": "success",
            "skill": skill,
            "data": questions
        })

class SubmitInterviewView(APIView):
    # This will handle POST /api/submit-answer
    def post(self, request):
        # Allow unauthorized for simple demo if needed, but normally use request.user
        data = {
            "interview_type": request.data.get("interview_type", "General"),
            "score": request.data.get("score", 0),
            "feedback": request.data.get("feedback", "No feedback provided"),
        }
        
        # If user is authenticated, save to DB
        if request.user.is_authenticated:
            interview = Interview.objects.create(
                user=request.user,
                interview_type=data["interview_type"],
                score=data["score"],
                feedback=data["feedback"]
            )
            return Response({"status": "success", "id": interview.id}, status=status.HTTP_201_CREATED)
        
        return Response({"status": "success", "message": "Result received (not saved - non-logged in)"}, status=status.HTTP_200_OK)

class InterviewHistoryView(APIView):
    def get(self, request):
        if not request.user.is_authenticated:
            return Response({"status": "error", "message": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        interviews = Interview.objects.filter(user=request.user).order_by('-created_at')
        serializer = InterviewSerializer(interviews, many=True)
        return Response({"status": "success", "data": serializer.data})
