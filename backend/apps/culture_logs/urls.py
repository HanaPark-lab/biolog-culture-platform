from rest_framework.routers import DefaultRouter
from .views import CultureLogViewSet

router = DefaultRouter()
router.register("", CultureLogViewSet, basename="culture-log")

urlpatterns = router.urls