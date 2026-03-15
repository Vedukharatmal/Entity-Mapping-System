from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Course
from .serializers import CourseSerializer


class CourseListCreateAPIView(APIView):

    def get(self, request):

        product_id = request.query_params.get("product_id")

        if product_id:

            from product_course_mapping.models import ProductCourseMapping

            course_ids = ProductCourseMapping.objects.filter(
                product_id=product_id,
                is_active=True
            ).values_list("course_id", flat=True)

            courses = Course.objects.filter(id__in=course_ids)

        else:

            courses = Course.objects.all()

        serializer = CourseSerializer(courses, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CourseDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return None


    def get(self, request, pk):

        course = self.get_object(pk)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course)

        return Response(serializer.data)


    def put(self, request, pk):

        course = self.get_object(pk)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def patch(self, request, pk):

        course = self.get_object(pk)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, pk):

        course = self.get_object(pk)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

        course.delete()

        return Response({"message": "Course deleted"}, status=status.HTTP_204_NO_CONTENT)