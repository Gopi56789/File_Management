from . models import Folder, File
from rest_framework import serializers
from django.urls import reverse


class FolderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Folder
        # fields = "__all__"
        fields = ['id', 'folder_name', 'folder_created_at']
        
    def validate_folder_name(self, value):
        user = self.context['request'].user
        if Folder.objects.filter(folder_owner=user, folder_name=value).exists():
            raise serializers.ValidationError("Folder with this name already exists.")
        return value
    
    def create(self, validated_data):
        user = self.context['request'].user
        return Folder.objects.create(folder_owner=user, **validated_data)
    

class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = ["folder", "file"]
        # read_only_fields = ['original_file_name', 'file_uploaded_at']
        extra_kwargs = {
            'folder': {'write_only': True}
        }
        
    def validate_folder(self, folder):
        user = self.context['request'].user
        if folder.folder_owner != user:
            raise serializers.ValidationError(
                "You do not have permission to upload to this folder."
            )
        return folder
    
    def create(self, validated_data):        
        user = self.context['request'].user
        uploaded_file = validated_data['file']
        return File.objects.create(file_owner=user, original_file_name=uploaded_file.name, **validated_data)
        
        
class FileListSerializer(serializers.ModelSerializer):
    download_url = serializers.SerializerMethodField()

    class Meta:
        model = File
        fields = ['id', 'original_file_name', 'download_url', 'file_uploaded_at']

    def get_download_url(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(
            reverse("download-file", args=[obj.id])
        )
