import * as React from 'react';

export interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  /** outline (hairline) · shadow (soft) · soft (off-white fill). */
  variant?: 'outline' | 'shadow' | 'soft';
  tone?: 'onLight' | 'onInk';
  padding?: number | string;
  children?: React.ReactNode;
}

/** Quiet container. No colored left-borders, no glows. */
export function Card(props: CardProps): JSX.Element;
