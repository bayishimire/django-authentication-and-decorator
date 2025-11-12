from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAdminUser
from .models import primary, secondary, student
from .serializers import serializers_primary, serializers_secondary, serializers_student

@api_view(['POST', 'GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAdminUser])
def function (request):
    if request.method == 'POST':
        # Determine which model to save based on a field in request.data
        model_type = request.data.get('type')  # e.g., "primary", "secondary", "student"

        if model_type == 'primary':
            serializer = serializers_primary(data=request.data)
        elif model_type == 'secondary':
            serializer = serializers_secondary(data=request.data)
        elif model_type == 'student':
            serializer = serializers_student(data=request.data)
        else:
            return Response({"error": "Invalid type field"}, status=400)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

    elif request.method == 'GET':
        # Serialize all models separately
        primary_data = serializers_primary(primary.objects.all(), many=True).data
        secondary_data = serializers_secondary(secondary.objects.all(), many=True).data
        student_data = serializers_student(student.objects.all(), many=True).data

        return Response({
            "primary": primary_data,
            "secondary": secondary_data,
            "student": student_data
        })
