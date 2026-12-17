# Publication status — 16 December 2026

## Published

- Independent repository: https://github.com/PiraticaX/Q-Studio-Website
- GitHub Pages workflow deployed main successfully.
- Custom domain configured: q-studio.qiris.in.
- GoDaddy: removed the four old q-studio AWS NS delegation records with owner approval; added CNAME q-studio → piraticax.github.io. Root website and mail records were preserved.
- Public prerelease desktop-v1.1.1 has 36 assets, including both installers, 30 projects, combined library and qualification/checksum files.
- GitHub installer SHA-256 digests match data/config.json.
- Website HTTP response is 200. HTTPS is not ready: GitHub API says the certificate does not exist yet. Never bypass the browser certificate warning or collect personal details over HTTP.

## Qualification completed

- Five site unit tests and desktop/mobile browser checks passed.
- All 30 project archives imported and ran in an isolated packaged Desktop profile with results checked against the supplied references.
- Browser form tests intercepted submission traffic; they do not establish real email delivery.
- Desktop installers remain public previews. Read release notes and APP_QUALIFICATION.md for signing and Windows execution limitations.

## Required before enabling downloads

1. Wait for public DNS delegation caches to expire and GitHub to issue a valid certificate; enable HTTPS enforcement and verify normal HTTPS access.
2. Resolve FormSubmit delivery. Owner-only activation submissions timed out without acknowledgement. A targeted FormSubmit search in the owner mailbox showed no results. No receipt or activation is claimed.
3. Activate the receiver at info@qiris.in, verify a real owner-controlled download notification, then set data/config.json formActivated to true and publish. Until then the site deliberately blocks personal-data submission and gated downloads.
4. Confirm the operator privacy/grievance details and enforce the documented retention procedure. Technical controls do not establish legal compliance by themselves.

The notification form records a download request, not a completed download or installation. No visitor contact details are stored in this repository or browser storage.

## Follow-up qualification

- Downloaded both complete published installers and bell-coherence.qstudio.zip from GitHub Releases. Their byte counts and SHA-256 hashes match SHA256SUMS.json. ZIP integrity passed. This verifies artifact delivery, not the still-disabled notification-gated browser flow.
- Public Google DNS resolves the subdomain CNAME to piraticax.github.io and all four GitHub Pages addresses. GitHub's domain check still reports the prior non-Pages destination; removing and reattaching the custom domain did not clear that result. Certificate issuance remains pending; HTTPS enforcement was attempted and rejected by GitHub because no certificate exists.
- Standard form, AJAX and Safari owner-only notification tests did not produce an acknowledged submission. FormSubmit activation and delivery remain unverified. A replacement service requires the owner's account/terms acceptance; no replacement has been enabled.
- Added a production HTTPS-only submission guard, independent of provider activation. No contact details are sent by the site on plain HTTP.

## Formspree migration completed

- Owner signed into Formspree and personally completed recipient verification. The form mljnllll routes notifications to info@qiris.in.
- Owner-only submission returned HTTP success with ok=true. Its notification was opened in the GoDaddy mailbox and the expected name, email, phone, item and event fields were verified.
- Website migrated to the Formspree endpoint and ok acknowledgement contract. Privacy notice v2026-12-16.2 discloses international processing and distinguishes dashboard visibility from deletion. Form activation is enabled; production HTTP submissions remain blocked.
- Mac, Windows and individual project notification/download choices pass isolated browser regression tests, including provider failure preventing download. Real notification-gated browser downloads still require valid domain HTTPS.
- Repaired the Pages artifact visibility race; publishing run 49828610543 succeeded.
- HTTPS readiness workflow checks twice per hour and enables enforcement only once GitHub provisions a certificate. It also requests provisioning once GitHub reports valid DNS. GitHub currently still reports the old non-Pages DNS result despite both authoritative nameservers and Google DNS returning the correct CNAME.
- Formspree free quota is 50 submissions per month; monitor quota and delivery before promoting the public launch. No visitor autoresponder or marketing integration is configured.

## Secure fallback end-to-end tests

During the owner-approved custom-domain reset, all three real browser flows at https://piraticax.github.io/Q-Studio-Website/ passed with ordinary certificate validation: Mac, Windows and Bell coherence project. Each received a real Formspree ok acknowledgement, started the selected download, saved the complete file and matched its published byte count and SHA-256. There were no browser JavaScript errors. The Mac and Windows notification messages were opened in the QIRIS mailbox and their item, filename, event and consent fields confirmed. These results do not yet establish custom-domain certificate success.

The repeatable live test is tests/live_downloads.cjs, guarded by explicit QSTUDIO_SEND_OWNER_TESTS=1. It sends owner-only notifications, consumes provider quota and downloads approximately 617 MB. Never enable it in routine CI or substitute real visitor data.

## Approved reset outcome and security qualification

The owner explicitly approved up to 20 minutes of interruption. The GitHub Pages custom-domain binding was removed, automatically reattached after 15 minutes, and verified as q-studio.qiris.in. The root domain and mail DNS were not modified. GitHub still returns https_certificate=null and a conflicting DNS-health classification; the server presents CN=*.github.io rather than a certificate covering q-studio.qiris.in. Therefore the custom-domain HTTPS goal remains blocked and no success is claimed. HTTPS_SUPPORT_REQUEST.md contains a reviewable public-data-only request; it has not been sent to GitHub support without explicit authorization.

Both app and project live fallback flows passed with certificate validation enabled, full file hashing and actual mailbox receipt verified for all three notifications. HTTP and iframe submission guards, strict provider/release origins, no contact-data browser storage, cache-versioned assets and the privacy/terms pages passed tests. The deployment actions are pinned to immutable official commits and build/deploy permissions are separated.

DPDP-related technical notices and rights/grievance procedures were improved. This does not establish independently reviewed legal compliance. The operator still needs verified public privacy contact details, enforced retention procedures and account-access controls. No legal or security certification is invented.
