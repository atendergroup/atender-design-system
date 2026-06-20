/* @ds-bundle: {"format":3,"namespace":"AtenderDesignSystem_635e7c","components":[{"name":"Button","sourcePath":"components/actions/Button.jsx"},{"name":"Logo","sourcePath":"components/brand/Logo.jsx"},{"name":"Card","sourcePath":"components/content/Card.jsx"},{"name":"Eyebrow","sourcePath":"components/content/Eyebrow.jsx"},{"name":"ValueProp","sourcePath":"components/content/ValueProp.jsx"},{"name":"Tag","sourcePath":"components/feedback/Tag.jsx"},{"name":"Input","sourcePath":"components/forms/Input.jsx"}],"sourceHashes":{"components/actions/Button.jsx":"6c0bbd413081","components/brand/Logo.jsx":"b55cc94753d1","components/content/Card.jsx":"c935b7a1f010","components/content/Eyebrow.jsx":"49dd375b5477","components/content/ValueProp.jsx":"157376eb9e89","components/feedback/Tag.jsx":"79ebd9b31b74","components/forms/Input.jsx":"059ba58c83fc","ui_kits/marketing-site/Sections.jsx":"cf070e9daa98"},"inlinedExternals":[],"unexposedExports":[]} */

(() => {

const __ds_ns = (window.AtenderDesignSystem_635e7c = window.AtenderDesignSystem_635e7c || {});

const __ds_scope = {};

(__ds_ns.__errors = __ds_ns.__errors || []);

// components/actions/Button.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender Button.
 * Primary = lime pill with ink text (the eye-catcher). Secondary = quiet text
 * link, often with a trailing arrow. Ghost = hairline-outlined neutral button.
 * On ink surfaces pass tone="onInk" so the secondary/ghost variants stay legible.
 */
function Button({
  children,
  variant = 'primary',
  size = 'md',
  tone = 'onLight',
  disabled = false,
  iconLeft = null,
  iconRight = null,
  href = null,
  onClick,
  style = {},
  ...rest
}) {
  const sizes = {
    sm: {
      padding: '8px 16px',
      fontSize: 13
    },
    md: {
      padding: '12px 24px',
      fontSize: 15
    },
    lg: {
      padding: '15px 30px',
      fontSize: 16
    }
  };
  const onInk = tone === 'onInk';
  const base = {
    display: 'inline-flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 8,
    fontFamily: 'var(--font-sans)',
    fontWeight: 700,
    lineHeight: 1,
    borderRadius: 'var(--radius-pill)',
    border: '1px solid transparent',
    cursor: disabled ? 'not-allowed' : 'pointer',
    textDecoration: 'none',
    whiteSpace: 'nowrap',
    transition: 'transform var(--duration-fast) var(--ease-standard), opacity var(--duration-fast) var(--ease-standard), background var(--duration-fast) var(--ease-standard)',
    opacity: disabled ? 0.45 : 1,
    ...sizes[size]
  };
  const variants = {
    primary: {
      background: 'var(--lime)',
      color: 'var(--ink)',
      borderColor: 'var(--lime)'
    },
    secondary: {
      background: 'transparent',
      color: onInk ? 'var(--off-white)' : 'var(--ink)',
      borderColor: 'transparent',
      paddingLeft: 0,
      paddingRight: 0,
      fontWeight: 600,
      borderRadius: 0
    },
    ghost: {
      background: 'transparent',
      color: onInk ? 'var(--off-white)' : 'var(--ink)',
      borderColor: onInk ? 'var(--border-hairline-on-loud)' : 'var(--border-hairline)'
    }
  };
  const styles = {
    ...base,
    ...variants[variant],
    ...style
  };
  const hover = e => {
    if (disabled) return;
    if (variant === 'primary') e.currentTarget.style.transform = 'translateY(-1px)';else e.currentTarget.style.opacity = variant === 'secondary' ? '0.7' : '1';
    if (variant === 'ghost') e.currentTarget.style.background = onInk ? 'rgba(255,255,255,0.06)' : 'var(--off-white)';
  };
  const leave = e => {
    if (disabled) return;
    e.currentTarget.style.transform = 'none';
    e.currentTarget.style.opacity = '1';
    if (variant === 'ghost') e.currentTarget.style.background = 'transparent';
  };
  const content = /*#__PURE__*/React.createElement(React.Fragment, null, iconLeft, children, iconRight);
  const props = {
    style: styles,
    onMouseEnter: hover,
    onMouseLeave: leave,
    onClick: disabled ? undefined : onClick,
    ...rest
  };
  if (href && !disabled) {
    return /*#__PURE__*/React.createElement("a", _extends({
      href: href
    }, props), content);
  }
  return /*#__PURE__*/React.createElement("button", _extends({
    type: "button",
    disabled: disabled
  }, props), content);
}
Object.assign(__ds_scope, { Button });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/actions/Button.jsx", error: String((e && e.message) || e) }); }

// components/brand/Logo.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender Logo — renders the correct wordmark or emblem variant for a given
 * surface, with the right asset path. Because the logo files live alongside the
 * design system, pass `basePath` pointing at the directory that contains
 * `assets/` (e.g. "../" from a card, "" from project root, or the copied
 * "_ds/<folder>/" path in a consuming project).
 */
function Logo({
  kind = 'wordmark',
  surface = 'light',
  height = 32,
  basePath = '',
  style = {},
  alt = 'Atender',
  ...rest
}) {
  // surface → asset color variant.
  // Wordmark is ink on light, white on any dark/photo surface (never lime).
  // The emblem (the :D) keeps the lime variant on ink — that's the smile.
  const wordmarkVariant = surface === 'light' ? 'dark' : 'white';
  const emblemVariant = surface === 'light' ? 'dark' : surface === 'photo' ? 'white' : 'lime';
  const file = kind === 'emblem' ? `assets/logos/emblem-${emblemVariant}.png` : `assets/logos/wordmark-${wordmarkVariant}.svg`;
  return /*#__PURE__*/React.createElement("img", _extends({
    src: `${basePath}${file}`,
    alt: alt,
    style: {
      height,
      width: 'auto',
      display: 'block',
      ...style
    }
  }, rest));
}
Object.assign(__ds_scope, { Logo });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/brand/Logo.jsx", error: String((e && e.message) || e) }); }

// components/content/Card.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender Card — a quiet container. "outline" uses a hairline border; "shadow"
 * uses a soft shadow; "soft" uses the off-white fill. Never heavy: no colored
 * left-borders, no glows. Radius defaults to 16px.
 */
function Card({
  children,
  variant = 'outline',
  tone = 'onLight',
  padding = 24,
  style = {},
  ...rest
}) {
  const onInk = tone === 'onInk';
  const variants = {
    outline: {
      background: onInk ? 'var(--ink)' : 'var(--white)',
      border: `1px solid ${onInk ? 'var(--border-hairline-on-loud)' : 'var(--border-hairline)'}`
    },
    shadow: {
      background: 'var(--white)',
      boxShadow: 'var(--shadow-card)'
    },
    soft: {
      background: 'var(--off-white)',
      border: '1px solid var(--border-hairline)'
    }
  };
  return /*#__PURE__*/React.createElement("div", _extends({
    style: {
      borderRadius: 'var(--radius-l)',
      padding,
      fontFamily: 'var(--font-sans)',
      color: onInk ? 'var(--off-white)' : 'var(--ink)',
      ...variants[variant],
      ...style
    }
  }, rest), children);
}
Object.assign(__ds_scope, { Card });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/content/Card.jsx", error: String((e && e.message) || e) }); }

// components/content/Eyebrow.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender Eyebrow — the small uppercase, tracked caption label that sits above
 * a headline. It is frequently the single accent-colored element on a surface.
 */
function Eyebrow({
  children,
  color = 'var(--coral)',
  style = {},
  ...rest
}) {
  return /*#__PURE__*/React.createElement("div", _extends({
    style: {
      fontFamily: 'var(--font-sans)',
      fontSize: 'var(--text-caption)',
      fontWeight: 600,
      textTransform: 'uppercase',
      letterSpacing: 'var(--tracking-eyebrow)',
      color,
      ...style
    }
  }, rest), children);
}
Object.assign(__ds_scope, { Eyebrow });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/content/Eyebrow.jsx", error: String((e && e.message) || e) }); }

// components/content/ValueProp.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender ValueProp — a numbered column with an accent top-rule, a tight title,
 * and a quiet body. Used in 3-up rows on landing pages, one-pagers, and slides.
 * The top rule + number are the "accent seasoning" — no card fills.
 */
function ValueProp({
  number,
  title,
  body,
  accent = 'var(--coral)',
  tone = 'onLight',
  style = {},
  ...rest
}) {
  const onInk = tone === 'onInk';
  return /*#__PURE__*/React.createElement("div", _extends({
    style: {
      paddingTop: 18,
      borderTop: `2px solid ${accent}`,
      fontFamily: 'var(--font-sans)',
      ...style
    }
  }, rest), number != null && /*#__PURE__*/React.createElement("div", {
    style: {
      fontSize: 13,
      fontWeight: 700,
      letterSpacing: '0.08em',
      color: accent
    }
  }, number), /*#__PURE__*/React.createElement("h3", {
    style: {
      margin: '10px 0 0',
      fontSize: 22,
      fontWeight: 700,
      lineHeight: 1.2,
      letterSpacing: '-0.01em',
      color: onInk ? 'var(--off-white)' : 'var(--ink)'
    }
  }, title), /*#__PURE__*/React.createElement("p", {
    style: {
      margin: '10px 0 0',
      fontSize: 15,
      lineHeight: 1.55,
      color: onInk ? 'var(--text-muted-on-loud)' : 'var(--text-muted)'
    }
  }, body));
}
Object.assign(__ds_scope, { ValueProp });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/content/ValueProp.jsx", error: String((e && e.message) || e) }); }

// components/feedback/Tag.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender Tag / Badge — a small pill label. Neutral by default; "lime" is the
 * highlight callout (use once, where nothing else competes for the eye);
 * "accent" tints the text in a supporting color for a single marker.
 */
function Tag({
  children,
  variant = 'neutral',
  uppercase = false,
  style = {},
  ...rest
}) {
  const base = {
    display: 'inline-flex',
    alignItems: 'center',
    gap: 6,
    fontFamily: 'var(--font-sans)',
    fontWeight: 600,
    fontSize: 12,
    lineHeight: 1,
    padding: '6px 12px',
    borderRadius: 'var(--radius-pill)',
    letterSpacing: uppercase ? '0.06em' : 0,
    textTransform: uppercase ? 'uppercase' : 'none',
    whiteSpace: 'nowrap'
  };
  const variants = {
    neutral: {
      background: 'var(--off-white)',
      color: 'var(--ink)',
      border: '1px solid var(--border-hairline)'
    },
    solid: {
      background: 'var(--ink)',
      color: 'var(--off-white)'
    },
    lime: {
      background: 'var(--lime)',
      color: 'var(--ink)'
    },
    accent: {
      background: 'transparent',
      color: 'var(--coral)',
      border: '1px solid currentColor'
    }
  };
  return /*#__PURE__*/React.createElement("span", _extends({
    style: {
      ...base,
      ...variants[variant],
      ...style
    }
  }, rest), children);
}
Object.assign(__ds_scope, { Tag });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/feedback/Tag.jsx", error: String((e && e.message) || e) }); }

// components/forms/Input.jsx
try { (() => {
function _extends() { return _extends = Object.assign ? Object.assign.bind() : function (n) { for (var e = 1; e < arguments.length; e++) { var t = arguments[e]; for (var r in t) ({}).hasOwnProperty.call(t, r) && (n[r] = t[r]); } return n; }, _extends.apply(null, arguments); }
/**
 * Atender Input — a calm text field. Hairline border, ink text, a quiet focus
 * state (border darkens to ink). Optional label, hint, and error message.
 */
function Input({
  label,
  hint,
  error,
  id,
  style = {},
  containerStyle = {},
  ...rest
}) {
  const [focused, setFocused] = React.useState(false);
  const inputId = id || (label ? `in-${label.replace(/\s+/g, '-').toLowerCase()}` : undefined);
  const borderColor = error ? 'var(--coral)' : focused ? 'var(--ink)' : 'var(--border-hairline)';
  return /*#__PURE__*/React.createElement("div", {
    style: {
      fontFamily: 'var(--font-sans)',
      display: 'flex',
      flexDirection: 'column',
      gap: 6,
      ...containerStyle
    }
  }, label && /*#__PURE__*/React.createElement("label", {
    htmlFor: inputId,
    style: {
      fontSize: 13,
      fontWeight: 600,
      color: 'var(--ink)'
    }
  }, label), /*#__PURE__*/React.createElement("input", _extends({
    id: inputId,
    onFocus: e => {
      setFocused(true);
      rest.onFocus && rest.onFocus(e);
    },
    onBlur: e => {
      setFocused(false);
      rest.onBlur && rest.onBlur(e);
    },
    style: {
      fontFamily: 'var(--font-sans)',
      fontSize: 15,
      color: 'var(--ink)',
      background: 'var(--white)',
      padding: '12px 14px',
      border: `1px solid ${borderColor}`,
      borderRadius: 'var(--radius-m)',
      outline: 'none',
      transition: 'border-color var(--duration-fast) var(--ease-standard)',
      ...style
    }
  }, rest)), (hint || error) && /*#__PURE__*/React.createElement("span", {
    style: {
      fontSize: 12,
      color: error ? 'var(--coral)' : 'var(--text-muted)'
    }
  }, error || hint));
}
Object.assign(__ds_scope, { Input });
})(); } catch (e) { __ds_ns.__errors.push({ path: "components/forms/Input.jsx", error: String((e && e.message) || e) }); }

// ui_kits/marketing-site/Sections.jsx
try { (() => {
// Atender marketing site — section components.
// Recreates the provided html-landing.html template, composing design-system
// primitives (Button, Eyebrow, ValueProp, Logo). Exports to window for index.html.

const {
  Button,
  Eyebrow,
  ValueProp,
  Logo,
  Input
} = window.AtenderDesignSystem_635e7c;
const BASE = '../../';
const NAV = ['Product', 'Customers', 'Pricing', 'Docs'];
function Nav({
  onNav
}) {
  const [hover, setHover] = React.useState(null);
  return /*#__PURE__*/React.createElement("nav", {
    style: {
      display: 'grid',
      gridTemplateColumns: 'auto 1fr auto',
      alignItems: 'center',
      columnGap: 40,
      padding: '28px 0'
    }
  }, /*#__PURE__*/React.createElement(Logo, {
    surface: "light",
    height: 30,
    basePath: BASE
  }), /*#__PURE__*/React.createElement("ul", {
    style: {
      display: 'flex',
      gap: 32,
      listStyle: 'none',
      justifySelf: 'center',
      margin: 0,
      padding: 0,
      fontSize: 15,
      fontWeight: 500
    }
  }, NAV.map((n, i) => /*#__PURE__*/React.createElement("li", {
    key: n
  }, /*#__PURE__*/React.createElement("a", {
    href: "#",
    onClick: e => {
      e.preventDefault();
      onNav && onNav(n);
    },
    onMouseEnter: () => setHover(i),
    onMouseLeave: () => setHover(null),
    style: {
      color: 'var(--ink)',
      textDecoration: 'none',
      opacity: hover === i ? 1 : 0.7,
      transition: 'opacity 120ms'
    }
  }, n)))), /*#__PURE__*/React.createElement(Button, {
    variant: "ghost",
    size: "sm"
  }, "Sign in"));
}
function HeroVisual() {
  // A quiet, on-brand product-preview slot — the emblem + an "all caught up"
  // status, rendered as a light brand illustration (not a fabricated product UI).
  return /*#__PURE__*/React.createElement("div", {
    style: {
      borderRadius: 'var(--radius-xl)',
      aspectRatio: '4 / 3',
      background: 'var(--off-white)',
      border: '1px solid var(--border-hairline)',
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      gap: 18,
      padding: 32,
      boxSizing: 'border-box'
    }
  }, /*#__PURE__*/React.createElement("img", {
    src: BASE + 'assets/logos/emblem-dark.png',
    alt: "",
    style: {
      height: 56,
      opacity: 0.92
    }
  }), /*#__PURE__*/React.createElement("div", {
    style: {
      fontSize: 22,
      fontWeight: 800,
      letterSpacing: '-0.02em',
      color: 'var(--ink)'
    }
  }, "Queue: all caught up"), /*#__PURE__*/React.createElement("div", {
    style: {
      fontSize: 14,
      color: 'var(--text-muted)'
    }
  }, "0 open \xB7 avg first reply 38s"));
}
function Hero({
  onDemo
}) {
  return /*#__PURE__*/React.createElement("section", {
    style: {
      display: 'grid',
      gridTemplateColumns: 'minmax(0,1fr) minmax(0,1fr)',
      columnGap: 64,
      alignItems: 'center',
      padding: '80px 0 96px'
    }
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement(Eyebrow, {
    style: {
      marginBottom: 20
    }
  }, "Introducing Atender"), /*#__PURE__*/React.createElement("h1", {
    style: {
      fontSize: 'clamp(48px,5.5vw,80px)',
      fontWeight: 800,
      lineHeight: 1.05,
      letterSpacing: '-0.025em',
      margin: '0 0 24px',
      color: 'var(--ink)'
    }
  }, "Customer operations,", /*#__PURE__*/React.createElement("br", null), /*#__PURE__*/React.createElement("span", {
    style: {
      color: 'var(--coral)'
    }
  }, "quietly handled.")), /*#__PURE__*/React.createElement("p", {
    style: {
      fontSize: 20,
      lineHeight: 1.5,
      color: 'var(--ink)',
      maxWidth: '36rem',
      margin: '0 0 32px'
    }
  }, "Atender is an AI-powered customer operations company. We run the front line so your team can focus on the work only humans can do."), /*#__PURE__*/React.createElement("div", {
    style: {
      display: 'flex',
      gap: 24,
      alignItems: 'center',
      flexWrap: 'wrap'
    }
  }, /*#__PURE__*/React.createElement(Button, {
    variant: "primary",
    onClick: onDemo
  }, "Book a 20-minute demo"), /*#__PURE__*/React.createElement(Button, {
    variant: "secondary",
    iconRight: /*#__PURE__*/React.createElement("span", {
      style: {
        fontWeight: 700
      }
    }, "\u2192")
  }, "See how it works"))), /*#__PURE__*/React.createElement(HeroVisual, null));
}
const PROPS = [['01', 'Faster resolutions', 'Accurate answers in seconds, not hours, across every channel, around the clock.'], ['02', 'Happier customers', 'A warmer tone, steadier follow-through, and fewer repeat contacts.'], ['03', 'Lower cost to serve', 'Automate the repetitive 80%, keep the judgment calls human.']];
function ValueProps() {
  return /*#__PURE__*/React.createElement("section", {
    style: {
      display: 'grid',
      gridTemplateColumns: 'repeat(3,minmax(0,1fr))',
      columnGap: 32,
      padding: '64px 0',
      borderTop: '1px solid var(--border-hairline)'
    }
  }, PROPS.map(([n, t, b]) => /*#__PURE__*/React.createElement(ValueProp, {
    key: n,
    number: n,
    title: t,
    body: b
  })));
}
function CTABand({
  onDemo,
  sent
}) {
  const [email, setEmail] = React.useState('');
  return /*#__PURE__*/React.createElement("section", {
    style: {
      background: 'var(--ink)',
      borderRadius: 'var(--radius-xl)',
      padding: '56px 56px',
      display: 'grid',
      gridTemplateColumns: '1fr auto',
      alignItems: 'center',
      columnGap: 48,
      margin: '24px 0 64px'
    }
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement(Eyebrow, {
    style: {
      marginBottom: 16
    }
  }, "Ready when you are"), /*#__PURE__*/React.createElement("h2", {
    style: {
      fontSize: 40,
      fontWeight: 800,
      lineHeight: 1.1,
      letterSpacing: '-0.02em',
      color: 'var(--off-white)',
      margin: 0
    }
  }, "Bring Atender to", /*#__PURE__*/React.createElement("br", null), "your support team.")), /*#__PURE__*/React.createElement("div", {
    style: {
      display: 'flex',
      gap: 12,
      alignItems: 'flex-end'
    }
  }, /*#__PURE__*/React.createElement(Input, {
    label: "",
    placeholder: "you@company.com",
    value: email,
    onChange: e => setEmail(e.target.value),
    containerStyle: {
      width: 240
    }
  }), /*#__PURE__*/React.createElement(Button, {
    variant: "primary",
    onClick: onDemo
  }, sent ? 'Thanks ✦' : 'Request access')));
}
function Footer() {
  return /*#__PURE__*/React.createElement("footer", {
    style: {
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      padding: '32px 0 48px',
      borderTop: '1px solid var(--border-hairline)',
      fontSize: 12,
      fontWeight: 600,
      letterSpacing: '0.08em',
      textTransform: 'uppercase',
      color: 'var(--text-muted)'
    }
  }, /*#__PURE__*/React.createElement("span", null, "\xA9 2026 Atender"), /*#__PURE__*/React.createElement("span", null, "hello@atender.ai"));
}
Object.assign(window, {
  Nav,
  Hero,
  ValueProps,
  CTABand,
  Footer
});
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/marketing-site/Sections.jsx", error: String((e && e.message) || e) }); }

__ds_ns.Button = __ds_scope.Button;

__ds_ns.Logo = __ds_scope.Logo;

__ds_ns.Card = __ds_scope.Card;

__ds_ns.Eyebrow = __ds_scope.Eyebrow;

__ds_ns.ValueProp = __ds_scope.ValueProp;

__ds_ns.Tag = __ds_scope.Tag;

__ds_ns.Input = __ds_scope.Input;

})();
