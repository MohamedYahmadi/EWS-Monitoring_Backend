# early_warning/serializers.py
from rest_framework import serializers
from .models import Student, CaseRecord, InterventionPlan, SystemPolicy


class SystemPolicySerializer(serializers.ModelSerializer):
    """
    Translates System Policy thresholds to/from JSON.
    """
    class Meta:
        model = SystemPolicy
        fields = ['id', 'high_absences_threshold', 'medium_absences_threshold', 'medium_grade_trend_threshold']


class StudentSerializer(serializers.ModelSerializer):
    """
    Translates Student database profiles to/from JSON format.
    """

    class Meta:
        model = Student
        fields = ['student_id', 'full_name', 'academic_level']


class CaseRecordSerializer(serializers.ModelSerializer):
    """
    Translates Case Records (Intake layer) to/from JSON format.
    Includes the nested string representation of the associated student.
    """
    student_details = StudentSerializer(source='student', read_only=True)

    class Meta:
        model = CaseRecord
        fields = ['id', 'student', 'student_details', 'absences_count', 'grade_trend', 'risk_status', 'updated_at']
        read_only_fields = ['risk_status', 'updated_at']  # Automatically calculated by our model save() logic


class InterventionPlanSerializer(serializers.ModelSerializer):
    """
    Translates Intervention Plans to/from JSON format.
    Provides complete visibility over the workflow state for the React timeline components.
    """
    # Pull extra details about the student directly into the JSON for UI efficiency
    student_name = serializers.CharField(source='case_record.student.full_name', read_only=True)
    student_id = serializers.CharField(source='case_record.student.student_id', read_only=True)
    current_risk = serializers.CharField(source='case_record.risk_status', read_only=True)

    class Meta:
        model = InterventionPlan
        fields = [
            'id', 'case_record', 'student_id', 'student_name', 'current_risk',
            'action_planned', 'explanation', 'workflow_state', 'created_at', 'updated_by'
        ]

    def validate_explanation(self, value):
        """
        Enforces a strict requirement from the exam syllabus:
        Supervisors cannot leave short, ambiguous or automated-looking descriptions.
        """
        if len(value.strip().split()) < 5:
            raise serializers.ValidationError(
                "In order to avoid black-box decision making, you must provide a meaningful, "
                "human-readable explanation of at least 5 words justifying this action."
            )
        return value