# Static research website

This update adds a dedicated publishing layer to the existing repository. It uses the repository's own pinned MathJax 4.1.3 converter and Markdown extraction rules. No manuscript equations, LaTeX editions, PDFs, Word files, computational programs or formal declarations are modified by the overlay.

## 1. Apply the update in a Git checkout

Download or clone the current repository, then extract the ZIP contents into the repository root. The archive contains the new `website/` directory and `.github/workflows/publish_website.yml`; retain the existing `.github/workflows/verify.yml` and all other existing files. Do not replace the entire repository with this overlay.

From the root, with Python 3.12+ and Node.js 22 installed, run:

```sh
python -m pip install -r website/requirements.txt
npm ci --prefix reproducibility
python -m unittest discover -s website -p 'test_*.py' -v
python website/editorial_review.py
```

The last command is a dry run: inspect the proposed README changes and the candidate lines in the manuscripts and public documentation. The candidate list is not an instruction to delete content. Review each match for mathematical relevance, provenance and reproducibility. Apply the confirmed README-only changes with:

```sh
python website/editorial_review.py --write
python website/build_site.py
```

The known README passage concerning forbidden operators and stacked equation numbers is removed, along with two other obsolete presentation/maintenance statements. The scientific congruence update and evidence remain intact. Technical history remains in the repository audit files. Other editorial candidates are only reported, not automatically changed; any substantive manuscript edit should also be synchronized with its maintained source and other editions.

## 2. Preview and validate

The builder writes the site to `build/site/` and its machine-readable validation report to `build/website-report.json`. It uses a temporary directory and only replaces the site after a successful build. No generated HTML needs to be committed.

```sh
python -m http.server 8000 --directory build/site
```

Open http://localhost:8000/ in a browser. Check the homepage and all eleven articles, especially the displays in manuscripts 04, 06, 07 and supplement 10. Verify narrow-screen horizontal equation scrolling, numbered and aligned equations, reference links, PDF downloads and browser Find. Test Chrome, Firefox and Safari where available. Stop the preview server with Ctrl+C.

The builder validates one MathML element per extracted equation, native XML, display/inline mode, renderer errors, duplicate and missing anchors, local links, catalog coverage and the sitemap. Mathematical correctness is outside the scope of these publication checks. The historical manuscripts use their synchronized Markdown editions as web inputs; the canonical maintained LaTeX sources are not changed.

## 3. Commit and publish

Review the Git changes and update the repository's existing release manifest, because the verification workflow checks file hashes:

```sh
git add website .github/workflows/publish_website.yml README.md
python reproducibility/update_checksums.py
git add SHA256SUMS.txt
python reproducibility/check_repository.py --checksums
git diff --cached --stat
git commit -m "Publish research manuscripts as static HTML and native MathML"
```

A pull request to main runs the website tests and uploads a `website-preview` artifact without deploying. This is the preferred first integration: inspect its actual build and preview before merging. The workflow does not replace the existing verification workflow.

After a successful preview, in the repository settings choose **Pages > Build and deployment > Source > GitHub Actions**. Merge/push to main. Alternatively, if the commit was already pushed, open **Actions > Publish research website > Run workflow** and choose main. The workflow builds, validates, and deploys the site; it never deploys from a pull request. If GitHub prompts for deployment approval, approve the `github-pages` environment as appropriate.

Site: https://desbiensl.github.io/AI_Developed_Finite_Field_Mathematics/

Sitemap: https://desbiensl.github.io/AI_Developed_Finite_Field_Mathematics/sitemap.xml

The previous Google verification file is copied verbatim into the publication output if present. Submit the sitemap in Google Search Console under the project URL-prefix property, inspect the homepage and representative article URLs, and request indexing if desired. Indexing and ranking are not guaranteed. There is no dependency on a client-side mathematical renderer and no host-level robots policy is changed.

## 4. Future research

Keep editing the existing source formats. For a new article, add the entry (number, source path, short title, description) to `website/articles.json`; the build checks that the catalog covers the discovered edition sets. The separate legacy repository checks may also need their edition-count expectation updated. Then synchronize editions, validate, refresh checksums, and push. Stable article URL paths follow the existing Markdown paths with the `.html` suffix. References to original README sections resolve to GitHub because the new homepage has its own outline. Technical files not selected for publication link back to the repository. Existing PDFs, TeX and Word editions are copied to the website.

## Verification boundary for this overlay

The seven local regression tests were run against a synthetic eleven-manuscript repository with a deterministic XML test double for the renderer. They exercised extraction, placeholder preservation, inline/display placement, tables, code fences, cross-references, duplicate headings, renderer-error rejection, catalog generation, sitemap and verification-file copying, and broken-link rejection. The actual repository clone and its MathJax 4.1.3 dependency were unavailable in the authoring environment, so the real manuscript build, live browser presentation, and deployed result must be verified using the steps above. The workflow runs the actual pinned renderer, not the test double.
