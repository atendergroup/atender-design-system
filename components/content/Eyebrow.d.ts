import * as React from 'react';

export interface EyebrowProps extends React.HTMLAttributes<HTMLDivElement> {
  /** Label color — defaults to coral. Often the only accent on the surface. */
  color?: string;
  children?: React.ReactNode;
}

/** Small uppercase, tracked caption label above a headline. */
export function Eyebrow(props: EyebrowProps): JSX.Element;
