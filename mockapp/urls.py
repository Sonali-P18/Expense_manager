from django import urls
from django.urls import path
from mockapp import views

urlpatterns = [
    path('',views.home,name='home'),
    path("exp",views.exp,name='exp'),
    path("expcat",views.expcat,name='expcat'),
    path("edit/<int:id>",views.edit,name='edit'),
    path("delete/<int:id>",views.delete,name='delete'),

]

