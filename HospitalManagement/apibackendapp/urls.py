from rest_framework import routers
from .import views
router = routers.DefaultRouter()
router.register(r'city', views.CityViewSet)
router.register(r'patient', views.PatientViewSet)
router.register(r'doctor', views.DoctorViewSet) 
router.register(r'specialization', views.SpecializationViewSet)
urlpatterns = router.urls
