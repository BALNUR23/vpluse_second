from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('news', views.NewsViewSet, basename='news')
router.register('audit', views.AuditLogViewSet, basename='audit')

urlpatterns = [path('', include(router.urls))]
