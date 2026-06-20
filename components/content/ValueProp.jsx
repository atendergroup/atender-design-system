import React from 'react';

/**
 * Atender ValueProp — a numbered column with an accent top-rule, a tight title,
 * and a quiet body. Used in 3-up rows on landing pages, one-pagers, and slides.
 * The top rule + number are the "accent seasoning" — no card fills.
 */
export function ValueProp({ number, title, body, accent = 'var(--coral)', tone = 'onLight', style = {}, ...rest }) {
  const onInk = tone === 'onInk';
  return (
    <div
      style={{
        paddingTop: 18,
        borderTop: `2px solid ${accent}`,
        fontFamily: 'var(--font-sans)',
        ...style,
      }}
      {...rest}
    >
      {number != null && (
        <div style={{ fontSize: 13, fontWeight: 700, letterSpacing: '0.08em', color: accent }}>
          {number}
        </div>
      )}
      <h3
        style={{
          margin: '10px 0 0',
          fontSize: 22,
          fontWeight: 700,
          lineHeight: 1.2,
          letterSpacing: '-0.01em',
          color: onInk ? 'var(--off-white)' : 'var(--ink)',
        }}
      >
        {title}
      </h3>
      <p
        style={{
          margin: '10px 0 0',
          fontSize: 15,
          lineHeight: 1.55,
          color: onInk ? 'var(--text-muted-on-loud)' : 'var(--text-muted)',
        }}
      >
        {body}
      </p>
    </div>
  );
}
