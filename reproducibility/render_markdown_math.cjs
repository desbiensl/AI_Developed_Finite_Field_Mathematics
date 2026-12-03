#!/usr/bin/env node
// SPDX-License-Identifier: MIT
// Parse every expression separately and emit native MathML, as GitHub does.
// This is a pinned local compatibility check, not GitHub's hosted renderer.
const fs = require('node:fs');
const { mathjax } = require('@mathjax/src/js/mathjax.js');
const { TeX } = require('@mathjax/src/js/input/tex.js');
const { liteAdaptor } = require('@mathjax/src/js/adaptors/liteAdaptor.js');
const { RegisterHTMLHandler } = require('@mathjax/src/js/handlers/html.js');
const { SerializedMmlVisitor } = require('@mathjax/src/js/core/MmlTree/SerializedMmlVisitor.js');
const { STATE } = require('@mathjax/src/js/core/MathItem.js');


RegisterHTMLHandler(liteAdaptor());
// Match the packages used by GitHub's observed 4.1.3 converter that are relevant
// to this collection. Deliberately omit noundefined: undefined commands must
// cause a failure rather than be printed in red as if they had been rendered.
const configurations = {
  base: 'Base', ams: 'Ams', boldsymbol: 'Boldsymbol',
  mathtools: 'Mathtools', textcomp: 'Textcomp', textmacros: 'TextMacros',
};
for (const [name, config] of Object.entries(configurations)) {
  require(`@mathjax/src/js/input/tex/${name}/${config}Configuration.js`);
}
const packages = Object.keys(configurations);
const tex = new TeX({ packages, maxMacros: 1000, mathtools: { legacycolonsymbols: true } });
const document = mathjax.document('', { InputJax: tex });
const visitor = new SerializedMmlVisitor();
const request = JSON.parse(fs.readFileSync(0, 'utf8'));
const results = [];
for (const expression of request.expressions) {
  try {
    tex.reset();
    const node = document.convert(expression.tex, {
      display: expression.kind === 'display', end: STATE.CONVERT,
    });
    const mathml = visitor.visitTree(node);
    const errors = [];
    if (/<merror\b/.test(mathml)) errors.push('MathJax reported a TeX parse error');
    if (/<mlabeledtr\b/.test(mathml)) {
      errors.push('labelled MathML rows can stack characters in native browser rendering');
    }
    results.push({ errors, mathml: request.include_mathml || errors.length ? mathml : undefined });
  } catch (error) {
    results.push({ errors: [String(error)] });
  }
}
process.stdout.write(JSON.stringify({
  engine: 'MathJax', version: mathjax.version, output: 'native MathML', results,
}));
