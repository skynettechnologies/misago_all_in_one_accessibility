"""
middleware.py
-------------
AIOAWidgetMiddleware is kept for BACKWARD COMPATIBILITY only.

As of v1.1.0, the recommended approach is the Django-style template tag:
    Add {{ AIOA_SCRIPT_TAG }} to your Misago base.html before </body>

This middleware is NO LONGER required and does NOT need to be added
to MIDDLEWARE in settings.py. If you have it in your settings from
a previous install (v1.0.0), it is safe to remove it.

The middleware remains importable so existing installs don't break.
"""

import logging

logger = logging.getLogger(__name__)


class AIOAWidgetMiddleware:
    """
    Deprecated: Automatic widget injector via middleware.

    Kept for backward compatibility with v1.0.0 installs.
    New installs should use {{ AIOA_SCRIPT_TAG }} in base.html instead.
    See README.md for updated installation steps.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        logger.warning(
            "[AIOA] AIOAWidgetMiddleware is deprecated as of v1.1.0. "
            "Use {{ AIOA_SCRIPT_TAG }} in your base.html instead. "
            "See the README for updated installation steps."
        )

    def __call__(self, request):
        return self.get_response(request)
