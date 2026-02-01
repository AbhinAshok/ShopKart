from django.urls import path
from . import views


urlpatterns = [
    path('features/',views.display_features,name='features'),
]
