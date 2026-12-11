from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
from documents import views
urlpatterns=[path('',views.dashboard),path('login/',LoginView.as_view(template_name='auth.html',extra_context={'heading':'Sign in'})),path('logout/',LogoutView.as_view()),path('register/',views.register),path('create/',views.create),path('upload/',views.upload),path('doc/<int:pk>/',views.editor,name='editor'),path('doc/<int:pk>/share/',views.share_doc),path('doc/<int:pk>/delete/',views.delete)]
