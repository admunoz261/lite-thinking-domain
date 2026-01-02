from django.apps import AppConfig

class CoreDomainConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core_domain'
    verbose_name = "Business Domain" # Nombre legible en el admin