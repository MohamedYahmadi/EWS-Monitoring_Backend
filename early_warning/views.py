# early_warning/views.py
import logging
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny  # We will enforce explicit mock headers for simulation
from .models import Student, CaseRecord, InterventionPlan, SystemPolicy
from .serializers import StudentSerializer, CaseRecordSerializer, InterventionPlanSerializer, SystemPolicySerializer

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


class SystemPolicyViewSet(viewsets.ModelViewSet):
    queryset = SystemPolicy.objects.all()
    serializer_class = SystemPolicySerializer

    def get_queryset(self):
        # Always return or create a single default policy row
        if not SystemPolicy.objects.exists():
            SystemPolicy.objects.create(
                high_absences_threshold=5,
                medium_absences_threshold=3,
                medium_grade_trend_threshold=-2.0
            )
        return SystemPolicy.objects.all()

    def _recalculate_all_case_records(self):
        """
        Loops through all CaseRecord objects in the database and invokes .save() on them.
        This forces them to immediately recalculate their risk status using the new settings.
        """
        records = CaseRecord.objects.all()
        logger.info(f"SYSTEM SYNC: Cascading updates to recalculate risk status for {records.count()} CaseRecord(s)...")
        for record in records:
            record.save()  # Triggers model pre_save/post_save internal logic

    def update(self, request, *args, **kwargs):
        user_role = request.headers.get('X-User-Role', 'OPERATOR')
        if user_role != 'ADMIN':
            logger.warning(
                f"SECURITY ALERT: Unauthorized policy update blocked. User with role '{user_role}' attempted to update system policy.")
            return Response(
                {"error": "Access Denied: Only users with 'ADMIN' privileges can configure system risk thresholds."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Execute standard update logic
        response = super().update(request, *args, **kwargs)

        # Post-update: Trigger synchronous cascading recalculation
        logger.info(f"POLICY CHANGE SUCCESS: System policy thresholds updated by {user_role}. Payload: {request.data}")
        self._recalculate_all_case_records()

        return response

    def create(self, request, *args, **kwargs):
        user_role = request.headers.get('X-User-Role', 'OPERATOR')
        if user_role != 'ADMIN':
            logger.warning(
                f"SECURITY ALERT: Unauthorized policy creation blocked. User with role '{user_role}' attempted to create system policy.")
            return Response(
                {"error": "Access Denied: Only users with 'ADMIN' privileges can configure system risk thresholds."},
                status=status.HTTP_403_FORBIDDEN
            )

        # If policy already exists, update it instead of creating another row
        policy = SystemPolicy.objects.first()
        if policy:
            serializer = self.get_serializer(policy, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            self.perform_update(serializer)
            logger.info(
                f"POLICY CHANGE SUCCESS: System policy thresholds updated by {user_role}. Payload: {request.data}")

            # Post-update hook
            self._recalculate_all_case_records()
            return Response(serializer.data)

        # Fresh creation fallback path if no policy row existed at all
        response = super().create(request, *args, **kwargs)
        logger.info(
            f"POLICY CREATE SUCCESS: System policy thresholds configured by {user_role}. Payload: {request.data}")

        # Post-creation hook
        self._recalculate_all_case_records()
        return response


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