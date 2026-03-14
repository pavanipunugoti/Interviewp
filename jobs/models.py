from django.db import models

class Job(models.Model):
    job_title = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    skills_required = models.TextField()
    salary_range = models.CharField(max_length=100)
    job_url = models.URLField(max_length=500)

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"
