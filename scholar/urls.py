# # api/urls.py
# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import StudentViewSet

# router = DefaultRouter()
# router.register('students', StudentViewSet)

# urlpatterns = [
#     path('', include(router.urls)),
# ]
# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import NSPRecordViewSet

# router = DefaultRouter()
# router.register(r'nsprecords', NSPRecordViewSet)

# urlpatterns = [
#     path('', include(router.urls)),
# ]




from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NSPRecordViewSet

router = DefaultRouter()
router.register(r'', NSPRecordViewSet)   # This registers at the root of scholar/urls.py

urlpatterns = [
    path('', include(router.urls)),
]
