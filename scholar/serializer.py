# # api/serializers.py
# from rest_framework import serializers
# from .models import Student

# class StudentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Student
#         fields = '__all__'
from rest_framework import serializers
from .models import NSP

class NSPRecordSerializer(serializers.ModelSerializer):
    pending_stage = serializers.SerializerMethodField()

    class Meta:
        model = NSP
        fields = '__all__'

    def get_pending_stage(self, obj):
        return obj.pending_stage()
