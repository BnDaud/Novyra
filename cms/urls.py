from rest_framework.routers import DefaultRouter

from .views import UserView , PortfolioView , BlogView , getTotal , Metadataview
from django.urls import path , include
routes = DefaultRouter()
routes.register("user", UserView , basename="users")
routes.register("portfolio",PortfolioView , basename="portfolio")
routes.register("blogs", BlogView, basename="Blogs")
routes.register("metadata", Metadataview , basename="metadata")


urlpatterns = [
    path("gettotal" , view=getTotal , name= "gettotal")
    
]+ routes.urls