from rest_framework.routers import DefaultRouter
from .views import TeamViewSet, TeamMembershipViewSet

router = DefaultRouter()
router.register(r'teams', TeamViewSet, basename='team')
router.register(r'team-memberships', TeamMembershipViewSet, basename='teammembership')

urlpatterns = router.urls
