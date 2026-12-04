# SPDX-License-Identifier: MIT
"""Pipeline tests; the actual Pages build separately runs the real pinned renderer."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from types import SimpleNamespace
from xml.etree import ElementTree as ET
from html import escape

from build_site import (Builder, ROOT, prepare, render_math, insert_math, load_checker,
                        edition_paths, MATH_NS, SUPPORT)
from editorial_review import clean, CHANGES

# Used only when testing the overlay outside a checked-out repository.
# In CI the real extraction module is loaded instead.
TOKEN = re.compile(
    r'^ {0,3}(?P<fence>`{3,}|~{3,})(?P<info>[^\n]*)\n'
    r'(?P<block>.*?)^ {0,3}(?P=fence)[ \t]*$'
    r'|\$\x60(?P<shielded>[^\x60]+?)\x60\$'
    r'|(?P<code>`+)(?P<verbatim>.*?)(?P=code)'
    r'|\$\$(?P<display>.+?)\$\$'
    r'|(?<![\\\w])\$(?P<inline>[^\s$](?:[^$\n]*?[^\s$])?)\$(?!\d)',re.M|re.S)

def fixture_source_math(source):
    for m in TOKEN.finditer(source):
        if m['fence']:
            if m['info'].strip() == 'math':
                yield 'display',m['block'].strip()
        else:
            for k,kind in [('shielded','inline'),('display','display'),('inline','inline')]:
                if m[k] is not None:
                    yield kind,m[k].strip()
                    break


def stub_render(records, include_mathml):
    # A deterministic XML test double, NOT mathematical rendering.
    # Tests check orchestration, exact extraction, placement and failure behavior.
    return {'engine':'MathJax','version':'4.1.3','output':'native MathML','results':[
        {'errors':[], 'mathml':f'<math xmlns="{MATH_NS}"'+(' display="block"' if r['kind']=='display' else '')+f'><mtext>{escape(r["tex"])}</mtext></math>'}
        for r in records]}


def checker():
    if (ROOT/'reproducibility/check_markdown_math.py').is_file():
        mod = load_checker(ROOT)
        return SimpleNamespace(TOKEN=mod.TOKEN,source_math=mod.source_math,render=stub_render)
    return SimpleNamespace(TOKEN=TOKEN,source_math=fixture_source_math,render=stub_render)

SAMPLE = r'''---
title: Example manuscript
subtitle: Test metadata
date: 2 December 2026
---
# Abstract
Here is $`\lvert E[2](k)\rvert`$ and $x_1$ and a code example `$not_math$`.

| Expression | Meaning |
| --- | --- |
| $`a\mid b`$ | Divisibility |

<a id="result-7"></a>
# 1. Proposition

```math
\begin{aligned}
a&=b\\[0pt]
c&=d\qquad(1)
\end{aligned}
```

$$x^2+y^2$$

~~~python
print("$not_math$")
~~~

# Repeated

# Repeated

See [Proposition](#result-7) and [the second heading](#repeated-1).
'''

class BuildTests(unittest.TestCase):
    def test_math_and_anchors(self):
        item = prepare('Markdown/sample.md',SAMPLE,'Fallback',checker())
        self.assertEqual(item.title,'Example manuscript')
        self.assertEqual(item.subtitle,'Test metadata')
        self.assertEqual(len(item.records),5)
        self.assertEqual(item.records[0]['tex'],r'\lvert E[2](k)\rvert')
        self.assertEqual(item.records[3]['kind'],'display')
        html = insert_math(item.html,render_math(item.records,checker()))
        self.assertEqual(html.count('<math '),5)
        self.assertEqual(html.count('class="math-display"'),2)
        self.assertIn('id="result-7"',html)
        self.assertIn('id="repeated-1"',html)
        self.assertIn('$not_math$',html)
        self.assertIn('<table>',html)
        self.assertNotIn('FFMATHPLACEHOLDER',html)

    def test_renderer_failure(self):
        c = checker()
        c.render = lambda records,include: {'engine':'MathJax','version':'4.1.3','output':'native MathML','results':[{'errors':['bad TeX']}]}
        with self.assertRaisesRegex(ValueError,'bad TeX'):
            render_math([{'file':'sample','line':1,'kind':'inline','tex':'x'}],c)

    def test_duplicate_insertion(self):
        with self.assertRaisesRegex(ValueError,'count mismatch'):
            insert_math('FFMATHPLACEHOLDER00000000END'*2,['<math/>'])

    def test_no_duplicate_title(self):
        item=prepare('test.md','# Test title\n\n## Abstract\n\nText.\n','fallback',checker())
        self.assertEqual(item.title,'Test title')
        self.assertNotIn('<h1',item.html)
        self.assertIn('id="test-title"',item.html)

    def fixture(self, root, missing_anchor=False):
        catalog=json.loads((ROOT/'website/articles.json').read_text())
        for a in catalog:
            path=root/a['source']; path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(SAMPLE + ('\n[Broken](#missing-anchor)\n' if missing_anchor else '')+'\n[Verification]('+('../' if path.parent.name=='Markdown' else '../../')+'VERIFICATION.md#evidence)\n',encoding='utf-8')
            for target in edition_paths(a['source']).values():
                file=root/target;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(b'fixture only')
        for s in SUPPORT:
            (root/s).write_text('# Documentation\n\n## Evidence\n\nText.\n')
        (root/'README.md').write_text('# Readme\n')
        (root/'google5ce3f8ebb7c6dfdf.html').write_text('fixture-verification')
        (root/'website/assets').mkdir(parents=True)
        shutil.copy2(ROOT/'website/assets/style.css',root/'website/assets/style.css')
        return catalog

    def test_full_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);out=root/'build/site';out.mkdir(parents=True)
            cat=self.fixture(root)
            report=Builder(root,out,cat,checker()).build()
            self.assertEqual(report['html_pages'],16)
            self.assertEqual(report['math_expressions'],55)
            self.assertEqual(report['status'],'PASS')
            self.assertEqual((out/'google5ce3f8ebb7c6dfdf.html').read_text(),'fixture-verification')
            self.assertTrue((out/'Markdown/01_Osculation_and_Divisor_Reduction.html').exists())
            self.assertNotIn('rendering repairs',(out/'index.html').read_text())
            self.assertEqual(len(ET.parse(out/'sitemap.xml').getroot()),16)

    def test_broken_anchor_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);out=root/'build/site';out.mkdir(parents=True)
            cat=self.fixture(root,True)
            with self.assertRaisesRegex(ValueError,'missing published anchor'):
                Builder(root,out,cat,checker()).build()

    def test_editorial_cleanup(self):
        old='\n'.join(x[0] for x in CHANGES)+'\nThe mathematical proof is pending specialist review.\n'
        new,changes=clean(old)
        self.assertEqual(len(changes),4)
        self.assertNotIn('forbidden-operator',new)
        self.assertIn('exact congruences and formal coverage',new)
        self.assertIn('The mathematical proof is pending specialist review.',new)

if __name__ == '__main__':
    unittest.main()
