# early_warning/tests.py
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Student, CaseRecord, InterventionPlan

class EarlyWarningLogicTests(TestCase):
    """
    Tests the core Python models and automatic calculation thresholds 
    to ensure compliance with rule-based classification metrics.
    """

    def setUp(self):
        # Create a basic synthetic student profile for testing
        self.student = Student.objects.create(
            student_id="TEST_STD_01",
            full_name="Test Synthetic Student",
            academic_level="3ème Année"
        )

    def test_automatic_high_risk_calculation(self):
        """Tests that more than 5 absences automatically triggers a HIGH risk status."""
        record = CaseRecord.objects.create(
            student=self.student,
            absences_count=7,
            grade_trend=-1.0
        )
        self.assertEqual(record.risk_status, 'HIGH')

    def test_automatic_medium_risk_calculation_by_grades(self):
        """Tests that a grade drop of 2 or more points triggers a MEDIUM risk status."""
        record = CaseRecord.objects.create(
            student=self.student,
            absences_count=1,
            grade_trend=-2.5
        )
        self.assertEqual(record.risk_status, 'MEDIUM')

    def test_dynamic_policy_risk_calculation(self):
        """Tests that changing global SystemPolicy thresholds dynamically changes risk calculation."""
        from .models import SystemPolicy
        policy = SystemPolicy.objects.create(
            high_absences_threshold=10,
            medium_absences_threshold=5,
            medium_grade_trend_threshold=-3.0
        )
        
        # Test student with 8 absences (with default settings this would be HIGH, but now it should be MEDIUM)
        record = CaseRecord.objects.create(
            student=self.student,
            absences_count=8,
            grade_trend=-1.0
        )
        self.assertEqual(record.risk_status, 'MEDIUM')
        
        # Update policy to: High risk if absences > 7
        policy.high_absences_threshold = 7
        policy.save()
        
        # Force re-save to trigger calculation
        record.save()
        self.assertEqual(record.risk_status, 'HIGH')


class EarlyWarningAPITests(APITestCase):
    """
    Tests the API layer endpoints, verifying Scenario 1 and Scenario 2 
    Happy Paths along with their respective Failure Injections.
    """

    def setUp(self):
        # Set up initial records required for endpoint testing
        self.student = Student.objects.create(
            student_id="STD_API_01",
            full_name="API Synthetic Student",
            academic_level="4ème Année"
        )
        self.case_record = CaseRecord.objects.create(
            student=self.student,
            absences_count=6,
            grade_trend=-3.0
        ) # Automatically calculates as HIGH risk

    def test_scenario_1_intake_happy_path(self):
        """Verifies clean, valid data intake updates records correctly."""
        url = reverse('data-intake-upload')
        payload = {
            "student_id": "STD_API_01",
            "absences": 4,
            "grade_trend": -1.5
        }
        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['risk_status'], 'MEDIUM') # 4 absences = Medium Risk

    def test_scenario_1_intake_failure_injection(self):
        """Verifies that malformed data formats are caught safely without crashing the backend loop."""
        url = reverse('data-intake-upload')
        payload = {
            "student_id": "STD_API_01",
            "absences": "NOT_A_NUMBER",  # Malformed string injection
            "grade_trend": -1.5
        }
        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_scenario_2_intervention_authorized_supervisor(self):
        """Verifies an authorized SUPERVISOR role can successfully create intervention workflows."""
        url = reverse('interventionplan-list') # Maps to /api/interventions/
        payload = {
            "case_record": self.case_record.id,
            "action_planned": "Organize peer tutoring sessions",
            "explanation": "The student has missed several technical math classes which explains the drop.",
            "workflow_state": "NEW"
        }
        # Inject the mock supervisor role into the request headers
        response = self.client.post(url, payload, format='json', HTTP_X_USER_ROLE='SUPERVISOR')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_scenario_2_intervention_unauthorized_operator_block(self):
        """Scenario 2 Failure Injection: Verifies an OPERATOR is blocked from creating interventions."""
        url = reverse('interventionplan-list')
        payload = {
            "case_record": self.case_record.id,
            "action_planned": "Unauthorized manipulation attempt",
            "explanation": "This text should be caught and rejected by the permission block layer.",
            "workflow_state": "NEW"
        }
        # Inject the restricted operator role into the headers
        response = self.client.post(url, payload, format='json', HTTP_X_USER_ROLE='OPERATOR')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data['error'], "Access Denied: Your security profile (OPERATOR) is restricted from updating intervention pathways.")