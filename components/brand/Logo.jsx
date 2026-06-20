import React from 'react';

/**
 * Atender Logo — renders the correct wordmark or emblem variant for a given
 * surface, with the right asset path. Because the logo files live alongside the
 * design system, pass `basePath` pointing at the directory that contains
 * `assets/` (e.g. "../" from a card, "" from project root, or the copied
 * "_ds/<folder>/" path in a consuming project).
 */
export function Logo({
  kind = 'wordmark',
  surface = 'light',
  height = 32,
  basePath = '',
  style = {},
  alt = 'Atender',
  ...rest
}) {
  // surface → asset color variant.
  // Wordmark is ink on light, white on any dark/photo surface (never lime).
  // The emblem (the :D) keeps the lime variant on ink — that's the smile.
  const wordmarkVariant = surface === 'light' ? 'dark' : 'white';
  const emblemVariant = surface === 'light' ? 'dark' : surface === 'photo' ? 'white' : 'lime';
  const file =
    kind === 'emblem'
      ? `assets/logos/emblem-${emblemVariant}.png`
      : `assets/logos/wordmark-${wordmarkVariant}.svg`;
  return (
    <img
      src={`${basePath}${file}`}
      alt={alt}
      style={{ height, width: 'auto', display: 'block', ...style }}
      {...rest}
    />
  );
}
