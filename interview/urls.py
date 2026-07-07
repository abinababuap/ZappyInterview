from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    CandidateViewSet,
    InterviewViewSet,
    dashboard,
)

router = DefaultRouter()
router.register("candidates", CandidateViewSet)
router.register("interviews", InterviewViewSet)

urlpatterns = [
    path("dashboard/", dashboard, name="dashboard"),
]

urlpatterns += router.urls