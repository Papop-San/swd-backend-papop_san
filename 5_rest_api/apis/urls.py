from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apis.views.v1.school import SchoolViewSet 
from apis.views.v1.teacher import TeacherViewSet  
from apis.views.v1.student import StudentViewSet  
from apis.views.v1.classroom import ClassRoomViewSet  

router = DefaultRouter()
router.register(r'schools', SchoolViewSet, basename='school')
router.register(r'teachers', TeacherViewSet, basename='teacher')
router.register(r'students', StudentViewSet, basename='student')
router.register(r'classrooms', ClassRoomViewSet, basename='classroom')

urlpatterns = [
    path('v1/', include(router.urls)),
]
