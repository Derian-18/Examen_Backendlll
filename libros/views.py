from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets
from .models import Libro
from .serializer import LibroSerializer
from .models import Libro

# Create your views here.
class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer

    @action(detail=False, methods=['get'], url_path='autor/(?P<autor>[^/.]+)')
    def nombreAutor(self, request, autor=None):
        libros = Libro.objects.filter(autor=autor)
        serializer = self.get_serializer(libros, many=True)
        return Response(serializer.data)
