import os
import json


def aioa_accessibility(request):
    """
    Injects AIOA widget context into every template.

    Compatible with Django 4.0 through 6.x and Python 3.9 through 3.14.

    Returns:
      - AIOA_URL      : complete widget script URL with all settings as query params
      - aioa_settings : the AllinOneAccessibility DB object (or None)

    Usage in your Misago base template (before </body>):
        <script id="aioa-adawidget" src="{{ AIOA_URL }}"></script>

    IMPORTANT: Write the <script> tag directly in your template and place
    {{ AIOA_URL }} only in the src="..." attribute. Do NOT use a pre-built
    script tag variable — Django's template engine escapes HTML in variables,
    which would render the tag as visible text instead of executing it.
    """

    eu_base   = "https://eu.skynettechnologies.com/accessibility/js/all-in-one-accessibility-js-widget-minify.js"
    glob_base = "https://www.skynettechnologies.com/accessibility/js/all-in-one-accessibility-js-widget-minify.js"
    base_url  = glob_base  # safe non-EU default

    # ── 1. Determine EU vs global CDN ─────────────────────────────────────────
    flag_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        ".accessibility_api_called.json",
    )
    try:
        from django.conf import settings as django_settings
        candidate = os.path.join(str(django_settings.BASE_DIR), ".aioa_registered.json")
        if os.path.exists(candidate):
            flag_file = candidate
    except Exception:
        pass

    if os.path.exists(flag_file):
        try:
            with open(flag_file, "r") as f:
                data = json.load(f)
            no_required_eu = 1
            domains = data.get("domains", {})
            if domains:
                no_required_eu = next(iter(domains.values())).get("no_required_eu", 1)
            else:
                no_required_eu = data.get(
                    "no_required_eu",
                    1 if not data.get("in_eu", False) else 0,
                )
            if no_required_eu == 0:
                base_url = eu_base
        except Exception:
            pass

    # ── 2. Load DB settings ───────────────────────────────────────────────────
    aioa_settings = None
    try:
        from .models import AllinOneAccessibility
        aioa_settings = AllinOneAccessibility.objects.first()
    except Exception:
        pass

    # ── 3. Build complete widget URL with all params ──────────────────────────
    #
    # Expected format (exactly as widget JS expects):
    #   ?colorcode=#852369&token=&left=8&top=60&size=oversize&icontype=aioa-icon-type-15&iconsize=25
    #
    # Rules:
    #   - colorcode uses literal # (NOT %23) — widget JS reads it as-is
    #   - token always present, empty string if not set
    #   - position: &position=bottom_right  OR  &left=N&top=N  (precise mode)
    #   - iconsize: CSS class name (standard) OR px number (custom size enabled)

    if aioa_settings:
        color = aioa_settings.aioa_color_code.lstrip("#")
        token = getattr(aioa_settings, "aioa_token", "") or ""

        # colorcode uses literal # — this is what the widget JS expects
        params = f"colorcode=#{color}&token={token}"

        # Position
        if aioa_settings.enable_widget_icon_position:
            # Precise pixel offsets
            if aioa_settings.to_the_right == "to_the_left":
                params += f"&left={aioa_settings.to_the_right_px}"
            else:
                params += f"&right={aioa_settings.to_the_right_px}"
            if aioa_settings.to_the_bottom == "to_the_top":
                params += f"&top={aioa_settings.to_the_bottom_px}"
            else:
                params += f"&bottom={aioa_settings.to_the_bottom_px}"
        else:
            params += f"&position={aioa_settings.aioa_place}"

        # Size
        params += f"&size={aioa_settings.aioa_size}"

        # Icon type
        params += f"&icontype={aioa_settings.aioa_icon_type}"

        # Icon size — px number (custom) or CSS class name (standard)
        if aioa_settings.enable_icon_custom_size:
            params += f"&iconsize={aioa_settings.aioa_size_value}"
        else:
            params += f"&iconsize={aioa_settings.aioa_icon_size}"

        aioa_url = f"{base_url}?{params}"
    else:
        # No DB row yet — widget loads with default purple
        aioa_url = f"{base_url}?colorcode=#420083&token="

    return {
        "AIOA_URL":      aioa_url,
        "aioa_settings": aioa_settings,
    }
