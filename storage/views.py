from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework import status
from . serializer import FolderSerializer, FileSerializer, FileListSerializer
from . models import Folder, File
from rest_framework.permissions import IsAuthenticated
from django.http import FileResponse
from django.shortcuts import get_object_or_404
import mimetypes


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def folders(request):
    """
    GET  : List folders owned by the authenticated user
    POST : Create a new folder for the authenticated user
    """
    
    if request.method == 'POST':
        serializer = FolderSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'GET':
        folders_qs = Folder.objects.filter(folder_owner=request.user)
        serializer = FolderSerializer(folders_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
@api_view(['POST', 'GET'])
@permission_classes([IsAuthenticated])
def upload_file(request):
    """
    POST: Upload a file into a user-owned folder
    GET : List all files uploaded by the authenticated user
    """
    
    if request.method == 'POST':        
        folder_found= Folder.objects.filter(id = request.data['folder'])
        
        if not folder_found.exists():
            return Response({"message":"Folder not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = FileSerializer(data=request.data, context={'request': request})

        if serializer.is_valid():
            file_obj = serializer.save()
            return Response({
                    "message": "File uploaded successfully",
                    "file_id": file_obj.id,
                    "original_file_name": file_obj.original_file_name
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    if request.method == 'GET':
        files = File.objects.filter(file_owner=request.user).select_related("folder").order_by("-file_uploaded_at")
        serializer = FileListSerializer(files, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def download_file(request, id):
    file_obj = get_object_or_404(File, id=id, file_owner=request.user)

    mime_type, _ = mimetypes.guess_type(file_obj.original_file_name)

    return FileResponse(
        file_obj.file.open('rb'),
        as_attachment=True,
        filename=file_obj.original_file_name,
        content_type=mime_type or "application/octet-stream"
    )
