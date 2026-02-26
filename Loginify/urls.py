from django.urls import path
from . import views

urlpatterns = [
    path("hello/", views.hello, name="hello"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login_view, name="login"),
    path("api/users/", views.get_all_users, name="get_all_users"),
    path("api/users/<str:email>/", views.get_user_by_email, name="get_user_by_email"),
    path("api/users/<str:email>/update/", views.update_user_by_email, name="update_user_by_email"),
    path("api/users/<str:email>/delete/", views.delete_user_by_email, name="delete_user_by_email"),

]