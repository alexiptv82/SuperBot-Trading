import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { MemoryRouter } from 'react-router-dom';
import AvvisoStorico, { eStorico } from './AvvisoStorico';
import { BrainCloseControls, ClassicCloseControls } from './OverviewCloseControls';
import { MOTORI_DISMESSI } from './motori';

test('the history notice appears on the pages of the dismissed bots, not on Evolution X, settings or LIVE', () => {
  for (const p of ['/brain-unico', '/trades', '/performance', '/archivio', '/archivio/run/x', '/overview', '/compare', '/classic', '/arena'])
    expect(eStorico(p)).toBe(true);
  for (const p of ['/', '/evolution-x', '/settings', '/supervisor', '/live', '/live/trades']) expect(eStorico(p)).toBe(false);
  const html = renderToStaticMarkup(<MemoryRouter initialEntries={['/trades']}><AvvisoStorico /></MemoryRouter>);
  expect(html).toContain('bot dismessi il 29/11/2026');
  expect(html).toContain('href="/evolution-x"');
});

test('dismissed bots: no manual close button is offered, even if the server still says it is allowed', () => {
  expect(MOTORI_DISMESSI).toBe(true);
  const pos = [{ position_id: 'p1', symbol: 'BTCUSDT', side: 'long', qty: '1', entry_price: '1' }];
  const brain = renderToStaticMarkup(<BrainCloseControls positions={pos} readOnly={false} allowCloseAll={false} />);
  expect(brain).toContain('Bot dismesso');
  expect(brain).not.toMatch(/<button(?![^>]*disabled)[^>]*>[^<]*Chiudi/);
  const classic = renderToStaticMarkup(<ClassicCloseControls portfolio="falco" positions={pos} canClose />);
  expect(classic).not.toContain('Chiudi tutte');
  expect(classic).toContain('Chiusura manuale non ancora disponibile');
});
