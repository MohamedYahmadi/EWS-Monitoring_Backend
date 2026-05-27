# early_warning/views.py
import logging
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny  # We will enforce explicit mock headers for simulation
from .models import Student, CaseRecord, InterventionPlan
from .serializers import StudentSerializer, CaseRecordSerializer, InterventionPlanSerializer

# Track D (Observability): Set up our system logger
logger = logging.getLogger(__name__)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class CaseRecordViewSet(viewsets.ModelViewSet):
    queryset = CaseRecord.objects.all().order_by('-updated_at')
    serializer_class = CaseRecordSerializer


class InterventionPlanViewSet(viewsets.ModelViewSet):
    queryset = InterventionPlan.objects.all().order_by('-created_at')
    serializer_class = InterventionPlanSerializer

    def create(self, request, *args, **kwargs):
        """
        Scenario 2 Failure Injection: Enforce Role-Based Access Control (RBAC).
        We check an incoming custom header to simulate which role is making the request.
        """
        user_role = request.headers.get('X-User-Role', 'OPERATOR')  # Defaults to low-privilege

        # Track B (Security): Block Operators from making intervention choices
        if user_role == 'OPERATOR':
            logger.warning(
                "SECURITY ALERT: Unauthorized access blocked. User with 'OPERATOR' role attempted to create an Intervention Plan.")
            return Response(
                {
                    "error": "Access Denied: Your security profile (OPERATOR) is restricted from updating intervention pathways."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Happy Path for Supervisor or Admin
        logger.info(f"SUCCESS: Intervention Plan created successfully by {user_role}.")
        return super().create(request, *args, **kwargs)


class DataIntakeUploadView(APIView):
    """
    Scenario 1: Data Ingestion and Automated Risk Parsing.
    Simulates parsing incoming rows from the Operator.
    """

    def post(self, request, format=None):
        student_id = request.data.get('student_id')
        absences_raw = request.data.get('absences')
        grade_trend_raw = request.data.get('grade_trend')

        # --- Scenario 1 Failure Injection: Validate data format safely without crashing ---
        try:
            # Attempt to explicitly cast raw data inputs to correct types
            absences = int(absences_raw)
            grade_trend = float(grade_trend_raw)
        except (ValueError, TypeError) as e:
            # Track D (Observability): Record the anomaly with structured traces
            logger.error(
                f"DATA INGESTION ERROR: Malformed input structural parse failure. Input payload: {request.data}. Exception: {str(e)}")
            return Response(
                {
                    "error": "Malformed file or input dataset. Absences must be a whole number and grade trend must be a float decimal."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # --- Happy Path: Find or create student, update metrics ---
        student, created = Student.objects.get_or_create(
            student_id=student_id,
            defaults={'full_name': f"Synthetic Student {student_id}", 'academic_level': '3ème Année'}
        )

        # Get or create a case record block for the student
        case_record, record_created = CaseRecord.objects.get_or_create(student=student)
        case_record.absences_count = absences
        case_record.grade_trend = grade_trend
        case_record.save()  # Triggers our automatic model threshold logic built into Step 2

        logger.info(
            f"DATA INGESTION SUCCESS: Student record updated. Case calculated as risk level: {case_record.risk_status}")

        serializer = CaseRecordSerializer(case_record)
        return Response(serializer.data, status=status.HTTP_200_OK)