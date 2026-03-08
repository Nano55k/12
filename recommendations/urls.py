from django.urls import path, include
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StudentListCreateAPIView, 
    RecommendationRequestDetailAPIView,
    SkillViewSet, 
    RecommendationLetterViewSet
)

router = DefaultRouter()
router.register(r'skills', SkillViewSet)
router.register(r'letters', RecommendationLetterViewSet)

urlpatterns = [
    path('students/', StudentListCreateAPIView.as_view(), name='student-list'),
    path('requests/<int:pk>/', RecommendationRequestDetailAPIView.as_view(), name='request-detail'),
    path('', include(router.urls)), 
]