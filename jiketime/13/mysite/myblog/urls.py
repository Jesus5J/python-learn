from django.urls import path

from . import views

app_name = 'myblog'
urlpatterns = [
    # 映射到views中index方法
    path('', views.index, name='index'),
]