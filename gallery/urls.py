from django.urls import path
from .views import GalleryView, UploadImageView, DeleteImageView

app_name = "gallery"

urlpatterns = [
    path("", GalleryView.as_view(), name="gallery"),
    path("upload/", UploadImageView.as_view(), name="upload_image"),
    path("delete/<int:pk>/", DeleteImageView.as_view(), name="delete_image"),
]
