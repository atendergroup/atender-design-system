// Atender marketing site — section components.
// Recreates the provided html-landing.html template, composing design-system
// primitives (Button, Eyebrow, ValueProp, Logo). Exports to window for index.html.

const { Button, Eyebrow, ValueProp, Logo, Input } = window.AtenderDesignSystem_635e7c;
const BASE = '../../';

const NAV = ['Product', 'Customers', 'Pricing', 'Docs'];

function Nav({ onNav }) {
  const [hover, setHover] = React.useState(null);
  return (
    <nav style={{
      display: 'grid', gridTemplateColumns: 'auto 1fr auto', alignItems: 'center',
      columnGap: 40, padding: '28px 0',
    }}>
      <Logo surface="light" height={30} basePath={BASE} />
      <ul style={{
        display: 'flex', gap: 32, listStyle: 'none', justifySelf: 'center',
        margin: 0, padding: 0, fontSize: 15, fontWeight: 500,
      }}>
        {NAV.map((n, i) => (
          <li key={n}>
            <a href="#" onClick={(e) => { e.preventDefault(); onNav && onNav(n); }}
              onMouseEnter={() => setHover(i)} onMouseLeave={() => setHover(null)}
              style={{ color: 'var(--ink)', textDecoration: 'none', opacity: hover === i ? 1 : 0.7, transition: 'opacity 120ms' }}>
              {n}
            </a>
          </li>
        ))}
      </ul>
      <Button variant="ghost" size="sm">Sign in</Button>
    </nav>
  );
}

function HeroVisual() {
  // A quiet, on-brand product-preview slot — the emblem + an "all caught up"
  // status, rendered as a light brand illustration (not a fabricated product UI).
  return (
    <div style={{
      borderRadius: 'var(--radius-xl)', aspectRatio: '4 / 3', background: 'var(--off-white)',
      border: '1px solid var(--border-hairline)', display: 'flex', flexDirection: 'column',
      alignItems: 'center', justifyContent: 'center', gap: 18, padding: 32, boxSizing: 'border-box',
    }}>
      <img src={BASE + 'assets/logos/emblem-dark.png'} alt="" style={{ height: 56, opacity: 0.92 }} />
      <div style={{ fontSize: 22, fontWeight: 800, letterSpacing: '-0.02em', color: 'var(--ink)' }}>
        Queue: all caught up
      </div>
      <div style={{ fontSize: 14, color: 'var(--text-muted)' }}>0 open · avg first reply 38s</div>
    </div>
  );
}

function Hero({ onDemo }) {
  return (
    <section style={{
      display: 'grid', gridTemplateColumns: 'minmax(0,1fr) minmax(0,1fr)',
      columnGap: 64, alignItems: 'center', padding: '80px 0 96px',
    }}>
      <div>
        <Eyebrow style={{ marginBottom: 20 }}>Introducing Atender</Eyebrow>
        <h1 style={{
          fontSize: 'clamp(48px,5.5vw,80px)', fontWeight: 800, lineHeight: 1.05,
          letterSpacing: '-0.025em', margin: '0 0 24px', color: 'var(--ink)',
        }}>
          Customer operations,<br /><span style={{ color: 'var(--coral)' }}>quietly handled.</span>
        </h1>
        <p style={{ fontSize: 20, lineHeight: 1.5, color: 'var(--ink)', maxWidth: '36rem', margin: '0 0 32px' }}>
          Atender is an AI-powered customer operations company. We run the front line
          so your team can focus on the work only humans can do.
        </p>
        <div style={{ display: 'flex', gap: 24, alignItems: 'center', flexWrap: 'wrap' }}>
          <Button variant="primary" onClick={onDemo}>Book a 20-minute demo</Button>
          <Button variant="secondary" iconRight={<span style={{ fontWeight: 700 }}>→</span>}>See how it works</Button>
        </div>
      </div>
      <HeroVisual />
    </section>
  );
}

const PROPS = [
  ['01', 'Faster resolutions', 'Accurate answers in seconds, not hours, across every channel, around the clock.'],
  ['02', 'Happier customers', 'A warmer tone, steadier follow-through, and fewer repeat contacts.'],
  ['03', 'Lower cost to serve', 'Automate the repetitive 80%, keep the judgment calls human.'],
];

function ValueProps() {
  return (
    <section style={{
      display: 'grid', gridTemplateColumns: 'repeat(3,minmax(0,1fr))', columnGap: 32,
      padding: '64px 0', borderTop: '1px solid var(--border-hairline)',
    }}>
      {PROPS.map(([n, t, b]) => <ValueProp key={n} number={n} title={t} body={b} />)}
    </section>
  );
}

function CTABand({ onDemo, sent }) {
  const [email, setEmail] = React.useState('');
  return (
    <section style={{
      background: 'var(--ink)', borderRadius: 'var(--radius-xl)', padding: '56px 56px',
      display: 'grid', gridTemplateColumns: '1fr auto', alignItems: 'center', columnGap: 48,
      margin: '24px 0 64px',
    }}>
      <div>
        <Eyebrow style={{ marginBottom: 16 }}>Ready when you are</Eyebrow>
        <h2 style={{ fontSize: 40, fontWeight: 800, lineHeight: 1.1, letterSpacing: '-0.02em', color: 'var(--off-white)', margin: 0 }}>
          Bring Atender to<br />your support team.
        </h2>
      </div>
      <div style={{ display: 'flex', gap: 12, alignItems: 'flex-end' }}>
        <Input label="" placeholder="you@company.com" value={email}
          onChange={(e) => setEmail(e.target.value)} containerStyle={{ width: 240 }} />
        <Button variant="primary" onClick={onDemo}>{sent ? 'Thanks ✦' : 'Request access'}</Button>
      </div>
    </section>
  );
}

function Footer() {
  return (
    <footer style={{
      display: 'flex', justifyContent: 'space-between', alignItems: 'center',
      padding: '32px 0 48px', borderTop: '1px solid var(--border-hairline)',
      fontSize: 12, fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase',
      color: 'var(--text-muted)',
    }}>
      <span>© 2026 Atender</span>
      <span>hello@atender.ai</span>
    </footer>
  );
}

Object.assign(window, { Nav, Hero, ValueProps, CTABand, Footer });
