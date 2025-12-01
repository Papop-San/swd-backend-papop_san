import django_filters
from apis.models import Classroom , Student ,Teacher


class ClassroomFilter(django_filters.FilterSet):
    teacher_name = django_filters.CharFilter(field_name="teachers__first_name", lookup_expr="icontains")
    student_name = django_filters.CharFilter(field_name="students__first_name", lookup_expr="icontains")
    year = django_filters.CharFilter(field_name="year", lookup_expr="icontains")
    slash = django_filters.CharFilter(field_name="slash", lookup_expr="icontains")
    classroom_name = django_filters.CharFilter(field_name="classroom_name", lookup_expr="icontains")

    class Meta:
        model = Classroom
        fields = ["teacher_name", "student_name", "year", "slash", "classroom_name", ]


class StudentFilter(django_filters.FilterSet):
    school_name = django_filters.CharFilter(field_name="school__school_name", lookup_expr="icontains")
    classroom_name = django_filters.CharFilter(field_name="classroom__classroom_name", lookup_expr="icontains")
    first_name = django_filters.CharFilter(lookup_expr="icontains")
    last_name = django_filters.CharFilter(lookup_expr="icontains")
    gender = django_filters.CharFilter(lookup_expr="iexact")

    class Meta:
        model = Student
        fields = ["school_name", "classroom_name", "first_name", "last_name", "gender"]

class TeacherFilter(django_filters.FilterSet):
    school_name = django_filters.CharFilter(field_name='school__school_name', lookup_expr='icontains')

    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'gender', 'school_name']