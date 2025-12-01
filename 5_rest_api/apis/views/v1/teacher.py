from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from apis.models import Teacher
from apis.serializers import TeacherSerializer
from apis.filters import TeacherFilter


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

    # Filter / Search
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = TeacherFilter  
    search_fields = ['first_name', 'last_name', 'gender', 'school__school_name']

    
    #Get All /api/teacher
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "status": "success",
            "data": serializer.data
        })


    #GET
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            "status": "success",
            "data": serializer.data
    })
          

    #POST
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()  
        data = {
            "teacher_id": instance.teacher_id,
            "school": instance.school_id,
            "first_name": instance.first_name,
            "last_name": instance.last_name,
            "gender": instance.gender,

        }
        return Response(data, status=status.HTTP_201_CREATED)
    
    #PUT
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        full_serializer = self.get_serializer(instance)
        return Response({
            "status": "success",
            "data": full_serializer.data
        }, status=status.HTTP_200_OK)


    #DEL
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        teacher_id = instance.teacher_id
        instance.delete()
        return Response(
            {"message": f"Teacher with id {teacher_id} has been deleted."},
            status=status.HTTP_200_OK
    )

    #Details 
    @action(detail=False, methods=['get'], url_path='details')
    def details(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        data = []

        for teacher in queryset:
            # ใช้ related_name="classes"
            classroom_list = [
                f"{c.classroom_id} {c.year}/{c.slash}"
                for c in teacher.classes.all()
            ]
            data.append({
                "teacher_id": teacher.teacher_id,
                "teacher_name": f"{teacher.first_name} {teacher.last_name}",
                "classrooms": classroom_list
            })

        return Response({
            "status": "success",
            "data": data
        })