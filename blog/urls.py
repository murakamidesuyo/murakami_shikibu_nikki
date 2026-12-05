from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),                                        #20261116 shogo add
    path('blog/detail/<int:pk>',  views.DetailBlog.as_view(), name='detail-blog'),   #20261106 shogo add
    path('blog/create',  views.CreateBlog.as_view(), name='create-blog'),            #20261106 shogo add
    path('blog/delete/<int:pk>',  views.DeleteBlog.as_view(), name='delete-blog'),   #20261106 shogo add
    path('blog/update/<int:pk>',  views.UpdateBlog.as_view(), name='update-blog'),   #20261106 shogo add
]

