from django.urls import path
# from .views import index
from . import views 

urlpatterns = [
    path("",views.index, name="index"),
    path("about.html",views.fuckRahul, name="indexOne"),
    path("news.html",views.news, name="news"),
    path("contact.html",views.fuckRahulBySuraj, name="contactOne"),
    path("from.html",views.register, name="contact"),
    path("successful.html",views.successful, name="success"),
    path("login.html",views.login, name="login"),
]