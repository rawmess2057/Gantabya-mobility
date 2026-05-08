from django.db import models
from django.contrib.auth.models import AbstractUser
from django_resized import ResizedImageField
from tinymce.models import HTMLField

class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    is_newsletter = models.BooleanField(default=False)
    preferred_loc = models.CharField(max_length=255, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username

class BikeCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    icon = models.FileField(upload_to='category_icons/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Bike(models.Model):
    category = models.ForeignKey(BikeCategory, on_delete=models.CASCADE, related_name='bikes')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    tagline = models.CharField(max_length=255, blank=True, null=True)
    featured_image = ResizedImageField(size=[800, 600], quality=75, upload_to='bikes/', force_format='WEBP')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    range_km = models.PositiveIntegerField()
    max_speed = models.PositiveIntegerField()
    battery_capacity = models.CharField(max_length=100)
    charging_time = models.CharField(max_length=100)
    motor_type = models.CharField(max_length=100)
    weight = models.CharField(max_length=50, blank=True, null=True)
    features_json = models.JSONField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    view_count = models.PositiveIntegerField(default=0)
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['position', 'name']

    def __str__(self):
        return self.name

class BikeImage(models.Model):
    bike = models.ForeignKey(Bike, on_delete=models.CASCADE, related_name='images')
    image = ResizedImageField(size=[800, 600], quality=75, upload_to='bike_gallery/', force_format='WEBP')
    alt_text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

class BikeFeature(models.Model):
    bike = models.OneToOneField(Bike, on_delete=models.CASCADE, related_name='features')
    range_title = models.CharField(max_length=100, default="Range")
    range_value = models.CharField(max_length=100)
    range_desc = models.TextField()
    range_icon = models.CharField(max_length=100, blank=True)
    perf_title = models.CharField(max_length=100, default="Performance")
    perf_value = models.CharField(max_length=100)
    perf_desc = models.TextField()
    perf_icon = models.CharField(max_length=100, blank=True)
    nepal_title = models.CharField(max_length=100, default="Nepal Context")
    nepal_desc = models.TextField()
    nepal_icon = models.CharField(max_length=100, blank=True)
    safety_title = models.CharField(max_length=100, default="Safety")
    safety_desc = models.TextField()
    safety_icon = models.CharField(max_length=100, blank=True)

class TestRideLocation(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    address = models.TextField()
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class TestRideBooking(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('confirmed', 'Confirmed'), ('completed', 'Completed')]
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    bike = models.ForeignKey(Bike, on_delete=models.CASCADE)
    location = models.ForeignKey(TestRideLocation, on_delete=models.CASCADE)
    preferred_date = models.DateField()
    preferred_time = models.TimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} - {self.bike.name}"

class BlogCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class BlogPost(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(BlogCategory, on_delete=models.CASCADE)
    featured_image = ResizedImageField(size=[1200, 630], quality=80, upload_to='blog/', force_format='WEBP')
    excerpt = HTMLField()
    content = HTMLField()
    author = models.CharField(max_length=100, blank=True, null=True)
    published_date = models.DateField()
    seo_title = models.CharField(max_length=255, blank=True, null=True)
    seo_description = models.TextField(blank=True, null=True)
    is_published = models.BooleanField(default=True)
    view_count = models.PositiveIntegerField(default=0)
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['position', '-published_date']

    def __str__(self):
        return self.title

class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.question

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

class SiteStatistic(models.Model):
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    bike = models.ForeignKey(Bike, on_delete=models.SET_NULL, null=True)
    rating = models.PositiveSmallIntegerField()
    message = models.TextField()
    profile_image = ResizedImageField(size=[200, 200], quality=90, upload_to='testimonials/', blank=True, null=True)
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return f"Review by {self.name}"