from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from apis.models import School
from apis.serializers import SchoolSerializer

class SchoolViewSet(viewsets.ModelViewSet):
     

    queryset = School.objects.all()
    serializer_class = SchoolSerializer

    # Filter / Search
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['school_name', 'address']  
    search_fields = ['school_name', 'address']  


    #Get All /api/schools/
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "status": "success",
            "data": serializer.data
    })
    

    #Get ByID
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            "status": "success",
            "data": serializer.data
    })
          

    #Post
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()  
        data = {
            "school_name": instance.school_name,
            "address": instance.address,
            "created_at": instance.created_at,
        }
        return Response(data, status=status.HTTP_201_CREATED)
    
    
    #Patch
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            "school_name": serializer.data["school_name"],
            "address": serializer.data["address"],
            "updated_at": serializer.data["updated_at"],
        }
        return Response(data, status=status.HTTP_200_OK)
    
    
    #Del
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        school_id = instance.school_id
        instance.delete()
        return Response(
            {"message": f"School with id {school_id} has been deleted."},
            status=status.HTTP_200_OK
    )
    
    #Details
    @action(detail=False, methods=['get'], url_path='details')
    def details(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        data = []
        for school in queryset:
            data.append({
                "school_id": school.school_id,
                "school_name": school.school_name,
                "address": school.address,
                "created_at": school.created_at,
                "updated_at": school.updated_at,
                "classroom_count": school.classrooms.count(),
                "teacher_count": school.teachers.count(),
                "student_count": school.students.count()
            })
        return Response(data)




