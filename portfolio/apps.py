from django.apps import AppConfig


class PortfolioConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "portfolio"

    def ready(self):
        # XAMPP uza MariaDB 10.4: Django 6 presiza 10.11+.
        # Patch ida-ne'e halo Django servisu ho versaun tuan.
        try:
            from django.db.backends.mysql.base import DatabaseWrapper
            from django.db.backends.mysql.features import DatabaseFeatures

            DatabaseWrapper.check_database_version_supported = lambda self: None
            # MariaDB 10.4 la hatene "INSERT ... RETURNING"
            DatabaseFeatures.can_return_columns_from_insert = False
            DatabaseFeatures.can_return_rows_from_bulk_insert = False
        except ImportError:
            pass