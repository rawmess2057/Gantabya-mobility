from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_booking_email(booking_id):
    send_mail(
        'Test Ride Confirmed',
        'Your test ride has been booked!',
        'from@gantabya.com',
        ['customer@email.com'],
    )