
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.book.models import Author

class AuthorListApiView(APIView):

    def get(self, request):
        # id, name
        author_data = []
        authors = Author.objects.all()

        for author in authors:
            author_data.append({
                "id": author.id,
                "name": author.name,
                "id_died": author.is_dead,
            })
        data = {
            "message": "ok",
            "status": "backenddan salomlar",
            "authors": author_data
        }
        return Response(data, status=status.HTTP_200_OK)
    
