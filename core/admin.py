from django.contrib import admin
from .models import (
    User, BikeCategory, Bike, BikeImage, BikeFeature, 
    TestRideLocation, TestRideBooking, BlogCategory, 
    BlogPost, FAQ, ContactMessage, NewsletterSubscriber, 
    SiteStatistic, Testimonial)

class BikeImageInline(admin.TabularInline):
    model = BikeImage
    extra = 1

class BikeFeatureInline(admin.StackedInline):
    model = BikeFeature
    can_delete = False

@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available', 'is_featured')
    list_filter = ('category', 'is_available', 'is_featured')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [BikeFeatureInline, BikeImageInline]

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_date', 'is_published')
    list_filter = ('category', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'category', 'featured_image', 'excerpt', 'content', 'author', 'published_date', 'is_published')
        }),
        ('SEO Optimization', {
            'fields': ('seo_title', 'seo_description'),
            'classes': ('collapse',),
        }),
    )

@admin.register(TestRideBooking)
class TestRideBookingAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'bike', 'location', 'preferred_date', 'status')
    list_filter = ('status', 'preferred_date')
    search_fields = ('full_name', 'email', 'phone_number')

admin.site.register([
    User, BikeCategory, TestRideLocation, BlogCategory, 
    FAQ, ContactMessage, NewsletterSubscriber, 
    SiteStatistic, Testimonial
])




