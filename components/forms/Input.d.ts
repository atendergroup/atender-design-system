import * as React from 'react';

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  hint?: string;
  /** When set, the field shows the coral error state and this message. */
  error?: string;
  containerStyle?: React.CSSProperties;
}

/** Calm text field — hairline border, ink focus, optional label/hint/error. */
export function Input(props: InputProps): JSX.Element;
