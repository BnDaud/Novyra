from django.shortcuts import render
from .models import User , Portfolio ,Blog , NovyraSettings
from .serial import UserSerial ,  PortfolioSerial , BlogSerial , NovyrasettingSerial
# Create your views here.
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view



class UserView(ModelViewSet):
    
    serializer_class = UserSerial
    queryset = User.objects.all()
    
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data = request.data)
        if serializer.is_valid():
        #print({"request data": request.data , "serializer":serializer} )
        
            return super().create(request, *args, **kwargs)
        else:
            # Return error response if serializer is invalid
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PortfolioView(ModelViewSet):
    queryset = Portfolio.objects.all()[:5]
    serializer_class = PortfolioSerial
    
class BlogView(ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerial
    

class Metadataview(ModelViewSet):
    queryset = NovyraSettings.objects.all()
    serializer_class = NovyrasettingSerial

@api_view(["GET"])
def getTotal(req):
    blogs = Blog.objects.count()
    portfolio = Portfolio.objects.count()
    user = User.objects.count()
   
    
    return Response({"TotalBlogs": blogs ,"TotalPortfolio": portfolio , "TotalUsers":user,
                     } , status=status.HTTP_200_OK)


