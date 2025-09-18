from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DeleteView
from .models import Image
from .forms import ImageForm

class GalleryView(ListView):
    model = Image
    template_name = "gallery/gallery_list.html"
    context_object_name = "images"

class UploadImageView(CreateView):
    model = Image
    form_class = ImageForm
    template_name = "gallery/upload_image.html"
    success_url = reverse_lazy("gallery:gallery")

class DeleteImageView(DeleteView):
    model = Image
    template_name = "gallery/confirm_delete.html"
    success_url = reverse_lazy("gallery:gallery")
