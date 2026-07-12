<<<<<<< HEAD
"""zeelmaster URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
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
from rest_framework_nested import routers

admin.site.site_header = "Zeel Master Admin"
admin.site.site_title = "Zeel Master Admin Portal"
admin.site.index_title = "Welcome to Zeel master Portal"

v1_urls = [
    path('', include("master.api.urls")),
]

urlpatterns = [
    path('zmaster/', admin.site.urls),
    path('zmasterapi/', include('rest_framework.urls')),
    path('api/', include([
        path('v1/', include(v1_urls)),
    ])),
    path('', include('master.urls'))
=======
"""zeelmaster URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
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
from rest_framework_nested import routers

admin.site.site_header = "Zeel Master Admin"
admin.site.site_title = "Zeel Master Admin Portal"
admin.site.index_title = "Welcome to Zeel master Portal"

v1_urls = [
    path('', include("master.api.urls")),
]

urlpatterns = [
    path('zmaster/', admin.site.urls),
    path('zmasterapi/', include('rest_framework.urls')),
    path('api/', include([
        path('v1/', include(v1_urls)),
    ])),
    path('', include('master.urls'))
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
]