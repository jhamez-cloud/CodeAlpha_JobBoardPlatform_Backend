from config.viewsets import StandardViewset
from joblisting.serializers import JobListingReadSerializer,JobListingWriteSerializer
from joblisting.models import JobListing

class JobListingViewset(StandardViewset):
    queryset = JobListing.objects.all()

    def get_serializer_class(self):
        if self.action in ["list","retrieve"]:
            return JobListingReadSerializer
        return JobListingWriteSerializer