"""djangoproj URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path, re_path, include
from django.views.generic import TemplateView
from django.conf.urls.static import static
from django.conf import settings

# The React single-page app (built into frontend/build). Its index.html is
# copied to djangoapp/templates/index.html; client-side routing then owns
# /dealers, /login, /register, /dealer/:id and /postreview/:id.
spa_view = TemplateView.as_view(template_name="index.html")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('djangoapp/', include('djangoapp.urls')),
    path('', TemplateView.as_view(template_name="Home.html")),
    # Static informational pages (Django templates)
    path('about', TemplateView.as_view(template_name="About.html"),
         name='about'),
    path('contact', TemplateView.as_view(template_name="Contact.html"),
         name='contact'),
    # React SPA routes — serve the built index.html and let the router act
    path('dealers', spa_view, name='spa_dealers'),
    path('login', spa_view, name='spa_login'),
    path('register', spa_view, name='spa_register'),
    re_path(r'^dealer/(?P<id>\d+)$', spa_view, name='spa_dealer'),
    re_path(r'^postreview/(?P<id>\d+)$', spa_view, name='spa_postreview'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
