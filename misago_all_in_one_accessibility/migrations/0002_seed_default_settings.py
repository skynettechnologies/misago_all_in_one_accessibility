"""
0002_seed_default_settings
──────────────────────────
ALWAYS ensures the singleton row exists with correct default values.

Strategy:
  - DELETE any existing row (pk=1 or first row) — stale old installs
    may have wrong values that were written before defaults were fixed.
  - Re-create with explicit DEFAULTS.

This is safe because:
  - Fresh install  : table is empty, delete is a no-op, create seeds defaults.
  - Upgrade        : old row is removed, new row with correct defaults is written.
    The admin can then customise from a known-good baseline.

The admin settings page is the source of truth going forward.
"""
from django.db import migrations


DEFAULTS = {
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


def reset_to_defaults(apps, schema_editor):
    AllinOneAccessibility = apps.get_model(
        "misago_all_in_one_accessibility", "AllinOneAccessibility"
    )
    # Wipe ALL existing rows (there should only ever be one singleton row).
    AllinOneAccessibility.objects.all().delete()
    # Re-create with known-good defaults.
    AllinOneAccessibility.objects.create(**DEFAULTS)


def reverse_reset(apps, schema_editor):
    AllinOneAccessibility = apps.get_model(
        "misago_all_in_one_accessibility", "AllinOneAccessibility"
    )
    AllinOneAccessibility.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("misago_all_in_one_accessibility", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            reset_to_defaults,
            reverse_code=reverse_reset,
        ),
    ]
