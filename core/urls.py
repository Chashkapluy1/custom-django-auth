from django.urls import path
from .views import RegisterView, LoginView, LogoutView, UserProfileView, OrderListView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('profile/', UserProfileView.as_view()),
    path('orders/', OrderListView.as_view()),
]
