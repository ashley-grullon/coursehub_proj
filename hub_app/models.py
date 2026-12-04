from django.db import models
from django.contrib.auth.models import User


class WeeklyTopic(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    week_number = models.IntegerField()
    title = models.CharField(max_length=200)
    pdf_file = models.FileField(upload_to='weekly_pdfs/')

    def __str__(self):
        return f"Week {self.week_number}: {self.title}"


class CodeExample(models.Model):
    title = models.CharField(max_length=200)
    preview_image = models.CharField(max_length=200)
    effect_type = models.CharField(max_length=100)
    caption_text = models.CharField(max_length=200)
    code_snippet = models.TextField()

    def __str__(self):
        return self.title


class Folder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class CodeFile(models.Model):
    folder = models.ForeignKey(Folder, on_delete=models.CASCADE)
    file_name = models.CharField(max_length=200)
    code_file = models.FileField(upload_to='code_files/')

    def __str__(self):
        return self.file_name


class GradeEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50)
    score_earned = models.FloatField()
    max_points = models.FloatField()

    def __str__(self):
        return f"{self.title} ({self.category})"
