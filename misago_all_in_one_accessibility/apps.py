import logging
import threading

from django.apps import AppConfig
from django.db.models.signals import post_migrate

logger = logging.getLogger(__name__)

# ── Canonical defaults (single source of truth) ────────────────────────────
# Imported by admin.py (get_or_create) and the migration.
AIOA_DEFAULTS = {
    "aioa_color_code":             "420083",
    "enable_widget_icon_position": False,
    "to_the_right_px":             20,
    "to_the_right":                "to_the_left",
    "to_the_bottom_px":            20,
    "to_the_bottom":               "to_the_bottom",
    "aioa_place":                  "bottom_right",
    "aioa_size":                   "oversize",
    "aioa_icon_type":              "aioa-icon-type-1",
    "enable_icon_custom_size":     False,
    "aioa_size_value":             50,
    "aioa_icon_size":              "aioa-default-icon",
}


class MisagoAllInOneAccessibilityConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "misago_all_in_one_accessibility"
    verbose_name = "All in One Accessibility"

    def ready(self):
        post_migrate.connect(_ensure_default_settings, sender=self)
        threading.Thread(target=_run_registration, daemon=False).start()


def _ensure_default_settings(sender, **kwargs):
    """
    Called after every `manage.py migrate`.

    Migration 0002 already handles the reset+seed. This signal is a
    safety net for the case where 0002 was already applied on a previous
    run and the DB row was somehow deleted afterward (e.g. manual DELETE).

    It only creates a row when the table is completely empty — it does
    NOT overwrite any values the admin has already saved.
    """
    try:
        from .models import AllinOneAccessibility
        if not AllinOneAccessibility.objects.exists():
            AllinOneAccessibility.objects.create(**AIOA_DEFAULTS)
            logger.info("[AIOA] Default settings row created by post_migrate signal.")
    except Exception as exc:
        logger.warning("[AIOA] Could not ensure default settings: %s", exc)


def _run_registration():
    try:
        from .registration import register_domain_on_install
        register_domain_on_install()
    except Exception as exc:
        logger.warning("[AIOA] Registration error: %s", exc)
