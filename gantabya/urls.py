"""
URL configuration for gantabya project.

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
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from core.views import BikeViewSet, ContactMessageViewSet, TestRideBookingViewSet, TestRideLocationViewSet, BlogPostViewSet, FAQViewSet, NewsletterViewSet, SiteStatisticViewSet, TestimonialViewSet


router = DefaultRouter()
router.register(r'bikes', BikeViewSet, basename='bike')
router.register(r'locations', TestRideLocationViewSet, basename='location')
router.register(r'bookings', TestRideBookingViewSet, basename='booking')
router.register(r'blog-posts', BlogPostViewSet, basename='blogpost')
router.register(r'faq', FAQViewSet, basename='faq')            
router.register(r'contact', ContactMessageViewSet, basename='contact')
router.register(r'newsletter', NewsletterViewSet, basename='newsletter')
router.register(r'site-statistics', SiteStatisticViewSet, basename='sitestatistic')
router.register(r'testimonials', TestimonialViewSet, basename='testimonial')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)), 
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)