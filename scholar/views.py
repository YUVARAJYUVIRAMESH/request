# api/views.py
# from rest_framework import viewsets
# from .models import Student
# from .serializer import StudentSerializer

# class StudentViewSet(viewsets.ModelViewSet):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
from rest_framework import viewsets
from .models import NSP
from .serializer import NSPRecordSerializer
from rest_framework.permissions import IsAuthenticated
class NSPRecordViewSet(viewsets.ModelViewSet):
    queryset = NSP.objects.all()
    serializer_class = NSPRecordSerializer

    def perform_create(self, serializer):
        serializer.save(uploaded_by=self.request.user)

