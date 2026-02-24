from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('regulations', views.RegulationViewSet, basename='regulation')
router.register('instructions', views.InstructionViewSet, basename='instruction')

urlpatterns = [path('', include(router.urls))]
