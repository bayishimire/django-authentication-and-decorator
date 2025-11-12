from django.urls import path,include    
from rest_framework.routers import DefaultRouter
from .views import view_primary,view_seconary,view_student

from rest_framework .authtoken.views import obtain_auth_token


router=DefaultRouter()
router.register(r'primary',view_primary,basename='primary')
router.register(r'secondary',view_seconary,basename='secondary')
router.register(r'student',view_student,basename='sstudent')

urlpatterns = [
    
    path('',include(router.urls)),
    path('token/',obtain_auth_token,name='ObtainAuthToken')
]
