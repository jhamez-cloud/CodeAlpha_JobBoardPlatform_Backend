from config.viewsets import StandardViewset
from candidate.serializers import CandidateSerializer
from candidate.models import Candidate

class CandidateViewset(StandardViewset):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer
