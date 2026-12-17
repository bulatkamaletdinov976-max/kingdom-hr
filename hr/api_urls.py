from rest_framework.routers import DefaultRouter
from .api_views import KingdomViewSet, KingdomTestViewSet

router = DefaultRouter()
router.register("kingdoms", KingdomViewSet)
router.register("tests", KingdomTestViewSet)
urlpatterns = router.urls
