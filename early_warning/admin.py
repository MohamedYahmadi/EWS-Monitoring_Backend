
from django.contrib import admin
from .models import Student, CaseRecord, InterventionPlan

admin.site.register(Student)
admin.site.register(CaseRecord)
admin.site.register(InterventionPlan)