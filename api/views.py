from rest_framework.response import Response
from rest_framework.decorators import api_view
from base.models import Item
from .serializer import Itemserializer


@api_view(['GET'])
def getData(request):
    # person = {"name": "Subhan", "age":25}
    items = Item.objects.all()
    serializer = Itemserializer(items, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def createData(request):
    serializer = Itemserializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer)
