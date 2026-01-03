from django.urls import path
from . import views


urlpatterns = [
    path('folders/', views.folders, name='folder-list-create'),
    path('files/', views.upload_file, name='file-list-upload'),
    path('files/<int:id>/download/', views.download_file, name='download-file'),
]