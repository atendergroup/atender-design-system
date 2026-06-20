import * as React from 'react';

export interface LogoProps extends React.ImgHTMLAttributes<HTMLImageElement> {
  /** wordmark (default) or the standalone :D emblem. */
  kind?: 'wordmark' | 'emblem';
  /** Surface the logo sits on — picks ink / lime / white variant automatically. */
  surface?: 'light' | 'ink' | 'photo';
  height?: number;
  /** Path to the directory containing assets/ — e.g. "../" from a card. */
  basePath?: string;
}

/** Atender wordmark or emblem with the correct color variant for the surface. */
export function Logo(props: LogoProps): JSX.Element;
