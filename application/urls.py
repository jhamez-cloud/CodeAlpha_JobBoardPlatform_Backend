from rest_framework.routers import DefaultRouter
from application.api.viewsets import JobApplicationViewset

router = DefaultRouter()
router.register(r"application",JobApplicationViewset,basename="application")

urlpatterns = router.urls