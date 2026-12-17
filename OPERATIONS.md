# Download notifications and privacy operations

## Activation and truthful state

1. Verify that info@qiris.in receives mail through its business-mailbox alias. No SMTP credential is used by this site.
2. Send one clearly marked owner test to Formspree from the deployed site's origin.
3. The mailbox owner must click the legitimate Formspree recipient verification link. This authorises the service to forward requests to that receiver; no password should be shared in chat or committed.
4. Send a second marked test and inspect receipt at info@qiris.in/bmdk@qiris.in. Confirm name, email, optional phone, item, event, request time, notice version and consent declaration.
5. Set formActivated=true only after activation and receipt are verified, rebuild, commit and publish. Test the live form once with owner-controlled details and remove the test messages afterwards.

A successful service response is not proof of mailbox delivery, download completion or installation. Provider failure must not display success or start a download. Tests cover this behaviour. Monitor the mailbox and provider availability. Do not silently replace this with a different data processor.

## Data minimisation and storage

Name/email are required by this particular request flow; phone is optional. There is no marketing checkbox because no marketing is requested or authorised. Do not add these contacts to a campaign, WhatsApp, sales-calling or unrelated list. Adult requestors use their own details; no verified parental-consent service is implemented.

Formspree's free plan permits 50 submissions per month and displays the last 30 days in its dashboard. Monitor quota and delivery; reaching the quota can stop gated downloads. Dashboard visibility is not a guarantee of permanent erasure. Its privacy policy describes US and other international processing. QIRIS must review its processor arrangements and enforce its retention procedure before claiming legal compliance.

The GoDaddy business mailbox is the working record store. Assign a restricted-access Download requests folder/rule if supported. Enforce the 30-day retention target by an available mailbox retention rule or an accountable periodic deletion procedure. Do not claim automated deletion if no rule is configured. Keep only specific documented legal/security exceptions and handle provider deletion requests when appropriate. No copies in public GitHub issues, commits, Actions logs, spreadsheets shared by link, analytics tools or unapproved backups.

## Rights and grievance handling

Use info@qiris.in as the public privacy/grievance route. Acknowledge and handle access, correction, withdrawal and erasure requests under applicable law. Verify control of the requesting email proportionately before exposing records. Search the restricted mailbox and authorised exports, arrange provider erasure where applicable, record completion without unnecessary personal details, and explain any lawful retention exception.

## Incident procedure

Contain unauthorised access or disclosure, restrict the affected processor/mailbox, preserve only necessary incident evidence, investigate and meet applicable notification duties. Escalate to the business's responsible privacy/legal contact. No breach-response or compliance certification is implied merely by publishing a privacy page.

## Official references reviewed 16 December 2026

- MeitY DPDP Rules: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
- GitHub Pages limits and permitted use: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- GitHub release assets: https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases
- Formspree integration and account limits: https://help.formspree.io/
- Formspree privacy terms: https://formspree.io/legal/privacy-policy/

This site distributes a free local research preview and contains no purchase or commercial SaaS transaction flow. Reassess hosting terms before adding commerce or a hosted paid service.

## Security and legal qualification limits

TLS certificates authenticate the domain and encrypt transport; they do not certify DPDP compliance. The public notice makes no such claim. DPDP commencement is phased; review the operative provisions and processor contracts with qualified counsel. Assign a named operational privacy owner, verify the business contact details, enable strong authentication on GitHub/Formspree/mailbox accounts and enforce the actual retention procedure before claiming completion. No account MFA or mailbox deletion rule was silently configured by this website change.

GitHub Pages controls response headers and TLS configuration. The site supplies a restrictive meta CSP but cannot claim custom frame-ancestors, HSTS or Permissions-Policy response headers that the hosting platform does not expose for configuration. Submission is refused in frames and on production HTTP pages; this does not replace a server-side frame-ancestors policy. The Formspree endpoint is public by design; its enabled spam filtering and quota must be monitored. Client validation is not a server-side access-control boundary.
