# Connecting mlblueprnt.org to GitHub Pages

Checked against GitHub's Pages docs in December 2026:
[managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site),
[verifying a domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages),
[HTTPS](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https).
Re-check the IP list on the first link before you enter it; GitHub occasionally updates it.

Do the steps in this order: **verify first**, then set the domain. That closes the takeover window.

## 1. Verify the domain in your account (prevents takeover)

1. GitHub > your profile picture > **Settings** > **Pages** (under "Code, planning, and automation").
2. **Add a domain** > enter `mlblueprnt.org` > **Add domain**.
3. GitHub shows a `TXT` record, named like `_github-pages-challenge-Retraecing.mlblueprnt.org`, with a value.
4. Add that TXT record at your registrar (step 2 below shows where). Wait for it to propagate, then click **Verify**.

Verification also covers subdomains such as `www`.

## 2. DNS records at the registrar

On Spaceship: **Domain Manager** > click `mlblueprnt.org` > **Nameservers & DNS** (keep the Spaceship nameservers) > **Advanced DNS**. Delete any parking or URL-redirect records Spaceship added, then add the records below.

Create these records for `mlblueprnt.org` (remove any other `A`/`AAAA`/`ALIAS` records on `@`, and any wildcard `*` record; they block the HTTPS certificate):

| Type | Name / host | Value |
|---|---|---|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |
| CNAME | `www` | `retraecing.github.io` |
| TXT | (from step 1) | (from step 1) |

The `www` CNAME points at your user site host, **not** at the repo name. GitHub then redirects `www.mlblueprnt.org` to `mlblueprnt.org`.

## 3. Set the custom domain on the repo

1. Repo **BluePRNT** > **Settings** > **Pages**.
2. **Build and deployment > Source**: choose **GitHub Actions** (the workflow in `.github/workflows/ci.yml` deploys the site).
3. **Custom domain**: type `mlblueprnt.org` > **Save**. GitHub runs a DNS check.

**Is a `CNAME` file needed?** No. With an Actions deploy, GitHub ignores any `CNAME` file and uses the value in Settings. The build still writes one (from `html_baseurl`), which is harmless.

## 4. HTTPS

1. After the DNS check passes, GitHub requests a certificate. This can take up to about an hour (sometimes up to 24 hours).
2. When the **Enforce HTTPS** box becomes clickable, tick it.

## 5. Check DNS propagation

```powershell
Resolve-DnsName mlblueprnt.org -Type A
Resolve-DnsName mlblueprnt.org -Type AAAA
Resolve-DnsName www.mlblueprnt.org -Type CNAME
```

On macOS/Linux: `dig mlblueprnt.org +noall +answer -t A` (and `-t AAAA`, `www.mlblueprnt.org -t CNAME`).
The answers should match the table above. A public checker such as dnschecker.org shows propagation worldwide.

## 6. Base URL

Already set: `html_baseurl = "https://mlblueprnt.org/"` in `book/conf.py`.

## 7. Check the short links

After deploy, open `https://mlblueprnt.org/start`, `/m00`, `/m01`, `/m02`, `/project`, `/teachers`. CI already checks every short link resolves in the built site.
