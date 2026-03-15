from rest_framework import serializers
from .models import CourseCertificationMapping


class CourseCertificationMappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = CourseCertificationMapping
        fields = "__all__"


    def validate(self, data):

        course = data.get("course")
        certification = data.get("certification")
        primary_mapping = data.get("primary_mapping")

        # Prevent duplicate mapping
        if CourseCertificationMapping.objects.filter(
            course=course,
            certification=certification
        ).exists():
            raise serializers.ValidationError(
                "This course-certification mapping already exists."
            )

        # Only one primary certification per course
        if primary_mapping:

            existing_primary = CourseCertificationMapping.objects.filter(
                course=course,
                primary_mapping=True
            ).exists()

            if existing_primary:
                raise serializers.ValidationError(
                    "This course already has a primary certification mapping."
                )

        return data