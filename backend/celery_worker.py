from celery import Celery
from app import create_app
from celery.schedules import crontab

app = create_app()

celery = Celery(
    app.import_name,
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery.conf.update(app.config)

class ContextTask(celery.Task):

    def __call__(self, *args, **kwargs):

        with app.app_context():
            return self.run(*args, **kwargs)

celery.Task = ContextTask

import celery_jobs.export_job
import celery_jobs.remainder
import celery_jobs.monthly_report

celery.conf.beat_schedule = {

    'daily-trek-reminder': {

        'task': 'celery_jobs.remainder.send_trek_reminders',

        'schedule': crontab(hour=8, minute=0)
    },

    'monthly-admin-report': {

        'task': 'celery_jobs.monthly_report.monthly_admin_report',

        'schedule': crontab(day_of_month=1, hour=9, minute=0)
    }
}