# Q-Studio Desktop download website

Independent public website for QIRIS's free Desktop preview and original research project library. Application development remains in [PiraticaX/Q-Studio](https://github.com/PiraticaX/Q-Studio).

## Architecture

- GitHub Pages serves static HTML/CSS/JS on `q-studio.qiris.in`.
- GitHub Releases stores the two preview installers, 30 project archives and the complete library bundle. Binaries are not committed to Git history.
- A visitor enters name, email, optional phone and affirmative download-purpose consent.
- Formspree forwards a `download_requested` notification to `info@qiris.in`, the public alias of the QIRIS business mailbox.
- Only after the service acknowledges the request does the browser start the selected release download. No visitor download email is sent.
- Public release assets can be downloaded independently; this flow is not authentication, DRM, an installation counter or evidence of a completed download.
- No AWS resources, hosted Q-Studio API, database server, SMTP password, private API key or visitor-data Git repository is involved.

## Development

Run `python3 scripts/build_site.py`, `python3 -m unittest discover -s tests`, and serve this folder locally with any static HTTP server.

Browser tests use `npm ci` and `npm run test:browser`; install Playwright's Chromium on a clean machine. Tests intercept all notification requests, so they do not email the real inbox.

The project generator imports Q-Studio's scientific core: set `PYTHONPATH` to the application repository's `packages/quantum-core`, then run `python scripts/build_projects.py` with its NumPy/SciPy environment. Generated archives go into the ignored `release-assets/` folder. Update catalogue/checksums together. The import test requires `QSTUDIO_TEST_APP` pointing to a qualified Desktop executable and runs only in a disposable research workspace.

## Deployment

`main` publishes through `.github/workflows/pages.yml`. GitHub Pages must be enabled with Actions as the build source. The sole DNS change is a CNAME for `q-studio` to `piraticax.github.io`; leave the root website, MX and other mail records unchanged. Configure the Pages custom domain and enforce HTTPS once its certificate is provisioned.

`data/config.json` is public configuration, not secret storage. Its `formActivated` flag must stay false until the owner activates the Formspree linked recipient and a test notification is verified. Do not claim email delivery from an HTTP acknowledgement alone. See OPERATIONS.md.

## Release limits

The 1.1.1 packages are unsigned public previews. Mac notarisation and native Windows execution qualification are not complete. The website discloses this and does not present them as production-qualified signed releases. Scientific examples retain their bounded scope; reference outputs are labelled and tested rather than fake completed user runs.

## Rights

QIRIS branding and website design remain QIRIS Private Limited's property. The original sample-project permission is included in each archive. Third-party software and model licences remain separate. No visitor data belongs in this public repository.

The generated pages use relative links so the standard GitHub Pages URL remains usable during custom-domain DNS recovery. HTTPS certificate validation is never disabled by the qualification tests.
