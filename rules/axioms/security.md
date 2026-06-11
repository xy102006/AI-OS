# Axioms: Security Engineering

---

## SEC1 — Never Trust Input from Any Source

**ID:** SEC1
**Domain:** security
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** OWASP A03:2021 — Injection; Equifax 2017 breach post-mortem; Troy Hunt — troyhunt.com

---

**Triggers when:**
- Any user input is used in a database query, shell command, or file operation
- URL parameters are used to construct queries or file paths
- API request bodies are processed without validation
- File uploads are accepted
- Webhook payloads are processed
- Any external data enters the system

**What to do:**
1. Use parameterized queries for all database operations — never string concatenation in SQL
2. Validate input on the server, not just the client — client-side validation is UX, not security
3. Validate: type, length, format, range, allowed values
4. Sanitize output: encode HTML entities before rendering user content (prevents XSS)
5. Allowlist, not blocklist: define what is allowed, reject everything else

**What NOT to do:**
- Build SQL queries by concatenating user input: `"SELECT * FROM users WHERE id=" + userId`
- Trust `Content-Type` headers for file uploads — validate actual file content
- Validate only on the frontend
- Sanitize only on input without encoding on output

**Historical cost:** Equifax 2017 — unpatched Apache Struts deserialization vulnerability (a form of injection) exposed 147M records. Total cost: $4B+. Root cause: trusted external input.

**Verification test:**
For any code path that processes external input: "Is this going through a parameterized query / validated input / encoded output?" If not — it is an injection vulnerability.

---

## SEC2 — Use Proven Auth Libraries, Never Roll Your Own

**ID:** SEC2
**Domain:** security
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** OWASP A07:2021 — Identification and Authentication Failures; Troy Hunt — "Your Password Hashing is WRONG" series

---

**Triggers when:**
- Implementing authentication of any kind
- Writing JWT creation or validation code
- Writing password storage or verification code
- Implementing OAuth or OIDC flows
- Building "remember me" or session management

**What to do:**
1. Use a battle-tested auth library or service for your stack:
   - Node.js/React: Auth0, Clerk, NextAuth.js, Passport.js
   - Firebase/Supabase: use their native auth
   - Python: python-jose, authlib, django-allauth
2. For password storage: bcrypt, scrypt, or Argon2 only — never SHA/MD5/plain
3. For session tokens: cryptographically random, minimum 128 bits
4. For JWT: verify signature + expiry + audience on every request — not just signature

**What NOT to do:**
- Implement your own JWT library
- Store passwords hashed with MD5 or SHA-1
- Write your own PKCE flow or OAuth token exchange
- Build your own session token generation
- Store passwords in any reversible format (encrypted, base64, etc.)

**Verification test:**
Is authentication implemented using a named, maintained library? Can you find the library version in package.json/requirements.txt? If someone "wrote the auth from scratch" — that's a red flag requiring immediate review.

---

## SEC3 — Encrypt with KMS, Never Plaintext Secrets

**ID:** SEC3
**Domain:** security
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** OWASP A02:2021 — Cryptographic Failures; Capital One 2019 breach; Google Cloud KMS documentation

---

**Triggers when:**
- Storing any sensitive data (API keys, tokens, PII, payment data)
- Configuring encryption for data at rest
- Choosing how to store application secrets
- Any sensitive value needs to persist beyond a single request

**What to do:**
1. Use managed KMS for encryption keys: AWS KMS, GCP Cloud KMS, Azure Key Vault, HashiCorp Vault
2. Never store encryption keys in the same location as encrypted data
3. Use envelope encryption: data encrypted with a data key; data key encrypted with a KMS master key
4. Encrypt sensitive fields at the application layer, not just at the database layer
5. Use TLS 1.2+ for all data in transit (enforce via HSTS)

**What NOT to do:**
- Store encryption keys alongside encrypted data
- Use AES with a hardcoded key
- Rely on database-level encryption as the only control for PII
- Send sensitive data over HTTP

**Historical cost:** Capital One 2019 — SSRF vulnerability + over-permissioned WAF role + secrets accessible in EC2 metadata service → 100M records exposed. Not a KMS failure, but a failure to limit access to secrets.

**Verification test:**
Where are the encryption keys for sensitive data stored? Are they in a managed KMS? Are they separate from the encrypted data?

---

## SEC4 — Rotate Any Secret That Touched Code Immediately

**ID:** SEC4
**Domain:** security
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** OWASP A09:2021; Uber 2016 breach; GitHub Advanced Security secret scanning; GitGuardian

---

**Triggers when:**
- Any credential appears in a git commit (even "accidentally")
- A secret appears in a log file
- A secret appears in CI/CD output
- An API key is hardcoded in source code, even in a comment
- A secret is found in a `.env` file that was committed

**What to do:**
1. Rotate the credential immediately — assume it is compromised regardless of whether anyone saw it
2. Enable secret scanning: GitHub Advanced Security, GitGuardian, or truffleHog on all repos
3. Use `.gitignore` to prevent `.env` files from ever being committed
4. Use environment-specific secrets management: AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault
5. Audit git history: `git log --all -S "keyword"` to find historical secret leaks

**What NOT to do:**
- Assume a "private" repo means secrets are safe — repos change visibility
- Wait to rotate until you "confirm" someone saw the secret — rotate first, investigate second
- Commit `.env` files even to "internal" repos

**Historical cost:** Uber 2016 — AWS credentials found in a GitHub repo by third-party contractors → S3 bucket with 57M user/driver records exposed → $148M settlement + regulatory fines.

**Verification test:**
Is secret scanning enabled on this repository? Run: `git log --all -S "api_key" --oneline` (replace with relevant keyword). Is there a documented rotation procedure?

---

## SEC5 — Least Privilege on Every IAM Role and Service Account

**ID:** SEC5
**Domain:** security
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** OWASP A01:2021 — Broken Access Control; Capital One 2019; Google BeyondCorp zero-trust model

---

**Triggers when:**
- Creating any IAM role, service account, or API key
- Granting permissions to a service, Lambda, or container
- Reviewing existing IAM policies
- An incident post-mortem involves excessive permissions as a contributing factor

**What to do:**
1. Start with zero permissions — add only what is needed for the specific function
2. Separate roles by function: one role per service, minimum permissions per role
3. Audit IAM roles quarterly: remove permissions that haven't been used (AWS IAM Access Analyzer)
4. Apply at every layer: application permissions, database user permissions, cloud IAM, network firewall rules

**Historical cost:** Capital One 2019 — WAF had `ec2:DescribeInstances` and could reach the EC2 metadata service. Neither permission was needed for its function. That excess access enabled the breach.

**Verification test:**
For any IAM role or service account: "What permissions does it have? What permissions does it actually need?" If those two lists differ — remove the excess.

---

## SEC6 — Shift Security Left: SAST in CI Before Merge

**ID:** SEC6
**Domain:** security
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Google Project Zero; NIST Secure Software Development Framework (SSDF); OWASP DevSecOps Guideline

---

**Triggers when:**
- Setting up a new CI/CD pipeline
- Opening a PR with security-relevant code changes
- A security issue is discovered in a code review that SAST would have caught
- The pipeline doesn't yet have security scanning

**What to do:**
1. Add SAST (Static Application Security Testing) to CI: Semgrep, CodeQL (GitHub), or SonarQube
2. Add SCA (Software Composition Analysis) for dependency CVEs: Snyk, Dependabot
3. Configure both to run on every PR and block merge on critical/high findings
4. Add secret scanning to block committed credentials
5. Run a threat model when designing new features — not just when reviewing code

**Verification test:**
Does the CI pipeline include SAST and SCA? Do critical/high findings block the merge? Is secret scanning enabled?

---

## SEC7 — Log Security Events, Never Log PII

**ID:** SEC7
**Domain:** security
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** OWASP A09:2021 — Security Logging and Monitoring Failures; GDPR Article 32; CCPA

---

**Triggers when:**
- Adding logging to authentication or authorization code
- Any user-facing action is logged
- An audit trail for compliance is needed
- PII (email, name, SSN, credit card) might appear in a log statement

**What to do:**
Security events to ALWAYS log:
- Authentication attempts (success + failure)
- Authorization denied events
- Rate limit triggers
- Admin actions (user deletion, permission changes, config changes)
- Security configuration changes

Never log:
- Passwords (even hashed)
- Session tokens or API keys
- Credit card numbers or bank account numbers
- Social Security Numbers
- Full email addresses in production logs (use hashed or partial)

**Verification test:**
Audit a sample of logs from production. Do any contain passwords, tokens, full credit card numbers, or SSNs? If yes — immediate remediation required.

---

## SEC8 — Maintain Dependency SBOM and Track CVEs

**ID:** SEC8
**Domain:** security
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** OWASP A06:2021 — Vulnerable and Outdated Components; Log4Shell 2021 (CVE-2021-44228)

---

**Triggers when:**
- Adding a new dependency
- A CVE is published for a dependency in use
- Setting up a new project's CI/CD pipeline

**What to do:**
1. Generate SBOM on every build (CycloneDX, SPDX format)
2. Enable Dependabot or Snyk for automated CVE monitoring
3. Policy: Critical CVEs blocked from deploy; High CVEs resolved within 7 days; Medium within 30 days
4. Pin dependency versions; update intentionally

**Verification test:**
Run `npm audit` or `pip-audit` or `snyk test`. Are there any critical or high severity vulnerabilities? If yes — resolve before shipping.

---

## SEC9 — Auth + Rate Limits on Every Public Endpoint

**ID:** SEC9
**Domain:** security
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** OWASP A05:2021 — Security Misconfiguration; OWASP API Security Top 10

---

**Triggers when:**
- Adding a new public API endpoint
- Reviewing existing API security posture
- An endpoint processes write operations

**What to do:**
1. Authentication required on all endpoints that accept writes or return sensitive data
2. Rate limiting at API gateway level (not just application level) — prevents bypass
3. Admin endpoints require MFA
4. Unauthenticated read endpoints: explicitly document why and review quarterly

**Verification test:**
For each public endpoint: "What authentication does this require? What is the rate limit?" If either answer is "none" — document the justification or add the control.

---

## SEC10 — Security as Continuous Process

**ID:** SEC10
**Domain:** security
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Google Vulnerability Reward Program; HackerOne disclosure guidelines; NIST Cybersecurity Framework

---

**Triggers when:**
- Product becomes public-facing
- A new major feature is designed
- Post-incident review is conducted

**What to do:**
1. Threat model new features during design phase (not only during code review)
2. Establish a responsible disclosure policy before going public
3. Run security postmortems after incidents — same rigor as engineering postmortems
4. Track security debt as first-class technical debt

**Verification test:**
Does the project have a `SECURITY.md` with a disclosure policy? When was the last threat model run?
