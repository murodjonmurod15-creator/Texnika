from .views import *
from django.urls import path

urlpatterns = [
    path('', home, name="home"),
    path('add-tex/<int:category_id>/', texnikaga_qoshish, name="texnikaga_qoshish"),

    path('texnika/', texnikani_korish, name="texnikani_korish"),

    path('register/', register, name="register"),

    path('login/', login_user, name="login"),

    path('delete-texnika/<int:texnika_id>/', delete_texnika, name="delete-texnika"),

    path('add-order/', add_order, name="addorder")
]