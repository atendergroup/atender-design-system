import React from 'react';

/**
 * Atender Tag / Badge — a small pill label. Neutral by default; "lime" is the
 * highlight callout (use once, where nothing else competes for the eye);
 * "accent" tints the text in a supporting color for a single marker.
 */
export function Tag({ children, variant = 'neutral', uppercase = false, style = {}, ...rest }) {
  const base = {
    display: 'inline-flex',
    alignItems: 'center',
    gap: 6,
    fontFamily: 'var(--font-sans)',
    fontWeight: 600,
    fontSize: 12,
    lineHeight: 1,
    padding: '6px 12px',
    borderRadius: 'var(--radius-pill)',
    letterSpacing: uppercase ? '0.06em' : 0,
    textTransform: uppercase ? 'uppercase' : 'none',
    whiteSpace: 'nowrap',
  };
  const variants = {
    neutral: { background: 'var(--off-white)', color: 'var(--ink)', border: '1px solid var(--border-hairline)' },
    solid: { background: 'var(--ink)', color: 'var(--off-white)' },
    lime: { background: 'var(--lime)', color: 'var(--ink)' },
    accent: { background: 'transparent', color: 'var(--coral)', border: '1px solid currentColor' },
  };
  return (
    <span style={{ ...base, ...variants[variant], ...style }} {...rest}>
      {children}
    </span>
  );
}
