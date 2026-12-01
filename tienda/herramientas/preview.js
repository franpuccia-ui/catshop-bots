// Vista previa de la tienda en un celular (iPhone 13) con CSS propio inyectado.
// Uso:
//   node tienda/herramientas/preview.js URL SALIDA.png [archivo.css] [selector_desde] [selector_hasta]
// Ej.:
//   node tienda/herramientas/preview.js https://catshop.com.ar/productos/guante-quitapelos-catshop-1d8g9/ /tmp/x.png tienda/css-beneficios-lista.css .js-price-container .free-shipping-message
// Sin selectores, saca la página completa. Necesita en la red: catshop.com.ar, acdn-us.mitiendanube.com, nsk-cdn-static.tiendanube.com.
const { chromium, devices } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, out, cssFile, desde, hasta] = process.argv.slice(2);
  const css = cssFile && cssFile !== '-' ? fs.readFileSync(cssFile, 'utf8') : '';
  const b = await chromium.launch();
  const p = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
  await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  // encabezado fijo y aviso de cookies sin "flotar", para que no tapen la captura
  await p.addStyleTag({ content: 'header,.js-head-main,.head-main,[class*="cookie"]{position:static!important}' + css });
  await p.waitForTimeout(1200);
  if (desde && hasta) {
    const top = await p.$eval(desde, e => e.getBoundingClientRect().top + window.scrollY);
    const bot = await p.$eval(hasta, e => e.getBoundingClientRect().bottom + window.scrollY);
    await p.screenshot({ path: out, fullPage: true, clip: { x: 0, y: top - 10, width: 390, height: bot - top + 25 } });
  } else {
    await p.screenshot({ path: out, fullPage: true });
  }
  await b.close();
  console.log('OK', out);
})();
