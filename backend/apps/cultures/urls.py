from rest_framework.routers import DefaultRouter
from .views import CultureViewSet

router = DefaultRouter()
router.register("", CultureViewSet, basename="culture")

urlpatterns = router.urls