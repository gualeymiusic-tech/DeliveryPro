from app.workers.celery_app import celery_app

@celery_app.task
def send_order_notification(order_id: str, user_id: str):
    print(f"Sending notification for order {order_id} to user {user_id}")
    return True

@celery_app.task
def update_delivery_status(delivery_id: str, status: str):
    print(f"Updating delivery {delivery_id} status to {status}")
    return True
