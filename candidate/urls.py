from rest_framework.routers import DefaultRouter
from .api.viewsets import CandidateViewset

router = DefaultRouter()
router.register(r'candidate',CandidateViewset,basename='candidate')

urlpatterns = router.urls