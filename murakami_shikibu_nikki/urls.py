"""
URL configuration for murakami_shikibu_nikki project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf.urls import include   #20260525 shogo add
from django.views.generic import RedirectView    #20260813 shogo add

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),    #20261116 shogo add
    path('blog/', include('blog.urls')),    #20261022 shogo add
    path('', include('blog.urls')),    #20260525 shogo add
    # # 存在しないURLに来たら '/' にリダイレクトする
    # path('<path:subpath>', RedirectView.as_view(url='/', permanent=False)),    #20260813 shogo add
]
