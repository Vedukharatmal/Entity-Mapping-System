from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Certification
from .serializers import CertificationSerializer


class CertificationListCreateAPIView(APIView):

    def get(self, request):

        course_id = request.query_params.get("course_id")

        if course_id:

            from course_certification_mapping.models import CourseCertificationMapping

            certification_ids = CourseCertificationMapping.objects.filter(
                course_id=course_id,
                is_active=True
            ).values_list("certification_id", flat=True)

            certifications = Certification.objects.filter(id__in=certification_ids)

        else:

            certifications = Certification.objects.all()

        serializer = CertificationSerializer(certifications, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = CertificationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CertificationDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Certification.objects.get(pk=pk)
        except Certification.DoesNotExist:
            return None


    def get(self, request, pk):

        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CertificationSerializer(certification)

        return Response(serializer.data)


    def put(self, request, pk):

        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CertificationSerializer(certification, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def patch(self, request, pk):

        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CertificationSerializer(certification, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):

        certification = self.get_object(pk)

        if not certification:
            return Response({"error": "Certification not found"}, status=status.HTTP_404_NOT_FOUND)

        certification.delete()

        return Response({"message": "Certification deleted"}, status=status.HTTP_204_NO_CONTENT)