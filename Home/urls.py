from django.urls import include, path 


from Home import views


urlpatterns = [
    path('', views.index, name='home'),
    path("signup/",views.signup, name="Sign Up"),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

]