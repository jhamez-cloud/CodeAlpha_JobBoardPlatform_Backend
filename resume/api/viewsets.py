from config.viewsets import StandardViewset
from rest_framework.parsers import MultiPartParser,FileUploadParser
from resume.serializers import ResumeReadSerializer,ResumeWriteSerializer
from resume.models import Resume

class ResumeViewset(StandardViewset):
    queryset = Resume.objects.all()
    parser_classes = [MultiPartParser,FileUploadParser]
    
    def get_serializer_class(self):
        if self.action in ["list","retrieve"]:
            return ResumeReadSerializer
        return ResumeWriteSerializer
    