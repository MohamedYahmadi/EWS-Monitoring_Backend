# early_warning/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, CaseRecordViewSet, InterventionPlanViewSet, DataIntakeUploadView

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'cases', CaseRecordViewSet)
router.register(r'interventions', InterventionPlanViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('intake/upload/', DataIntakeUploadView.as_view(), name='data-intake-upload'),
]