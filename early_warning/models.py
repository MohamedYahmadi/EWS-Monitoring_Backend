# early_warning/models.py
from django.db import models


class Student(models.Model):
    """
    Stores basic synthetic student identifiers.
    Compliance: No real names or confidential records are kept.
    """
    student_id = models.CharField(max_length=50, unique=True, primary_key=True)
    full_name = models.CharField(max_length=100)  # Will use fake names like "Student A"
    academic_level = models.CharField(max_length=50)  # e.g., "3ème Année"

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"


class SystemPolicy(models.Model):
    """
    The Governance & Configuration Layer.
    Allows Admins to dynamically adjust the risk-threshold rules.
    """
    high_absences_threshold = models.IntegerField(default=5)
    medium_absences_threshold = models.IntegerField(default=3)
    medium_grade_trend_threshold = models.FloatField(default=-2.0)

    def __str__(self):
        return f"Policy: High Abs > {self.high_absences_threshold}, Med Abs >= {self.medium_absences_threshold}, Med Grade <= {self.medium_grade_trend_threshold}"


class CaseRecord(models.Model):
    """
    The Data Intake Layer. 
    Stores raw weekly metrics uploaded by the Operator.
    """
    RISK_CHOICES = [
        ('LOW', 'Low Risk'),
        ('MEDIUM', 'Medium Risk'),
        ('HIGH', 'High Risk'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='case_records')
    absences_count = models.IntegerField(default=0)
    grade_trend = models.FloatField(default=0.0)  # Negative numbers mean dropping grades (e.g., -3.5)
    risk_status = models.CharField(max_length=10, choices=RISK_CHOICES, default='LOW')
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        """
        Automated Risk Calculation Logic:
        Reads threshold settings dynamically from SystemPolicy table (using first row),
        or falls back to default values if not populated.
        """
        try:
            policy = SystemPolicy.objects.first()
        except Exception:
            policy = None

        high_abs = policy.high_absences_threshold if policy else 5
        med_abs = policy.medium_absences_threshold if policy else 3
        med_grade = policy.medium_grade_trend_threshold if policy else -2.0

        if self.absences_count > high_abs:
            self.risk_status = 'HIGH'
        elif self.absences_count >= med_abs or self.grade_trend <= med_grade:
            self.risk_status = 'MEDIUM'
        else:
            self.risk_status = 'LOW'

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Record for {self.student.student_id} ({self.risk_status})"


class InterventionPlan(models.Model):
    """
    The Domain & Decision Layer.
    Tracks structural actions handled by Supervisors.
    """
    STATE_CHOICES = [
        ('NEW', 'New Flag'),
        ('IN_REVIEW', 'In Review'),
        ('INTERVENTION', 'Intervention Ongoing'),
        ('FOLLOW_UP', 'Follow Up Phase'),
        ('CLOSED', 'Case Resolved'),
    ]

    case_record = models.ForeignKey(CaseRecord, on_delete=models.CASCADE, related_name='interventions')
    action_planned = models.CharField(max_length=255)
    explanation = models.TextField()  # Mandatory human-readable reasoning field required by syllabus
    workflow_state = models.CharField(max_length=20, choices=STATE_CHOICES, default='NEW')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_by = models.CharField(max_length=100, default='supervisor_user')  # For tracking audit traces

    def __str__(self):
        return f"Plan for {self.case_record.student.student_id} - State: {self.workflow_state}"