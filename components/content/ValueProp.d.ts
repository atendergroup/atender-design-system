import * as React from 'react';

export interface ValuePropProps extends React.HTMLAttributes<HTMLDivElement> {
  /** Small label/number above the title, e.g. "01". */
  number?: React.ReactNode;
  title: React.ReactNode;
  body: React.ReactNode;
  /** Top-rule + number color — one accent at a time. */
  accent?: string;
  tone?: 'onLight' | 'onInk';
}

/**
 * Numbered value-prop column with an accent top rule. Lay out three in a grid.
 *
 * @startingPoint section="Content" subtitle="3-up numbered value props" viewport="700x200"
 */
export function ValueProp(props: ValuePropProps): JSX.Element;
