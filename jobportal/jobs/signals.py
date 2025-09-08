from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Application

@receiver(post_save, sender=Application)
def send_application_email(sender, instance, created, **kwargs):
    if created:
        subject = f"Application Submitted for {instance.job.title}"
        message = (
            f"Hi {instance.applicant.username},\n\n"
            f"Your application for '{instance.job.title}' at {instance.job.company} "
            f"has been submitted successfully.\n\n"
            "Thank you for applying!"
        )
        send_mail(
            subject,
            message,
            "no-reply@jobportal.com",   # FROM (you can change in settings.py)
            [instance.applicant.email], # TO
            fail_silently=False,
        )
