import * as React from 'react';

export interface TagProps extends React.HTMLAttributes<HTMLSpanElement> {
  /** neutral (default) · solid (ink) · lime (highlight callout) · accent (tinted text). */
  variant?: 'neutral' | 'solid' | 'lime' | 'accent';
  uppercase?: boolean;
  children?: React.ReactNode;
}

/**
 * Small pill label / badge. Reach for "lime" only as a single highlight where
 * no CTA competes for attention.
 */
export function Tag(props: TagProps): JSX.Element;
