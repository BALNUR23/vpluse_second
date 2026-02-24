from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('work-schedules', views.WorkScheduleViewSet, basename='work-schedule')
router.register('user-schedules', views.UserScheduleViewSet, basename='user-schedule')
router.register('holidays', views.HolidayViewSet, basename='holiday')

urlpatterns = [path('', include(router.urls))]
