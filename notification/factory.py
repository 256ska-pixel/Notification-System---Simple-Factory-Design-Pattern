from .products import *

# COMPLETE THIS CLASS
class NotificationFactory:
    @staticmethod
    def create_notification(type:NotificationType,recipient:str,message:str,sender:str):
        if type==NotificationType.EMAIL:
            return EmailNotification(recipient=recipient, message=message,sender=sender)
        elif type==NotificationType.PUSH:
            return PushNotification(recipient=recipient, message=message,sender=sender)
        elif type==NotificationType.SMS:
            return SmsNotification(recipient=recipient,message=message,sender=sender)
        else:
            raise ValueError('Invalid Notification Type')