from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from apis.models import Classroom
from apis.serializers import ClassroomListSerializer, ClassroomDetailSerializer
from apis.filters import ClassroomFilter


class ClassRoomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()
    serializer_class = ClassroomDetailSerializer  

    # Filter / Search
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = ClassroomFilter

    search_fields = [
        'year',
        'slash',
        'classroom_name',
        'teachers__first_name',
        'teachers__last_name',
        'students__first_name',
        'students__last_name',
    ]

    # function mg format
    def get_serializer_class(self):
        if self.action == 'list':
            return ClassroomListSerializer
        return ClassroomDetailSerializer  

    # GET 
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "status": "success",
            "data": serializer.data
        })

    # GET
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            "status": "success",
            "data": serializer.data
        })

    # POST /api/classrooms/
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # PATCH 
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    # DELETE
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        classroom_id = instance.classroom_id
        instance.delete()
        return Response(
            {"message": f"Classroom with id {classroom_id} has been deleted."},
            status=status.HTTP_200_OK
        )

    # Custom Action
    @action(detail=False, methods=['get'], url_path='details')
    def details(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        result = []
        for classroom in queryset:
            students_in_class = classroom.student_set.all() 
            teachers_in_class = classroom.teachers.all() 
            section_data = {
                "classroom_id": classroom.classroom_id,
                "classroom_name": classroom.classroom_name,
                "school_name": classroom.school.school_name,
                "teachers": [
                    {
                        "first_name": t.first_name,
                        "last_name": t.last_name,
                    } for t in teachers_in_class  
                ],
                "students": [
                    {
                        "student_id": s.student_id,
                        "first_name": s.first_name,
                        "last_name": s.last_name,
                    } for s in students_in_class
                ],
            }
            result.append(section_data)

        return Response({
            "status": "success",
            "data": result
        })
