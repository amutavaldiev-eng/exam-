from django.apps import AppConfig


class EventMenagmentConfig(AppConfig):
    name = 'event_menagment'
    def ready(self):
        from . import signals