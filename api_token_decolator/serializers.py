from rest_framework import serializers
from .models import primary,secondary,student





class serializers_primary(serializers.ModelSerializer):
    class Meta:
        model=primary
        fields='__all__'
        
    
        
        
        
        
class serializers_secondary(serializers.ModelSerializer):
    class Meta:
        model=secondary
        fields='__all__'
        
        
        
        
class serializers_student(serializers.ModelSerializer):
    class Meta:
        model=student
        fields='__all__'