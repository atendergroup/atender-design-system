import * as React from 'react';

export interface ButtonProps extends React.HTMLAttributes<HTMLElement> {
  /** Visual style. Primary = lime pill (the page's single eye-catcher). */
  variant?: 'primary' | 'secondary' | 'ghost';
  size?: 'sm' | 'md' | 'lg';
  /** Set to "onInk" when the button sits on an ink/dark surface. */
  tone?: 'onLight' | 'onInk';
  disabled?: boolean;
  iconLeft?: React.ReactNode;
  iconRight?: React.ReactNode;
  /** Render as an anchor instead of a button. */
  href?: string;
  children?: React.ReactNode;
}

/**
 * Atender's primary action control. Only ever ONE primary (lime) button per
 * surface — it is the eye-catcher pulling the reader to the next action.
 *
 * @startingPoint section="Actions" subtitle="Lime pill, secondary & ghost variants" viewport="700x150"
 */
export function Button(props: ButtonProps): JSX.Element;
