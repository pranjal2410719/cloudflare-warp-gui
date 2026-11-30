# Security Policy

## Supported Versions

We provide security updates and patches for the current release branch of Cloudflare WARP Linux GUI.

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0.0 | :x:                |

---

## Reporting a Vulnerability

The maintainer takes security seriously. If you discover a potential security vulnerability in **Cloudflare WARP Linux GUI**, please do **NOT** open a public issue.

Instead, please report the vulnerability privately:

- **Primary Contact**: Pranjal Yadav
- **Email**: `2k24.cs1l.2410719@gmail.com`
- **Subject**: `[SECURITY VULNERABILITY] cloudflare-warp-gui`

Please include the following details in your report:
1. Detailed description of the vulnerability and attack vector.
2. Step-by-step instructions or proof-of-concept (PoC) demonstrating the issue.
3. Affected versions and environment configuration (OS distribution, desktop environment, Python version).
4. Proposed remediation or mitigation if available.

---

## Response & Disclosure Process

1. **Acknowledgment**: You will receive an acknowledgment of your report within 48 hours.
2. **Investigation**: The maintainer will investigate and assess severity.
3. **Patch Development**: A fix will be developed and verified privately.
4. **Coordinated Release**: A patched release (`1.0.x`) will be published to GitHub Releases and Debian package repositories with appropriate advisory credit to the reporter.

---

## Scope & Disclaimers

- This project is a local Linux desktop front-end for Cloudflare WARP.
- Vulnerabilities residing in the official Cloudflare WARP daemon (`warp-svc`, `warp-cli`) or Cloudflare's edge network infrastructure should be reported directly to Cloudflare's security program (e.g. via HackerOne).
