from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from auth_app.serializer import RegisterSerializer


@api_view(["POST"])
def user_register(request):
    try:
        print(request.data)
        new_user_serializer_obj = RegisterSerializer(data = request.data)
        if new_user_serializer_obj.is_valid():
            new_user_serializer_obj.save()
            return Response({"message":"user created"}, status = status.HTTP_201_CREATED)
        else:
            return Response({"errors":new_user_serializer_obj.errors}, status = 400)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)