from django.contrib import admin
from django.urls import path
from enhancer import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('enhance/', views.enhance_photo, name='enhance_photo'),
]
