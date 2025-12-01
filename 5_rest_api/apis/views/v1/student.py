from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from apis.models import Student, Classroom
from apis.serializers import StudentSerializer
from apis.filters import StudentFilter

class StudentViewSet(viewsets.ModelViewSet):
     

    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    # Filter / Search
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = StudentFilter

    search_fields = [
        'student_id',
        'first_name',
        'last_name',
        'gender',
        "school__school_name",
        'classroom__classroom_name'
    ]


    #GET All /api/students/
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "status": "success",
            "data": serializer.data
        })

    

    #GET ByID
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
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    
    #PATCH
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    
    #DEL
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        student_id = instance.student_id
        instance.delete()
        
        return Response(
            {"message": f"Student with id {student_id} has been deleted."},
            status=status.HTTP_200_OK)

    #Details
    @action(detail=False, methods=['get'], url_path='details')
    def details(self, request):
        data = []

        # ดึงทุก classroom
        classrooms = Classroom.objects.all()

        for classroom in classrooms:
            students = Student.objects.filter(classroom=classroom)
            student_list = [{"first_name": s.first_name, "last_name": s.last_name} for s in students]

            data.append({
                "classroom_id": classroom.classroom_id,
                "classroom_name": classroom.classroom_name,
                "students": student_list
            })

        return Response({
            "status": "success",
            "data": data
        })

