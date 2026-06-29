from rest_framework.routers import DefaultRouter
from .api.viewsets import ResumeViewset

router = DefaultRouter()
router.register(r'resume',ResumeViewset,basename='resume')

urlpatterns = router.urls