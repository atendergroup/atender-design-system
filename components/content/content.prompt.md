Content primitives: `Eyebrow` (uppercase tracked label), `ValueProp` (numbered column with accent top-rule), `Card` (quiet container).

```jsx
<Eyebrow>Introducing Atender</Eyebrow>

<div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 32 }}>
  <ValueProp number="01" title="Faster resolutions" body="Accurate answers in seconds, not hours." />
  <ValueProp number="02" title="Happier customers" body="A warmer tone, steadier follow-through." />
  <ValueProp number="03" title="Lower cost to serve" body="Automate the repetitive 80%." />
</div>

<Card variant="shadow">…</Card>
```

`Eyebrow` defaults to coral. `ValueProp` lays out 3-up; top-rule + number share one `accent`. `Card` variants: `outline` / `shadow` / `soft`; pass `tone="onInk"` on dark surfaces.
