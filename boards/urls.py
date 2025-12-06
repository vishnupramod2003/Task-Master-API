from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BoardViewSet, ListViewSet, CardViewSet

# 1. Create a Router
router = DefaultRouter()

# 2. Register our ViewSets
# The router will create URLs like /boards/, /boards/5/, /lists/, etc.
router.register(r'boards', BoardViewSet, basename='board')
router.register(r'lists', ListViewSet, basename='list')
router.register(r'cards', CardViewSet, basename='card')

# 3. Add to urlpatterns
urlpatterns = [
    path('', include(router.urls)),
]