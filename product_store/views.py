from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from accounts.permissions import IsAdminOrReadOnly

from product_store.models import Product
from product_store.serializers import ProductSerializer

# Create your views here.

class ProductListCreateView(APIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[IsAdminOrReadOnly]

  def get(self,request):

    qs=Product.objects.all()

    serializer_instance=ProductSerializer(qs,many=True)

    return Response(serializer_instance.data)

  
  def post(self,request):

    form_data=request.data

    serializer_instance=ProductSerializer(data=form_data)

    if serializer_instance.is_valid():

      serializer_instance.save()

      return Response(serializer_instance.data)

    else:

      return Response(serializer_instance.errors)


class ProductRetrieveUpdateDeleteView(APIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAdminUser]

  def get(self,request,pk=None):
    
    qs=get_object_or_404(Product,id=pk)

    self.check_object_permissions(request,qs)

    serializer_instance=ProductSerializer(qs)

    return Response(serializer_instance.data)
  
  def put(self,request,pk=None):

    form_data=request.data

    qs=get_object_or_404(Product,id=pk)

    self.check_object_permissions(request,qs)

    serializer_instance=ProductSerializer(data=form_data,instance=qs)

    if serializer_instance.is_valid():

      serializer_instance.save()

      return Response(serializer_instance.data)

    else:

      return Response(serializer_instance.errors)
  
  def delete(self,request,pk=None):
    
    qs=get_object_or_404(Product,id=pk)

    self.check_object_permissions(request,qs)

    qs.delete()

    return Response({"message":"record deleted.."})







    

    