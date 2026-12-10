import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

// Série quartiers — Hivernage (09/12/2026). Modèle : ReelHivernage.jsx. Nom : IMMOBILIER INTERNATIONAL (logo v19, deux lignes même largeur).
const ML = 145, MR = 915, SAFE_W = 760;
const IVORY = '#F6F1E6', GOLD = '#C9A96E', INK = '#0E0D0C', RED = '#AA3A30';
const BAR = 'HIVERNAGE  ·  CENTRE DE MARRAKECH';

const fontFaces = `
@font-face{font-family:Cardo;src:url(${staticFile('Cardo-Regular.ttf')});}
@font-face{font-family:CardoI;src:url(${staticFile('Cardo-Italic.ttf')});}
@font-face{font-family:Mont;src:url(${staticFile('Montserrat.ttf')});font-weight:100 900;}
`;
const serif = {fontFamily: 'Cardo'}, serifI = {fontFamily: 'CardoI'}, sans = {fontFamily: 'Mont', fontWeight: 500};
const shadow = '0 2px 16px rgba(0,0,0,.6), 0 1px 3px rgba(0,0,0,.7)';
const D = (f, a, b, c, d, e = Easing.inOut(Easing.cubic)) => interpolate(f, [a, b], [c, d], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});

const Photo = ({src, dur, z0 = 1.08, z1 = 1.22, x0 = 0, x1 = -6, y0 = 0, y1 = 0}) => {
  const f = useCurrentFrame();
  const p = D(f, 0, dur, 0, 1, Easing.inOut(Easing.sin));
  const z = z0 + (z1 - z0) * p, x = x0 + (x1 - x0) * p, y = y0 + (y1 - y0) * p;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: INK}}>
      <Img src={staticFile(src)} style={{position: 'absolute', height: '100%', left: '50%', top: 0,
        transform: `translateX(-50%) translate(${x}%, ${y}%) scale(${z})`, filter: 'brightness(1.07) contrast(1.04)'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.28) 0%, rgba(0,0,0,0) 15%, rgba(0,0,0,0) 50%, rgba(0,0,0,.38) 60%, rgba(0,0,0,.45) 70%, rgba(0,0,0,.25) 84%, rgba(0,0,0,.12) 100%)'}} />
    </AbsoluteFill>
  );
};
const Wipe = ({children, dir = 1, len = 14}) => {
  const f = useCurrentFrame();
  const p = D(f, 0, len, 100, 0, Easing.out(Easing.cubic));
  return <AbsoluteFill style={{clipPath: dir > 0 ? `inset(0 0 0 ${p}%)` : `inset(0 ${p}% 0 0)`}}>{children}</AbsoluteFill>;
};
const Pop = ({delay = 0, children, style}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 14, stiffness: 120, mass: 0.8}});
  return <div style={{opacity: Math.min(1, s * 1.4), transform: `translateY(${(1 - s) * 40}px) scale(${0.92 + 0.08 * s})`, ...style}}>{children}</div>;
};

// logo v19 : IMMOBILIER / INTERNATIONAL, même largeur (SVG textLength)
const LogoV19 = ({w = 520, h1 = 76, h2 = 30, gap = 18, sh = true, delay = 0}) => (
  <Pop delay={delay}><svg width={w + 40} height={h1 + gap + h2 + 20} style={{display: 'block', margin: '0 auto', overflow: 'visible', filter: sh ? 'drop-shadow(0 2px 8px rgba(0,0,0,.65))' : 'none'}}>
    <text x={20} y={h1} textLength={w} lengthAdjust="spacing" style={{...serif, fontSize: h1, fill: IVORY}}>IMMOBILIER</text>
    <text x={20} y={h1 + gap + h2} textLength={w} lengthAdjust="spacing" style={{...serif, fontSize: h2, fill: IVORY}}>INTERNATIONAL</text>
  </svg></Pop>
);
const Vendu = ({size = 34, delay = 0}) => (
  <Pop delay={delay}><div style={{display: 'inline-block', background: RED, color: '#fff', ...sans, fontWeight: 600, fontSize: size, letterSpacing: size * 0.4, padding: `${size * 0.35}px ${size * 0.9}px ${size * 0.35}px ${size * 0.9 + size * 0.4}px`, boxShadow: '0 4px 18px rgba(0,0,0,.45)'}}>VENDU</div></Pop>
);
const DataBar = ({text}) => {
  const f = useCurrentFrame();
  return <div style={{position: 'absolute', top: 210, left: ML, width: SAFE_W, textAlign: 'center', ...sans, fontWeight: 600, fontSize: 31, letterSpacing: 4, whiteSpace: 'nowrap', background: 'rgba(14,13,12,.55)', padding: '14px 0', borderRadius: 4,
    color: IVORY, textShadow: shadow, opacity: D(f, 4, 18, 0, 1)}}>{text}</div>;
};
const RoomTag = ({num, room, detail, delay = 10}) => {
  const f = useCurrentFrame();
  const w = D(f, delay, delay + 14, 0, 70, Easing.out(Easing.cubic));
  return (
    <div style={{position: 'absolute', left: ML, top: 1060, width: MR - ML}}>
      <div style={{height: 3, width: w, background: GOLD, marginBottom: 26}} />
      <Pop delay={delay + 6}><div style={{...serifI, fontSize: 98, color: IVORY, textShadow: shadow, lineHeight: 1}}>
        <span style={{...serif, fontSize: 50, color: GOLD, marginRight: 22, verticalAlign: 'middle'}}>{num}</span>{room}</div></Pop>
      <Pop delay={delay + 14}><div style={{...sans, fontWeight: 600, fontSize: 40, letterSpacing: 3, color: IVORY, marginTop: 24, textShadow: shadow + ', 0 0 30px rgba(0,0,0,.7)', lineHeight: 1.4, background: 'rgba(14,13,12,.45)', padding: '18px 22px', borderLeft: `3px solid ${GOLD}`}}>{detail}</div></Pop>
    </div>
  );
};
const Counter = ({to, suffix, label, delay}) => {
  const f = useCurrentFrame();
  const v = Math.round(D(f, delay, delay + 28, 0, to, Easing.out(Easing.cubic)));
  return (
    <Pop delay={delay}><div style={{textAlign: 'center', minWidth: 220}}>
      <div style={{...serif, fontSize: 86, color: IVORY, textShadow: shadow, lineHeight: 1, whiteSpace: 'nowrap'}}>{v}<span style={{fontSize: 48}}>{suffix}</span></div>
      <div style={{...sans, fontWeight: 600, fontSize: 24, letterSpacing: 4, color: IVORY, marginTop: 10, textShadow: shadow}}>{label}</div>
    </div></Pop>
  );
};


const Intro = () => {
  const f = useCurrentFrame();
  const lines = ['M80 1180 L420 980 L560 1010 L1000 760', 'M210 400 L470 900 L520 1300 L460 1700', 'M60 760 L360 820 L540 960 L1040 1080',
    'M700 260 L640 620 L560 960', 'M560 960 L760 1180 L900 1560', 'M300 1500 L520 1300 L820 1380'];
  const reveal = D(f, 112, 148, 0, 1500, Easing.in(Easing.cubic));
  const pulse = 1 + 0.25 * Math.sin(f / 5);
  return (
    <AbsoluteFill style={{background: INK}}>
      <svg width="1080" height="1920" style={{position: 'absolute'}}>
        {lines.map((d, i) => <path key={i} d={d} stroke={GOLD} strokeOpacity={0.55} strokeWidth={2.5} fill="none" strokeDasharray="1600" strokeDashoffset={D(f, 4 + i * 5, 50 + i * 5, 1600, 0)} />)}
        <circle cx="560" cy="960" r={18 * pulse} fill="none" stroke={GOLD} strokeWidth="3" opacity={D(f, 40, 52, 0, 1)} />
        <circle cx="560" cy="960" r="8" fill={GOLD} opacity={D(f, 40, 52, 0, 1)} />
      </svg>
      <div style={{position: 'absolute', top: 360, left: ML, width: SAFE_W, textAlign: 'center'}}>
        <Pop delay={6}><div style={{...sans, fontSize: 27, letterSpacing: 3, color: GOLD, whiteSpace: "nowrap"}}>SÉRIE · LES QUARTIERS DE MARRAKECH</div></Pop>
        <Pop delay={14}><div style={{...serifI, fontSize: 84, color: IVORY, marginTop: 34, lineHeight: 1.15}}>L’Hivernage vaut-il<br />vraiment son prix ?</div></Pop>
      </div>
      <div style={{position: 'absolute', top: 1060, left: ML, width: SAFE_W, textAlign: 'center'}}>
        <Pop delay={52}><div style={{...sans, fontSize: 44, letterSpacing: 14, color: IVORY}}>HIVERNAGE</div></Pop>
        <Pop delay={58}><div style={{...serifI, fontSize: 54, color: GOLD, marginTop: 12}}>Centre de Marrakech</div></Pop>
      </div>
      <AbsoluteFill style={{clipPath: `circle(${reveal}px at 560px 960px)`}}>
        <Photo src="hv1.jpg" dur={180} z0={1.25} z1={1.12} x0={0} x1={0} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Title = () => (
  <AbsoluteFill>
    <Photo src="hv1.jpg" dur={150} z0={1.12} z1={1.0} x0={0} x1={3} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 16%, rgba(0,0,0,.36) 26%, rgba(0,0,0,.36) 62%, rgba(0,0,0,0) 72%)'}} />
    <div style={{position: 'absolute', top: 470, left: ML, width: SAFE_W, textAlign: 'center'}}>
      <LogoV19 delay={4} w={460} h1={70} h2={28} gap={14} />
      <Pop delay={10}><div style={{...serif, fontSize: 140, color: IVORY, textShadow: shadow, marginTop: 50, lineHeight: 1}}>Hivernage</div></Pop>
      <Pop delay={18}><div style={{...serifI, fontSize: 60, color: IVORY, textShadow: shadow, marginTop: 18, lineHeight: 1.2}}>Le quartier chic et festif<br />du centre de Marrakech</div></Pop>
    </div>
  </AbsoluteFill>
);

const Room = ({src, num, room, detail, dur, z0, z1, x0, x1}) => (
  <AbsoluteFill>
    <Photo src={src} dur={dur} z0={z0} z1={z1} x0={x0} x1={x1} />
    <DataBar text={BAR} />
    <RoomTag num={num} room={room} detail={detail} delay={8} />
  </AbsoluteFill>
);

const Dist = ({km, label, sub, delay}) => {
  const f = useCurrentFrame();
  const v = D(f, delay, delay + 26, 0, km, Easing.out(Easing.cubic));
  return (
    <Pop delay={delay}><div style={{display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', borderTop: '1.5px solid rgba(201,169,110,.5)', padding: '22px 6px'}}>
      <div>
        <div style={{...sans, fontWeight: 600, fontSize: 32, letterSpacing: 3, color: IVORY, textShadow: shadow}}>{label}</div>
        <div style={{...serifI, fontSize: 38, color: '#EFE9DD', marginTop: 6, textShadow: shadow}}>{sub}</div>
      </div>
      <div style={{...serif, fontSize: 84, color: IVORY, textShadow: shadow, whiteSpace: 'nowrap'}}>{Number.isInteger(km) ? Math.round(v) : v.toFixed(1).replace('.', ',')}<span style={{fontSize: 44}}> km</span></div>
    </div></Pop>
  );
};
const Proximite = () => (
  <AbsoluteFill>
    <Photo src="hv4.jpg" dur={225} z0={1.06} z1={1.18} x0={4} x1={-4} />
    <DataBar text={BAR} />
    <div style={{position: 'absolute', top: 420, left: ML, width: SAFE_W, padding: '30px 34px', background: 'rgba(14,13,12,.62)', backdropFilter: 'blur(14px)', borderTop: `1.5px solid ${GOLD}`, borderBottom: `1.5px solid ${GOLD}`}}>
      <Pop><div style={{...serifI, fontSize: 70, color: IVORY, textShadow: shadow, textAlign: 'center', marginBottom: 18}}>À proximité</div></Pop>
      <Dist km={6} label="AÉROPORT MENARA" sub="15 à 20 minutes" delay={10} />
      <Dist km={2} label="JEMAA EL-FNA" sub="à pied" delay={20} />
      <Dist km={3} label="LYCÉE VICTOR HUGO" sub="écoles de mission" delay={30} />
      <Dist km={1.5} label="GUÉLIZ" sub="commerces du quotidien" delay={40} />
    </div>
  </AbsoluteFill>
);

const Prix = () => {
  const rows = [['APPARTEMENT À RÉNOVER', '22 000 à 23 000'], ['TRÈS BON ÉTAT', '30 000'], ['NEUF', '35 000 à 40 000'], ['PENTHOUSE', '50 000 et plus']];
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: INK}}>
      <AbsoluteFill style={{opacity: 0.24, filter: 'blur(26px)'}}><Photo src="hv5.jpg" dur={220} /></AbsoluteFill>
      <div style={{position: 'absolute', top: 230, left: ML, width: SAFE_W}}>
        <Pop><div style={{...sans, fontSize: 25, letterSpacing: 6, color: GOLD, textAlign: 'center'}}>HIVERNAGE  ·  PRIX DEMANDÉS</div></Pop>
        <Pop delay={6}><div style={{...serifI, fontSize: 82, color: IVORY, textAlign: 'center', marginTop: 12, marginBottom: 6}}>Le prix au m²</div></Pop>
        <Pop delay={8}><div style={{...sans, fontSize: 24, letterSpacing: 4, color: '#CFC8BA', textAlign: 'center', marginBottom: 26}}>EN DIRHAMS</div></Pop>
        {rows.map(([k, v], i) => (
          <div key={k} style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1.5px solid rgba(201,169,110,.45)',
            height: 92, opacity: D(f, 14 + i * 6, 24 + i * 6, 0, 1), transform: `translateX(${D(f, 14 + i * 6, 26 + i * 6, 40, 0)}px)`}}>
            <span style={{...sans, fontSize: 23, letterSpacing: 3, color: '#D7D0C2'}}>{k}</span>
            <span style={{...serif, fontSize: 46, color: IVORY}}>{v}</span>
          </div>
        ))}
        <div style={{borderTop: '1.5px solid rgba(201,169,110,.45)'}} />
        <div style={{opacity: D(f, 60, 76, 0, 1), marginTop: 60, textAlign: 'center'}}>
          <div style={{...sans, fontSize: 25, letterSpacing: 6, color: GOLD}}>EN LOCATION À L’ANNÉE</div>
          <div style={{...serif, fontSize: 60, color: IVORY, marginTop: 16}}>20 000 à 25 000 DH</div>
          <div style={{...serifI, fontSize: 40, color: '#E6DFD2', marginTop: 6}}>par mois, pour un trois-chambres</div>
        </div>
        <div style={{opacity: D(f, 80, 96, 0, 1), ...sans, fontSize: 21, letterSpacing: 2, color: '#A9A296', textAlign: 'center', marginTop: 54}}>Repère de l’agence, novembre 2026</div>
      </div>
    </AbsoluteFill>
  );
};

const Palaces = () => {
  const list = [['La Mamounia', 'le palace historique'], ['Royal Mansour', 'avenue Bab Jdid'], ['Es Saadi', 'palace et résidences'], ['Four Seasons', 'avenue Mohammed VI'], ['Sofitel', 'avenue Echouhada']];
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Photo src="hv2.jpg" dur={230} z0={1.04} z1={1.14} x0={-3} x1={3} />
      <DataBar text={BAR} />
      <div style={{position: 'absolute', top: 380, left: ML, width: SAFE_W, padding: '34px 40px', background: 'rgba(14,13,12,.66)', backdropFilter: 'blur(14px)', borderTop: `1.5px solid ${GOLD}`, borderBottom: `1.5px solid ${GOLD}`}}>
        <Pop><div style={{...sans, fontSize: 28, letterSpacing: 6, color: GOLD, textAlign: 'center'}}>LES PALACES EMBLÉMATIQUES</div></Pop>
        <Pop delay={6}><div style={{...serifI, fontSize: 64, color: IVORY, textAlign: 'center', marginTop: 10, marginBottom: 20}}>Au cœur de l’Hivernage</div></Pop>
        {list.map(([n, d], i) => (
          <div key={n} style={{borderTop: '1.5px solid rgba(201,169,110,.45)', padding: '18px 0', textAlign: 'center',
            opacity: D(f, 18 + i * 22, 32 + i * 22, 0, 1), transform: `translateY(${D(f, 18 + i * 22, 34 + i * 22, 24, 0)}px)`}}>
            <div style={{...serif, fontSize: 62, color: IVORY, lineHeight: 1.05}}>{n}</div>
            <div style={{...serifI, fontSize: 36, color: '#E2D6BC', marginTop: 4}}>{d}</div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const Indice = () => {
  const rows = [['À RÉNOVER', '22 000 – 23 000', 23000], ['TRÈS BON ÉTAT', '30 000', 30000], ['NEUF', '35 000 – 40 000', 40000], ['PENTHOUSE', '50 000 et plus', 52000]];
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: INK}}>
      <AbsoluteFill style={{opacity: 0.22, filter: 'blur(26px)'}}><Photo src="hv11.jpg" dur={330} /></AbsoluteFill>
      <div style={{position: 'absolute', top: 200, left: ML - 20, width: SAFE_W + 40}}>
        <Pop><div style={{...sans, fontSize: 30, letterSpacing: 6, color: GOLD, textAlign: 'center'}}>INDICE DES PRIX · 2026</div></Pop>
        <Pop delay={6}><div style={{...serif, fontSize: 104, color: IVORY, textAlign: 'center', marginTop: 10, lineHeight: 1}}>Hivernage</div></Pop>
        <Pop delay={10}><div style={{...serifI, fontSize: 46, color: '#E6DFD2', textAlign: 'center', marginTop: 12, marginBottom: 40}}>en dirhams le m² · appartements</div></Pop>
        {rows.map(([k, v, n], i) => {
          const a = 30 + i * 45;
          const w = D(f, a + 8, a + 40, 0, (n / 52000) * 100, Easing.out(Easing.cubic));
          return (
            <div key={k} style={{marginBottom: 34, opacity: D(f, a, a + 12, 0, 1)}}>
              <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline'}}>
                <span style={{...sans, fontWeight: 600, fontSize: 30, letterSpacing: 3, color: '#E9E2D4'}}>{k}</span>
                <span style={{...serif, fontSize: 66, color: IVORY}}>{v}</span>
              </div>
              <div style={{height: 10, background: 'rgba(246,241,230,.12)', marginTop: 10}}>
                <div style={{height: 10, width: `${w}%`, background: i === 3 ? RED : GOLD}} />
              </div>
            </div>
          );
        })}
        <div style={{opacity: D(f, 230, 250, 0, 1), ...sans, fontSize: 25, letterSpacing: 2, color: '#B8B1A4', textAlign: 'center', marginTop: 30}}>Prix demandés · repère de l’agence, novembre 2026</div>
      </div>
    </AbsoluteFill>
  );
};

const Location = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Photo src="hv9.jpg" dur={200} z0={1.06} z1={1.18} x0={4} x1={-4} />
      <DataBar text={BAR} />
      <div style={{position: 'absolute', top: 560, left: ML, width: SAFE_W, padding: '46px 30px', textAlign: 'center', background: 'rgba(14,13,12,.66)', backdropFilter: 'blur(14px)', borderTop: `1.5px solid ${GOLD}`, borderBottom: `1.5px solid ${GOLD}`}}>
        <Pop><div style={{...sans, fontSize: 30, letterSpacing: 6, color: GOLD}}>EN LOCATION À L’ANNÉE</div></Pop>
        <Pop delay={10}><div style={{...serif, fontSize: 92, color: IVORY, marginTop: 22, lineHeight: 1.05}}>20 000 à<br />25 000 DH</div></Pop>
        <Pop delay={18}><div style={{...serifI, fontSize: 50, color: '#EFE9DD', marginTop: 18}}>par mois, pour un trois-chambres</div></Pop>
      </div>
    </AbsoluteFill>
  );
};

const End = () => (
  <AbsoluteFill style={{background: INK}}>
    <div style={{position: 'absolute', top: 260, left: ML, width: SAFE_W, textAlign: 'center'}}>
      <Pop><div style={{...serifI, fontSize: 70, color: IVORY, lineHeight: 1.2}}>Peu d’offre,<br />une demande forte.</div></Pop>
      <Pop delay={8}><div style={{...serif, fontSize: 48, color: '#E2DCCF', marginTop: 24, lineHeight: 1.3}}>Ici, on achète pour le prestige<br />et pour la durée.</div></Pop>
      <Pop delay={14}><div style={{...serifI, fontSize: 42, color: GOLD, marginTop: 26}}>Karim El Baroudi, co-fondateur</div></Pop>
      <div style={{width: 90, height: 2, background: RED, margin: '50px auto'}} />
      <LogoV19 delay={20} w={640} h1={104} h2={42} gap={22} sh={false} />
      <Pop delay={24}><div style={{...serifI, fontSize: 46, color: GOLD, marginTop: 30}}>Since 2001</div></Pop>
      <Pop delay={32}><div style={{...serif, fontSize: 56, color: IVORY, marginTop: 56}}>WhatsApp  +212 6 69 29 02 90</div></Pop>
      <Pop delay={36}><div style={{...serifI, fontSize: 46, color: '#CDC6B8', marginTop: 16}}>contact@immo-maroc.com</div></Pop>
      <Pop delay={40}><div style={{...sans, fontSize: 28, letterSpacing: 8, color: '#B4AEA2', marginTop: 40}}>IMMO-MAROC.COM</div></Pop>
    </div>
  </AbsoluteFill>
);

const scenes = [
  [Intro, 175, 0],
  [Title, 160, 0],
  [() => <Room src="hv1.jpg" num="I" room="L’esprit" detail="PALACES, JARDINS ET AVENUES DE PALMIERS, LE QUARTIER LE PLUS CHIC DU CENTRE" dur={170} z0={1.06} z1={1.16} x0={6} x1={-6} />, 170, 1],
  [Palaces, 230, -1],
  [() => <Room src="hv3.jpg" num="II" room="L’avenue Mohammed VI" detail="LA PLUS BELLE AVENUE DE MARRAKECH · PALAIS DES CONGRÈS, FOUR SEASONS" dur={175} z0={1.16} z1={1.06} x0={-4} x1={4} />, 175, 1],
  [() => <Room src="hv5.jpg" num="III" room="L’avenue Echouhada" detail="L’AVENUE FESTIVE · CASINO, ES SAADI, SOFITEL, RESTAURANTS" dur={175} z0={1.06} z1={1.16} x0={4} x1={-4} />, 175, -1],
  [() => <Room src="hv10.jpg" num="IV" room="Pour qui" detail="FAMILLES MAROCAINES AISÉES, EXPATRIÉS ET ACHETEURS ÉTRANGERS" dur={165} z0={1.16} z1={1.06} x0={-4} x1={4} />, 165, 1],
  [Proximite, 225, -1],
  [() => <Room src="hv6.jpg" num="V" room="Ce qu’on y achète" detail="LES PLUS BEAUX APPARTEMENTS DE LA VILLE · VILLAS TRÈS RARES" dur={165} z0={1.16} z1={1.06} x0={-6} x1={2} />, 165, 1],
  [() => <Room src="hv7.jpg" num="VI" room="Ce qui fait le prix" detail="LE DERNIER ÉTAGE ET LA TERRASSE COMPTENT AUTANT QUE L’ADRESSE" dur={165} z0={1.06} z1={1.16} x0={2} x1={-6} />, 165, -1],
  [Indice, 330, 1],
  [Location, 200, -1],
  [End, 220, 1],
];
const OV = 18;
export const TOTAL = scenes.reduce((a, [, d]) => a + d, 0) - OV * (scenes.length - 1);

export const Reel = () => {
  let t = 0;
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: INK}}>
      <style>{fontFaces}</style>
      {scenes.map(([C, d, dir], i) => {
        const from = t; t += d - OV;
        return <Sequence key={i} from={from} durationInFrames={d}>{i === 0 ? <C /> : <Wipe dir={dir}><C /></Wipe>}</Sequence>;
      })}
      <AbsoluteFill style={{background: '#000', opacity: D(f, 0, 12, 1, 0), pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};
