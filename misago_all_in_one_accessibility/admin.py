import logging
import requests
from urllib.parse import urlparse

from django import forms
from django.contrib import admin, messages
from django.shortcuts import redirect
from django.urls import path, reverse
from django.utils.translation import pgettext, pgettext_lazy

from .apps import AIOA_DEFAULTS
from .models import AllinOneAccessibility, ICON_CHOICES, AIOA_ICON_SIZE_CHOICES
from .forms import IconSelectWidget, IconSizeSelectWidget

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────────────────
# Shared ModelForm (used by both Django admin and Misago admincp)
# ─────────────────────────────────────────────────────────────────

class AllinOneAccessibilityForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        icon_value = (
            self.initial.get("aioa_icon_type")
            or (self.instance.aioa_icon_type if self.instance.pk else "aioa-icon-type-1")
        )
        icon_url = dict(ICON_CHOICES).get(icon_value, "")
        self.fields["aioa_icon_type"].widget = IconSelectWidget(choices=ICON_CHOICES)
        self.fields["aioa_icon_size"].widget = IconSizeSelectWidget(
            choices=AIOA_ICON_SIZE_CHOICES,
            icon_url=icon_url,
        )

    class Meta:
        model  = AllinOneAccessibility
        fields = "__all__"


# ─────────────────────────────────────────────────────────────────
# Django /admin/ registration
# ─────────────────────────────────────────────────────────────────

class AllinOneAccessibilityAdmin(admin.ModelAdmin):
    form = AllinOneAccessibilityForm

    fieldsets = (
        (None, {
            "fields": (
                "aioa_color_code",
                "enable_widget_icon_position",
                "to_the_right_px",
                "to_the_right",
                "to_the_bottom_px",
                "to_the_bottom",
                "aioa_place",
                "aioa_size",
                "aioa_icon_type",
                "enable_icon_custom_size",
                "aioa_size_value",
                "aioa_icon_size",
            )
        }),
    )

    class Media:
        js  = (
            "misago_all_in_one_accessibility/js/aioa_accessibility.js",
            "misago_all_in_one_accessibility/js/aioa_icon_sync.js",
        )
        css = {"all": ("misago_all_in_one_accessibility/css/aioa_admin.css",)}

    def has_add_permission(self, request):
        return not AllinOneAccessibility.objects.exists()

    def changelist_view(self, request, extra_context=None):
        obj = AllinOneAccessibility.objects.first()
        if obj:
            return redirect(
                reverse(
                    "admin:misago_all_in_one_accessibility_allinoneaccessibility_change",
                    args=(obj.pk,),
                )
            )
        return super().changelist_view(request, extra_context)

    def save_model(self, request, obj, form, change):
        obj.save()
        _sync_to_api(request, obj)


admin.site.register(AllinOneAccessibility, AllinOneAccessibilityAdmin)


# ─────────────────────────────────────────────────────────────────
# Misago /admincp/ integration
# Misago discovers this class automatically by scanning every
# installed app's .admin module for MisagoAdminExtension.
# ─────────────────────────────────────────────────────────────────

def _aioa_settings_view(request):
    """Misago admincp settings view for All in One Accessibility."""
    from misago.admin.views import render as misago_render

    obj, created = AllinOneAccessibility.objects.get_or_create(pk=1, defaults=AIOA_DEFAULTS)
    if created:
        logger.info("[AIOA] Settings row created with defaults by admincp view.")

    if request.method == "POST":
        form = AllinOneAccessibilityForm(request.POST, instance=obj)
        if form.is_valid():
            saved = form.save()
            _sync_to_api(request, saved)
            messages.success(
                request,
                pgettext("admin aioa", "Accessibility widget settings have been saved."),
            )
            return redirect(request.path_info)
    else:
        form = AllinOneAccessibilityForm(instance=obj)

    return misago_render(
        request,
        "misago_all_in_one_accessibility/misago_admin/settings.html",
        {"form": form, "settings": obj},
    )


def _sync_to_api(request, obj):
    """Push updated widget settings to Skynet API (non-fatal on failure)."""
    domain     = urlparse(request.build_absolute_uri())
    domain_url = f"{domain.scheme}://{domain.hostname}"

    data = {
        "u":                         domain_url,
        "widget_color_code":         obj.aioa_color_code,
        "is_widget_custom_position": int(obj.enable_widget_icon_position),
        "is_widget_custom_size":     int(obj.enable_icon_custom_size),
        "widget_icon_type":          obj.aioa_icon_type,
        "widget_size":               1 if obj.aioa_size == "oversize" else 0,
    }

    if not obj.enable_widget_icon_position:
        data.update({
            "widget_position_top":    None,
            "widget_position_right":  None,
            "widget_position_bottom": None,
            "widget_position_left":   None,
            "widget_position":        obj.aioa_place,
        })
    else:
        pos = {"top": None, "right": None, "bottom": None, "left": None}
        if obj.to_the_right == "to_the_left":
            pos["left"]  = obj.to_the_right_px
        else:
            pos["right"] = obj.to_the_right_px
        if obj.to_the_bottom == "to_the_top":
            pos["top"]    = obj.to_the_bottom_px
        else:
            pos["bottom"] = obj.to_the_bottom_px
        data.update({f"widget_position_{k}": v for k, v in pos.items()})
        data["widget_position"] = ""

    if not obj.enable_icon_custom_size:
        data.update({
            "widget_icon_size":        obj.aioa_icon_size,
            "widget_icon_size_custom": 0,
        })
    else:
        data.update({
            "widget_icon_size":        "",
            "widget_icon_size_custom": obj.aioa_size_value,
        })

    try:
        requests.post(
            "https://ada.skynettechnologies.us/api/widget-setting-update-platform",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=10,
        )
    except Exception as exc:
        logger.warning("[AIOA] API sync failed: %s", exc)


class MisagoAdminExtension:
    def register_urlpatterns(self, urlpatterns):
        urlpatterns.namespace("aioa-accessibility/", "aioa_accessibility")
        urlpatterns.patterns(
            "aioa_accessibility",
            path("", _aioa_settings_view, name="index"),
        )

    def register_navigation_nodes(self, site):
        site.add_node(
            name=pgettext_lazy("admin node", "Accessibility"),
            description=pgettext_lazy(
                "admin node",
                "Configure the All in One Accessibility widget.",
            ),
            icon="fa fa-universal-access",
            after="plugins:index",
            namespace="aioa_accessibility",
        )
