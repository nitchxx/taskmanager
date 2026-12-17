
from django.urls import path
from . import api_views

urlpatterns = [
    path('signup/', api_views.signup_api, name='signup_api'),
    path('login/', api_views.login_api, name='login_api'),
]
