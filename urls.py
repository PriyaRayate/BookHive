from django.urls import path
from login import views
from home import views as h

urlpatterns=[
    # path('login/',views.login,name='login'),
    # path('signup/',views.signup,name='signup')
    path('', views.login, name='login'),            # /login/
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout, name='logout'), #Added this by Siddhi
    path('home/', h.home, name='home'),  # Assuming this is the home page  
]