from django.apps import AppConfig


class BaseConfig(AppConfig):
    name = 'app.base'
    
    def ready(self):
        import app.base.utils