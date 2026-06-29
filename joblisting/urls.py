from rest_framework.routers import DefaultRouter
from .api.viewsets import JobListingViewset

router = DefaultRouter()
router.register(r'job-listing',JobListingViewset,basename='job-listing')

urlpatterns = router.urls