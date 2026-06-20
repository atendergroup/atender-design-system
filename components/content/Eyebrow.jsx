import React from 'react';

/**
 * Atender Eyebrow — the small uppercase, tracked caption label that sits above
 * a headline. It is frequently the single accent-colored element on a surface.
 */
export function Eyebrow({ children, color = 'var(--coral)', style = {}, ...rest }) {
  return (
    <div
      style={{
        fontFamily: 'var(--font-sans)',
        fontSize: 'var(--text-caption)',
        fontWeight: 600,
        textTransform: 'uppercase',
        letterSpacing: 'var(--tracking-eyebrow)',
        color,
        ...style,
      }}
      {...rest}
    >
      {children}
    </div>
  );
}
