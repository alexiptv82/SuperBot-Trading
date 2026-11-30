import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import ModalitaEsecuzione, { LIVE_ATTIVABILE, MODALITA, MODALITA_ATTIVA } from './ModalitaEsecuzione';

const tile = (html, id) => html.match(new RegExp(`<div[^>]*data-testid="modalita-${id}"[^>]*>`))[0];

test('three distinct modes: only PAPER is active today and LIVE cannot be activated', () => {
  expect(MODALITA.map(m => m.id)).toEqual(['paper', 'demo', 'live']);
  expect(MODALITA_ATTIVA).toBe('paper');
  expect(LIVE_ATTIVABILE).toBe(false);
  const html = renderToStaticMarkup(<ModalitaEsecuzione />);
  expect(tile(html, 'paper')).toContain('aria-current="true"');
  for (const id of ['demo', 'live']) {
    expect(tile(html, id)).toContain('aria-disabled="true"');
    expect(tile(html, id)).not.toContain('aria-current');
  }
  expect(html).toContain('non attivabile');
  expect(html).toContain('non si sommano mai');
  expect(html).toContain('Dall&#x27;app non si può cambiare modalità');
});

test('no control to switch mode: no buttons, links, inputs or focusable elements', () => {
  const html = renderToStaticMarkup(<ModalitaEsecuzione />);
  expect(html).not.toMatch(/<(button|a|input|select|textarea)\b/);
  expect(html).not.toMatch(/tabindex|onclick|href=/i);
});

test('an unknown or forced value always shows PAPER, never a real-money mode', () => {
  for (const v of ['LIVE', 'Live', 'x', undefined, null, 'demo ']) {
    const html = renderToStaticMarkup(<ModalitaEsecuzione attiva={v} />);
    expect(tile(html, 'paper')).toContain('aria-current="true"');
    expect(tile(html, 'live')).not.toContain('aria-current');
  }
});
