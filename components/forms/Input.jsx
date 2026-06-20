import React from 'react';

/**
 * Atender Input — a calm text field. Hairline border, ink text, a quiet focus
 * state (border darkens to ink). Optional label, hint, and error message.
 */
export function Input({
  label,
  hint,
  error,
  id,
  style = {},
  containerStyle = {},
  ...rest
}) {
  const [focused, setFocused] = React.useState(false);
  const inputId = id || (label ? `in-${label.replace(/\s+/g, '-').toLowerCase()}` : undefined);
  const borderColor = error
    ? 'var(--coral)'
    : focused
    ? 'var(--ink)'
    : 'var(--border-hairline)';
  return (
    <div style={{ fontFamily: 'var(--font-sans)', display: 'flex', flexDirection: 'column', gap: 6, ...containerStyle }}>
      {label && (
        <label htmlFor={inputId} style={{ fontSize: 13, fontWeight: 600, color: 'var(--ink)' }}>
          {label}
        </label>
      )}
      <input
        id={inputId}
        onFocus={(e) => { setFocused(true); rest.onFocus && rest.onFocus(e); }}
        onBlur={(e) => { setFocused(false); rest.onBlur && rest.onBlur(e); }}
        style={{
          fontFamily: 'var(--font-sans)',
          fontSize: 15,
          color: 'var(--ink)',
          background: 'var(--white)',
          padding: '12px 14px',
          border: `1px solid ${borderColor}`,
          borderRadius: 'var(--radius-m)',
          outline: 'none',
          transition: 'border-color var(--duration-fast) var(--ease-standard)',
          ...style,
        }}
        {...rest}
      />
      {(hint || error) && (
        <span style={{ fontSize: 12, color: error ? 'var(--coral)' : 'var(--text-muted)' }}>
          {error || hint}
        </span>
      )}
    </div>
  );
}
