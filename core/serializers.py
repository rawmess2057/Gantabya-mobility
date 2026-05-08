from rest_framework import serializers
from .models import *

class BikeImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BikeImage
        fields = ['image', 'alt_text', 'order']

class BikeFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = BikeFeature
        fields = '__all__'

class BikeSerializer(serializers.ModelSerializer):
    images = BikeImageSerializer(many=True, read_only=True)
    features = BikeFeatureSerializer(read_only=True)
    class Meta:
        model = Bike
        fields = '__all__'

class TestRideLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestRideLocation
        fields = '__all__'

class TestRideBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestRideBooking
        fields = '__all__'

class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = '__all__'

class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = '__all__'

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'

class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = ['id', 'email']

class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = '__all__'

class SiteStatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteStatistic
        fields = '__all__'                