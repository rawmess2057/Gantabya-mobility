from rest_framework import viewsets, filters, permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import Bike, SiteStatistic, TestRideBooking, TestRideLocation,FAQ, BlogPost, ContactMessage, NewsletterSubscriber, Testimonial
from .serializers import (BikeSerializer, TestRideBookingSerializer, TestRideLocationSerializer, BlogPostSerializer, FAQSerializer, ContactMessageSerializer, NewsletterSubscriberSerializer, TestimonialSerializer, SiteStatisticSerializer)
from django.core.mail import send_mail


# create your views here

class BikeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Bike.objects.all().order_by('position')
    serializer_class = BikeSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'category__slug']
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'position']

class TestRideLocationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TestRideLocation.objects.filter(is_active=True)
    serializer_class = TestRideLocationSerializer

class TestRideBookingViewSet(viewsets.ModelViewSet):
    queryset = TestRideBooking.objects.all() 
    serializer_class = TestRideBookingSerializer
    permission_classes = [permissions.AllowAny]

    #def get_queryset(self):
    #   return TestRideBooking.objects.filter(user=self.request.user)

    #def perform_create(self, serializer):
    #   serializer.save(user=self.request.user)

class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BlogPost.objects.all().order_by('-created_at')
    serializer_class = BlogPostSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'content']


class FAQViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FAQ.objects.all().order_by('order')
    serializer_class = FAQSerializer
    permission_classes = [permissions.AllowAny]

class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer   
    permission_classes = [permissions.AllowAny] 

    def perform_create(self, serializer):
        instance = serializer.save()
        send_mail(
            subject=f"New Contact Message from {instance.name}",
            message=instance.message,
            from_email=instance.email,
            recipient_list=['admin@example.com'],
            fail_silently=False
        )
class NewsletterViewSet(viewsets.ModelViewSet):
    queryset = NewsletterSubscriber.objects.all()
    serializer_class = NewsletterSubscriberSerializer
    permission_classes = [permissions.AllowAny]

class SiteStatisticViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SiteStatistic.objects.all()
    serializer_class = SiteStatisticSerializer

class TestimonialViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer    