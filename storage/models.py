from django.db import models
from django.conf import settings
import os
from django.core.exceptions import ValidationError
from django.utils.text import slugify

class Folder(models.Model):
    folder_owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="folders")
    folder_name = models.CharField(max_length=255)
    folder_created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('folder_owner', 'folder_name')
        ordering = ['-folder_created_at']
        
    def __str__(self):
        return self.folder_name
    

def validate_file_extension(value):
    allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in allowed_extensions:
        raise ValidationError('Unsupported file type')

def user_folder_file_upload_path(instance, filename):
    folder_slug = slugify(instance.folder.folder_name)
    # return f"user_{instance.file_owner.username}/folder_{instance.folder.folder_name}/{filename}"
    return f"user_{instance.file_owner.id}/folder_{folder_slug}/{filename}"
    

class File(models.Model):
    file_owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="files")
    folder = models.ForeignKey(Folder, on_delete=models.CASCADE, related_name="files")
    file = models.FileField(upload_to=user_folder_file_upload_path, validators=[validate_file_extension])
    original_file_name = models.CharField(max_length=255)
    file_uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-file_uploaded_at']
        unique_together = ('folder', 'original_file_name')

    def save(self, *args, **kwargs):
        if not self.original_file_name:
            # self.original_file_name = self.file.name
            self.original_file_name = os.path.basename(self.file.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.original_file_name
    
    