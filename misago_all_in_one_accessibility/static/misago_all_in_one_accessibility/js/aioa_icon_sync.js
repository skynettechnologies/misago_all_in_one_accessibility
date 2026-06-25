/**
 * aioa_icon_sync.js
 * =================
 * Icon type and icon size grid interaction for the Misago AIOA settings page.
 *
 * Ported from MoinMoin's aioa_admin.js click-on-label approach.
 * Listening on label click (not radio 'change') is required because the
 * radio input is hidden (opacity:0, pointer-events:none) so 'change' never
 * fires reliably in all browsers when the label is clicked.
 */
document.addEventListener('DOMContentLoaded', function () {
  'use strict';

  // ── Icon Type Grid ──────────────────────────────────────────────────────
  // Selector matches forms.py IconSelectWidget output: label.icon-option
  var iconTypeTiles = Array.from(document.querySelectorAll('.icon-select-wrapper .icon-option'));

  iconTypeTiles.forEach(function (tile) {
    tile.addEventListener('click', function () {
      // 1. Move .selected to clicked tile
      iconTypeTiles.forEach(function (t) { t.classList.remove('selected'); });
      tile.classList.add('selected');

      // 2. Check the hidden radio inside this tile
      var radio = tile.querySelector('input[type="radio"]');
      if (radio) radio.checked = true;

      // 3. Get icon URL from this tile's <img> — sync to all size-grid tiles
      var typeImg = tile.querySelector('img.aioa-icon-img');
      if (!typeImg) return;
      var newSrc = typeImg.src;

      document.querySelectorAll('.icon-size-select-wrapper .aioa-icon-img-size').forEach(function (sizeImg) {
        var sizeTile = sizeImg.closest('.icon-option');
        var px = sizeTile ? sizeTile.getAttribute('data-size') : null;
        sizeImg.src = newSrc;
        if (px) sizeImg.style.cssText = 'width:' + px + 'px;height:' + px + 'px;';
      });
    });
  });

  // Ensure the initially-checked type tile has .selected on page load
  iconTypeTiles.forEach(function (tile) {
    var radio = tile.querySelector('input[type="radio"]');
    if (radio && radio.checked) tile.classList.add('selected');
  });


  // ── Icon Size Grid ──────────────────────────────────────────────────────
  var iconSizeTiles = Array.from(document.querySelectorAll('.icon-size-select-wrapper .icon-option'));

  iconSizeTiles.forEach(function (tile) {
    tile.addEventListener('click', function () {
      iconSizeTiles.forEach(function (t) { t.classList.remove('selected'); });
      tile.classList.add('selected');
      var radio = tile.querySelector('input[type="radio"]');
      if (radio) radio.checked = true;
    });
  });

  // Ensure initially-checked size tile has .selected on page load
  iconSizeTiles.forEach(function (tile) {
    var radio = tile.querySelector('input[type="radio"]');
    if (radio && radio.checked) tile.classList.add('selected');
  });

});
