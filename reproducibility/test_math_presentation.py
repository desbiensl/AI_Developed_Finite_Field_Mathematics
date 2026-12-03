#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regressions for the actual forbidden-macro and vertical-equation failures.

Install reproducibility/requirements.txt and run npm ci --prefix reproducibility first:
python -m unittest discover -s reproducibility -p 'test_math_presentation.py'
"""
import importlib.util
from pathlib import Path
import unittest

import check_markdown_math as check


class MathPresentationRegression(unittest.TestCase):
    def test_github_forbidden_operator_is_detected(self):
        # This exact form occurred in manuscripts 06 and 07.
        self.assertTrue(check.restrictions(r"\operatorname{char}k\gt 3"))
        self.assertFalse(check.restrictions(r"\mathop{\mathrm{char}}\nolimits\,k\gt 3"))

    def test_native_labelled_row_is_rejected(self):
        # A TeX parse success alone previously missed the native MathML defect.
        records = [
            {"kind": "display", "tex": r"x+y=z\tag{1.1}"},
            {"kind": "display", "tex": r"x+y=z\qquad\text{(1.1)}"},
            {"kind": "display", "tex": r"\begin{aligned}x&=y\qquad\text{(1.1)}\\z&=w\qquad\text{(1.2)}\end{aligned}"},
        ]
        rendered = check.render(records, True)["results"]
        self.assertTrue(rendered[0]["errors"])
        self.assertIn("<mlabeledtr", rendered[0]["mathml"])
        self.assertFalse(rendered[1]["errors"])
        self.assertNotIn("<mlabeledtr", rendered[1]["mathml"])
        self.assertFalse(rendered[2]["errors"])
        self.assertEqual(rendered[2]["mathml"].count("<mtr>"), 2)

    def test_unknown_command_is_a_failure_and_does_not_poison_next_expression(self):
        rendered = check.render([
            {"kind": "inline", "tex": r"\thisCommandDoesNotExist{x}"},
            {"kind": "inline", "tex": r"\frac{x+1}{y}"},
        ], True)["results"]
        self.assertTrue(rendered[0]["errors"])
        self.assertFalse(rendered[1]["errors"])

    def test_markdown_code_examples_are_not_live_equations(self):
        source = ('```python\ntext = "$not_math$"\n```\n'
                  + r'Inline $`\mathbf F_q`$ and `price=$9`.' + '\n'
                  + '```math\nx+y=z\n```\n')
        self.assertEqual(list(check.source_math(source)),
                         [("inline", r"\mathbf F_q"), ("display", "x+y=z")])

    def test_bare_row_end_that_github_rewrites_is_rejected(self):
        for newline in ("\n", "\r\n", "\r"):
            with self.subTest(newline=repr(newline)):
                old = "\\begin{cases}x,&a,\\\\ \t" + newline + "y,&b.\\end{cases}"
                fixed = "\\begin{cases}x,&a,\\\\[0pt]" + newline + "y,&b.\\end{cases}"
                self.assertTrue(check.restrictions(old))
                self.assertFalse(check.restrictions(fixed))

    def test_portable_markdown_numbers_remain_print_equation_tags(self):
        path = Path(__file__).resolve().parents[1] / "research/build_supplement.py"
        spec = importlib.util.spec_from_file_location("supplement_build", path)
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        source = "```math\nx+y=z\\qquad\\text{(7.2)}\n```"
        self.assertIn(r"\tag{7.2}", build.portable_markdown(source, False))
        self.assertNotIn(r"\tag", build.portable_markdown(source, True))
        self.assertEqual(build.equation_label(r"x+y=z\qquad\text{(7.2)}"), "7.2")

    def test_word_setminus_keeps_native_equations_and_prose(self):
        from xml.etree import ElementTree as ET

        path = Path(__file__).resolve().parents[1] / "research/build_supplement.py"
        spec = importlib.util.spec_from_file_location("supplement_build", path)
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/math"
        root = ET.fromstring(
            '<document xmlns:m="' + namespace + '"><prose>\\</prose>'
            '<m:oMath><m:r><m:t>E</m:t></m:r><m:r><m:t>\\</m:t></m:r>'
            '<m:r><m:t>B</m:t></m:r></m:oMath><m:t>path\\name</m:t></document>'
        )
        self.assertEqual(build.normalize_word_set_differences(root), 1)
        self.assertEqual(root.find("prose").text, "\\")
        self.assertEqual([t.text for t in root.iter("{" + namespace + "}t")],
                         ["E", "∖", "B", "path\\name"])
        self.assertEqual(len(list(root.iter("{" + namespace + "}oMath"))), 1)
        self.assertEqual(build.normalize_word_set_differences(root), 0)

    def test_word_empty_alignment_row_preserves_all_equation_terms(self):
        from lxml import etree

        path = Path(__file__).resolve().parents[1] / "research/build_supplement.py"
        spec = importlib.util.spec_from_file_location("supplement_build", path)
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/math"
        root = etree.fromstring(('<document xmlns:m="' + namespace + '"><m:oMath><m:m>'
            '<m:mPr><m:mcs><m:mc><m:mcPr><m:mcJc m:val="right"/></m:mcPr></m:mc>'
            '<m:mc><m:mcPr><m:mcJc m:val="left"/></m:mcPr></m:mc></m:mcs></m:mPr>'
            '<m:mr><m:e><m:r><m:t>L</m:t></m:r></m:e><m:e><m:r><m:t>=exp(x)</m:t></m:r></m:e></m:mr>'
            '<m:mr><m:e/><m:e><m:r><m:t>=1+S*T+D*T^2+q*D*T^3</m:t></m:r></m:e></m:mr>'
            '</m:m><m:r><m:t>(3.1)</m:t></m:r></m:oMath></document>').encode())
        before = "".join(root.itertext())
        changes = build.normalize_word_native_math(root)
        self.assertEqual(changes["alignment_arrays"], 1)
        self.assertEqual("".join(root.itertext()), before)
        arrays = list(root.iter("{" + namespace + "}eqArr"))
        self.assertEqual(len(arrays), 1)
        self.assertEqual(len(arrays[0].findall("{" + namespace + "}e")), 2)
        self.assertEqual(len(list(root.iter("{" + namespace + "}oMath"))), 1)
        self.assertFalse(any(build.normalize_word_native_math(root).values()))

    def test_word_square_fence_retains_real_matrix_and_round_delimiters(self):
        from lxml import etree

        path = Path(__file__).resolve().parents[1] / "research/build_supplement.py"
        spec = importlib.util.spec_from_file_location("supplement_build", path)
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/math"
        root = etree.fromstring(('<document xmlns:m="' + namespace + '"><m:oMath>'
            '<m:d><m:dPr><m:begChr m:val="["/><m:endChr m:val="]"/></m:dPr><m:e><m:m>'
            '<m:mPr><m:mcs><m:mc><m:mcPr><m:mcJc m:val="right"/></m:mcPr></m:mc>'
            '<m:mc><m:mcPr><m:mcJc m:val="left"/></m:mcPr></m:mc></m:mcs></m:mPr>'
            '<m:mr><m:e/><m:e><m:r><m:t>a</m:t></m:r></m:e></m:mr>'
            '</m:m></m:e></m:d>'
            '<m:d><m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>'
            '<m:e><m:r><m:t>x</m:t></m:r></m:e></m:d></m:oMath></document>').encode())
        changes = build.normalize_word_native_math(root)
        self.assertEqual(changes, {"setminus_tokens": 0, "nonround_delimiters": 1, "alignment_arrays": 0})
        self.assertEqual("".join(root.itertext()), "[a]x")
        self.assertEqual(len(list(root.iter("{" + namespace + "}m"))), 1)
        self.assertEqual(len(list(root.iter("{" + namespace + "}d"))), 1)
        self.assertFalse(any(build.normalize_word_native_math(root).values()))

    def test_word_emoji_fallback_repairs_preserve_mathematical_context(self):
        from lxml import etree

        path = Path(__file__).resolve().parents[1] / "research/build_supplement.py"
        spec = importlib.util.spec_from_file_location("supplement_build", path)
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        root = etree.fromstring(('<document '
            'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" '
            'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<m:oMath><m:r><m:t>↪</m:t></m:r></m:oMath>'
            '<w:t>Proof done. ◻</w:t><w:t>◻ elsewhere</w:t></document>').encode())
        changes = build.normalize_word_reader_compatibility(root)
        self.assertEqual(changes["injection_arrows"], 1)
        self.assertEqual(changes["qed_squares"], 1)
        self.assertEqual("".join(root.itertext()), "↣Proof done. □◻ elsewhere")
        self.assertFalse(any(build.normalize_word_reader_compatibility(root).values()))


if __name__ == "__main__":
    unittest.main()
