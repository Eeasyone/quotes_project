"""
URL configuration for quotes_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from quotes.views import (
    random_quote_view,
    like_quote_view,
    top_quotes_view,
    get_random_quote_json,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', random_quote_view, name='random_quote'),
    path('like/<int:quote_id>/', like_quote_view, name='like_quote'),
    path('top/', top_quotes_view, name='top_quotes'),
    path('api/random/', get_random_quote_json, name='get_random_quote_json'),
]



