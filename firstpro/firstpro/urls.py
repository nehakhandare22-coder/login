from django.contrib import admin
from django.urls import path
from home import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('addname',views.addname),
    path('deleteemp',views.deleteemp),
    path('updateemp',views.updateemp),
    path('searchemp',views.searchemp),
    path('user',views.users),
    path('ulogin',views.ulogin),
    path('ulogout',views.ulogout),
]

