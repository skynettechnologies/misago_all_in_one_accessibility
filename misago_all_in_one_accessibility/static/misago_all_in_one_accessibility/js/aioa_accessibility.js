/**
 * aioa_accessibility.js
 * =====================
 * Toggle show/hide of sub-panels in the Misago AIOA settings page.
 *
 * Precise Positioning panel: shown only when #id_enable_widget_icon_position is checked.
 * Custom Icon Size panel:     shown only when #id_enable_icon_custom_size is checked.
 *
 * Both toggles default=False in the model, so both sub-panels are HIDDEN on fresh install.
 * Ported from MoinMoin's aioa_admin.js syncPositionPanel / syncSizePanel approach.
 */
document.addEventListener('DOMContentLoaded', function () {
  'use strict';

  // ── Helpers ──────────────────────────────────────────────────────────────
  function getRow(fieldName) {
    // Settings template wraps each field in: <div class="aioa-field field-{name}">
    return document.querySelector('.aioa-field.field-' + fieldName) || null;
  }
  function show(el) { if (el) el.style.display = ''; }
  function hide(el) { if (el) el.style.display = 'none'; }

  // ── Precise Positioning ──────────────────────────────────────────────────
  var posToggle    = document.querySelector('#id_enable_widget_icon_position');
  var positionRow  = getRow('aioa_place');          // standard position dropdown
  var rightPxRow   = getRow('to_the_right_px');     // precise: horiz offset + dir (combined)
  var bottomPxRow  = getRow('to_the_bottom_px');    // precise: vert  offset + dir (combined)

  function syncPositionPanel() {
    if (!posToggle) return;
    if (posToggle.checked) {
      hide(positionRow);
      show(rightPxRow);
      show(bottomPxRow);
    } else {
      show(positionRow);
      hide(rightPxRow);
      hide(bottomPxRow);
    }
  }

  if (posToggle) {
    posToggle.addEventListener('change', syncPositionPanel);
    syncPositionPanel();   // apply correct state on page load
  }

  // ── Custom Icon Size ─────────────────────────────────────────────────────
  var sizeToggle   = document.querySelector('#id_enable_icon_custom_size');
  var iconSizeRow  = getRow('aioa_icon_size');    // standard size selector (hidden when custom ON)
  var sizeValueRow = getRow('aioa_size_value');   // custom px input (hidden when custom OFF)

  function syncSizePanel() {
    if (!sizeToggle) return;
    if (sizeToggle.checked) {
      hide(iconSizeRow);
      show(sizeValueRow);
    } else {
      show(iconSizeRow);
      hide(sizeValueRow);
    }
  }

  if (sizeToggle) {
    sizeToggle.addEventListener('change', syncSizePanel);
    syncSizePanel();   // apply correct state on page load
  }

  // ── Color preview ────────────────────────────────────────────────────────
  var colorInp  = document.querySelector('#id_aioa_color_code');
  var colorPrev = document.querySelector('#aioa-color-preview');
  if (colorInp && colorPrev) {
    colorInp.addEventListener('input', function () {
      colorPrev.style.background = '#' + colorInp.value.replace(/^#/, '');
    });
  }

});
