from rest_framework.routers import DefaultRouter
from .views import WorkoutSuggestionViewSet

router = DefaultRouter()
router.register(r'workouts', WorkoutSuggestionViewSet, basename='workoutsuggestion')

urlpatterns = router.urls
