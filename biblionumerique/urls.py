from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from gestion.views import AuteurViewSet, LivreViewSet, EmpruntViewSet, accueil

router = routers.DefaultRouter()
router.register(r'auteurs', AuteurViewSet)
router.register(r'livres', LivreViewSet)
router.register(r'emprunts', EmpruntViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', accueil, name='accueil'),
    path('gestion/', include('gestion.urls')),
    path('comptes/', include('comptes.urls', namespace='comptes')),
]
