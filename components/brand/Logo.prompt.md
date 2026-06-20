Renders the Atender wordmark (or `:D` emblem) in the correct color variant for its surface, with clearspace = ¼ height implied by the brand rules.

```jsx
<Logo surface="light" height={32} basePath="../" />
<Logo surface="ink" height={28} basePath="../" />
<Logo kind="emblem" surface="ink" height={40} basePath="../" />
```

**Wordmark:** `light` → ink, `ink`/`photo` → white (never lime — lime is too low-contrast on dark). **Emblem:** `light` → dark, `ink` → lime (the smile), `photo` → white. Set `basePath` to the path of the directory containing `assets/` (`"../"` from a card, `""` from project root). Never recolor outside these fills.
