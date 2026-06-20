import React from 'react';

/**
 * Atender Button.
 * Primary = lime pill with ink text (the eye-catcher). Secondary = quiet text
 * link, often with a trailing arrow. Ghost = hairline-outlined neutral button.
 * On ink surfaces pass tone="onInk" so the secondary/ghost variants stay legible.
 */
export function Button({
  children,
  variant = 'primary',
  size = 'md',
  tone = 'onLight',
  disabled = false,
  iconLeft = null,
  iconRight = null,
  href = null,
  onClick,
  style = {},
  ...rest
}) {
  const sizes = {
    sm: { padding: '8px 16px', fontSize: 13 },
    md: { padding: '12px 24px', fontSize: 15 },
    lg: { padding: '15px 30px', fontSize: 16 },
  };
  const onInk = tone === 'onInk';

  const base = {
    display: 'inline-flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 8,
    fontFamily: 'var(--font-sans)',
    fontWeight: 700,
    lineHeight: 1,
    borderRadius: 'var(--radius-pill)',
    border: '1px solid transparent',
    cursor: disabled ? 'not-allowed' : 'pointer',
    textDecoration: 'none',
    whiteSpace: 'nowrap',
    transition: 'transform var(--duration-fast) var(--ease-standard), opacity var(--duration-fast) var(--ease-standard), background var(--duration-fast) var(--ease-standard)',
    opacity: disabled ? 0.45 : 1,
    ...sizes[size],
  };

  const variants = {
    primary: {
      background: 'var(--lime)',
      color: 'var(--ink)',
      borderColor: 'var(--lime)',
    },
    secondary: {
      background: 'transparent',
      color: onInk ? 'var(--off-white)' : 'var(--ink)',
      borderColor: 'transparent',
      paddingLeft: 0,
      paddingRight: 0,
      fontWeight: 600,
      borderRadius: 0,
    },
    ghost: {
      background: 'transparent',
      color: onInk ? 'var(--off-white)' : 'var(--ink)',
      borderColor: onInk ? 'var(--border-hairline-on-loud)' : 'var(--border-hairline)',
    },
  };

  const styles = { ...base, ...variants[variant], ...style };

  const hover = (e) => {
    if (disabled) return;
    if (variant === 'primary') e.currentTarget.style.transform = 'translateY(-1px)';
    else e.currentTarget.style.opacity = variant === 'secondary' ? '0.7' : '1';
    if (variant === 'ghost') e.currentTarget.style.background = onInk ? 'rgba(255,255,255,0.06)' : 'var(--off-white)';
  };
  const leave = (e) => {
    if (disabled) return;
    e.currentTarget.style.transform = 'none';
    e.currentTarget.style.opacity = '1';
    if (variant === 'ghost') e.currentTarget.style.background = 'transparent';
  };

  const content = (
    <>
      {iconLeft}
      {children}
      {iconRight}
    </>
  );

  const props = {
    style: styles,
    onMouseEnter: hover,
    onMouseLeave: leave,
    onClick: disabled ? undefined : onClick,
    ...rest,
  };

  if (href && !disabled) {
    return <a href={href} {...props}>{content}</a>;
  }
  return <button type="button" disabled={disabled} {...props}>{content}</button>;
}
