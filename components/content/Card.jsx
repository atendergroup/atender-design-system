import React from 'react';

/**
 * Atender Card — a quiet container. "outline" uses a hairline border; "shadow"
 * uses a soft shadow; "soft" uses the off-white fill. Never heavy: no colored
 * left-borders, no glows. Radius defaults to 16px.
 */
export function Card({ children, variant = 'outline', tone = 'onLight', padding = 24, style = {}, ...rest }) {
  const onInk = tone === 'onInk';
  const variants = {
    outline: {
      background: onInk ? 'var(--ink)' : 'var(--white)',
      border: `1px solid ${onInk ? 'var(--border-hairline-on-loud)' : 'var(--border-hairline)'}`,
    },
    shadow: {
      background: 'var(--white)',
      boxShadow: 'var(--shadow-card)',
    },
    soft: {
      background: 'var(--off-white)',
      border: '1px solid var(--border-hairline)',
    },
  };
  return (
    <div
      style={{
        borderRadius: 'var(--radius-l)',
        padding,
        fontFamily: 'var(--font-sans)',
        color: onInk ? 'var(--off-white)' : 'var(--ink)',
        ...variants[variant],
        ...style,
      }}
      {...rest}
    >
      {children}
    </div>
  );
}
