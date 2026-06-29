from config.viewsets import StandardViewset
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from application.serializers import JobApplicationReadSerializer,JobApplicationWriteSerializer
from application.models import JobApplication

class JobApplicationViewset(StandardViewset):
    queryset = JobApplication.objects.all()
    filter_backends = [DjangoFilterBackend,SearchFilter]
    filterset_fields = ["joblisting__title","candidate__fullname"]
    
    def get_serializer_class(self):
        if self.action in ["list","retrieve"]:
            return JobApplicationReadSerializer
        return JobApplicationWriteSerializer