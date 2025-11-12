
''' 
from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        import core.signals
from django.apps import AppConfig


class YourAppNameConfig(AppConfig):   
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'FocusFlow'  
    def ready(self):
        from . import signals
        signals.connect_signals()
'''

# core/apps.py
from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        import core.signals  # noqa
