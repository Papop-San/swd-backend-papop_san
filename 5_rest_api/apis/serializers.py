from rest_framework import serializers
from .models import School, Teacher, Student, Classroom

# code here
class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = ['school_id', 'school_name', 'address',"updated_at"]

class TeacherSerializer(serializers.ModelSerializer):

    school_name = serializers.CharField(source='school.school_name', read_only=True)
    school = serializers.PrimaryKeyRelatedField(queryset=School.objects.all(), write_only=True)
    school_id = serializers.PrimaryKeyRelatedField(
            queryset=School.objects.all(),  
            source='school',                
            required=False
        )
    class Meta:
        model = Teacher
        fields = ['teacher_id', 'first_name', 'last_name', 'gender', 'school',"school_id" , 'school_name']

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            if kwargs.get('partial', False):
                for field in self.fields.values():
                    field.required = False

class StudentSerializer(serializers.ModelSerializer):
    school_name = serializers.CharField(source='school.school_name', read_only=True)
    school = serializers.PrimaryKeyRelatedField(queryset=School.objects.all(), write_only=True)
    school_id = serializers.PrimaryKeyRelatedField(
            queryset=School.objects.all(),  
            source='school',                
            required=False
        )
    classroom_id = serializers.PrimaryKeyRelatedField(
            queryset=Classroom.objects.all(),  
            source='classroom',
            required=False
    )


    classroom_name = serializers.CharField(source='classroom.classroom_name', read_only=True)
    classroom = serializers.PrimaryKeyRelatedField(queryset=Classroom.objects.all(), write_only=True)

    class Meta:
        model = Student
        fields = [
            'student_id',
            'first_name',
            'last_name',
            'gender',
            'school_id',
            'school',
            'school_name',
            'classroom_id',
            'classroom',
            'classroom_name',
        ]

#Getall 
class ClassroomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = ['classroom_id', 'classroom_name', 'year', 'slash']

# Details
class ClassroomDetailSerializer(serializers.ModelSerializer):
    teachers = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    students = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    school = serializers.PrimaryKeyRelatedField(queryset=School.objects.all())

    class Meta:
        model = Classroom
        fields = ['classroom_id', 'classroom_name', 'year', 'slash', 'school', 'teachers', 'students']
