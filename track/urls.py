from django.urls import path
from . import views

urlpatterns = [
    path('', views.track_list, name='track_list'),
    path('create/', views.track_create, name='track_create'),
    path('edit/<int:id>/', views.track_edit, name='track_edit'),
    path('delete/<int:id>/', views.track_delete, name='track_delete'),
    path('<int:track>/students/', views.show_students, name='show_students'),
]
