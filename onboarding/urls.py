from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('programs', views.OnboardingProgramViewSet, basename='onboarding-program')
router.register('reports', views.DailyReportViewSet, basename='daily-report')

urlpatterns = [
    path('my/', views.MyOnboardingView.as_view(), name='my-onboarding'),
    path('', include(router.urls)),
]
