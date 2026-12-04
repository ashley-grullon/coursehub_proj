from django.contrib import admin
from .models import WeeklyTopic, CodeExample, Folder, CodeFile, GradeEntry

admin.site.register(WeeklyTopic)
admin.site.register(CodeExample)
admin.site.register(Folder)
admin.site.register(CodeFile)
admin.site.register(GradeEntry)

