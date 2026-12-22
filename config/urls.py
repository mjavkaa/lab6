from django.urls import include, path
from rest_framework.routers import DefaultRouter
from construction.views import ClientViewSet, ProjectViewSet, WorkViewSet

router = DefaultRouter()
router.register('clients', ClientViewSet)
router.register('projects', ProjectViewSet)
router.register('works', WorkViewSet)

urlpatterns = [path('api/', include(router.urls))]

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns += [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
