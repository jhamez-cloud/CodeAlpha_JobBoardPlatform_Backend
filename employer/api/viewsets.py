from config.viewsets import StandardViewset
from employer.models import Employer
from employer.serializers import EmployerSerializer

class EmployerViewset(StandardViewset):
    queryset = Employer.objects.all()
    serializer_class = EmployerSerializer