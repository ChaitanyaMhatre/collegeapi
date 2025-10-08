from rest_framework import generics
from .models import Student
from .serializers import StudentSerializer
from django.db.models import Q

class StudentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        # filter by department
        department = self.request.query_params.get('department')
        if department:
            qs = qs.filter(department__iexact=department)

        # simple search by name or roll_no
        search = self.request.query_params.get('search')
        if search:
            # allow searching numeric roll_no or name substring
            if search.isdigit():
                qs = qs.filter(Q(roll_no=int(search)) | Q(name__icontains=search))
            else:
                qs = qs.filter(name__icontains=search)

        # ordering by roll_no (asc or desc if user passes '-')
        ordering = self.request.query_params.get('ordering')
        if ordering in ['roll_no', '-roll_no']:
            qs = qs.order_by(ordering)

        return qs
