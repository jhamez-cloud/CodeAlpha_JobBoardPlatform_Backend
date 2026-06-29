from rest_framework.routers import DefaultRouter
from .api.viewsets import EmployerViewset

router = DefaultRouter()
router.register(r'employer',EmployerViewset,basename='employer')

urlpatterns = router.urls