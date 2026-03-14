from django.db import models
from users.models import User

class Interview(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    interview_type = models.CharField(max_length=100)
    score = models.IntegerField()
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.interview_type} - {self.score}"
