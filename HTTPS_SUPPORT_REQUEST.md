# GitHub Pages custom-domain certificate provisioning request

Repository: https://github.com/PiraticaX/Q-Studio-Website
Custom domain: q-studio.qiris.in

Please investigate the Pages DNS-validation / certificate-provisioning state for this domain. Both authoritative GoDaddy nameservers ns47.domaincontrol.com and ns48.domaincontrol.com return CNAME q-studio.qiris.in → piraticax.github.io. Google and Cloudflare public DNS return that CNAME and the four GitHub Pages IPv4 and IPv6 addresses. No CAA restriction was found. The former AWS subdomain NS delegation was removed with the owner's approval.

The Pages health API instead reports has_cname_record=false, is_apex_domain=true and NotServedByPagesError. The Pages settings API returns https_certificate=null; normal HTTPS requests fail hostname verification. A controlled 15-minute removal and reattachment of the custom-domain binding was completed with the owner's approval and did not resolve the inconsistent validation result. Please refresh the server-side DNS validation and certificate request, or identify the exact DNS answers your resolver sees.

The public site deploys successfully. The standard GitHub Pages URL has valid HTTPS. No browser certificate warning or TLS validation has been bypassed. Please do not alter root qiris.in or its email records.

Latest public health result:

```json
{
  "domain": {
    "host": "q-studio.qiris.in",
    "uri": "http://q-studio.qiris.in/",
    "nameservers": "default",
    "dns_resolves": true,
    "is_proxied": false,
    "is_cloudflare_ip": false,
    "is_fastly_ip": false,
    "is_old_ip_address": false,
    "is_a_record": true,
    "has_cname_record": false,
    "has_mx_records_present": false,
    "is_valid_domain": true,
    "is_apex_domain": true,
    "should_be_a_record": true,
    "is_cname_to_github_user_domain": false,
    "is_cname_to_pages_dot_github_dot_com": false,
    "is_cname_to_fastly": false,
    "is_pointed_to_github_pages_ip": false,
    "is_non_github_pages_ip_present": true,
    "is_pages_domain": false,
    "is_served_by_pages": false,
    "is_valid": false,
    "reason": "Domain does not resolve to the GitHub Pages server. For more information, see <a href=\"https://docs.github.com/articles/setting-up-a-custom-domain-with-github-pages/\">documentation</a> (NotServedByPagesError).",
    "responds_to_https": true,
    "enforces_https": true,
    "https_error": null,
    "is_https_eligible": false,
    "caa_error": null
  },
  "alt_domain": {
    "host": "www.q-studio.qiris.in",
    "uri": "http://www.q-studio.qiris.in/",
    "nameservers": "default",
    "dns_resolves": false,
    "is_proxied": null,
    "is_cloudflare_ip": null,
    "is_fastly_ip": null,
    "is_old_ip_address": null,
    "is_a_record": null,
    "has_cname_record": null,
    "has_mx_records_present": null,
    "is_valid_domain": true,
    "is_apex_domain": false,
    "should_be_a_record": null,
    "is_cname_to_github_user_domain": null,
    "is_cname_to_pages_dot_github_dot_com": null,
    "is_cname_to_fastly": null,
    "is_pointed_to_github_pages_ip": false,
    "is_non_github_pages_ip_present": null,
    "is_pages_domain": false,
    "is_served_by_pages": null,
    "is_valid": false,
    "reason": "Domain's DNS record could not be retrieved. For more information, see <a href=\"https://docs.github.com/articles/setting-up-a-custom-domain-with-github-pages/\">documentation</a> (InvalidDNSError).",
    "responds_to_https": false,
    "enforces_https": false,
    "https_error": "recv_error",
    "is_https_eligible": false,
    "caa_error": "Dnsruby::NXDomain"
  }
}
```
