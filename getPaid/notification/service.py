from django.core.mail import send_mail
from .models import Notification


def create_notification(user):
    notification = Notification.objects.create(
        wallet=user.wallet.wallet_number,
        message = f"""
            Hi {user.first_name}Welcome to getpaid!
            your Wallet number is{user.wallet.wallet_number}"
            your alternate wallet number is{user.wallet.wallet_number}
                                       
            Thank you for choosing getpaid!
            """,
        event_type='USER_WALLET_CREATED',
    )
    send_mail(
        subject="Welcome to getpaid",
        message=notification.message,
        from_email='',
        recipient_list=[user.email],
        fail_silently=False,
    )

    notification.is_read=True
    notification.save()


