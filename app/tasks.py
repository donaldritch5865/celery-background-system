from app.celery_app import celery_app
import time

@celery_app.task
def heavy_task(x, y):
    time.sleep(10)
    return x + y
