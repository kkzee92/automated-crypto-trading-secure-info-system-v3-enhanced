# Cyber & Data Security Architecture (Enhanced v3)

## Threat Model (Expanded)
- Compromised API keys (most common vector)
- Host compromise (VPS, local machine, container, supply chain)
- Supply-chain / dependency attacks (malicious packages)
- Misconfiguration or insider risk
- Data leakage of positions, strategies, PII, or keys
- Exchange or protocol risk (for any live path)
- AI/agent injection or prompt-based attacks (if integrated with agents)
- Network interception or MITM

## Layered Defense (Zero-Trust Inspired)
1. **Least Privilege Permissions**
   - Read + Trade only
   - **Never** enable Withdraw, Futures (unless explicitly isolated), or Margin on bot keys
   - Separate keys per function / bot / asset class where practical
   - Regular key rotation

2. **Network Controls**
   - IP allow-list on exchange API key (mandatory)
   - Host firewall (only necessary outbound to exchange + data sources)
   - Prefer private networking / VPC / VPN where possible
   - Certificate pinning for critical connections where feasible

3. **Secrets Management**
   - Environment variables or dedicated secrets manager (AWS Secrets Manager, HashiCorp Vault, GCP Secret Manager, etc.)
   - Never hardcode, never commit, never log secrets
   - Encrypt at rest if any local persistence is used
   - Use short-lived credentials when possible

4. **Sub-Accounts & Capital Isolation**
   - Dedicated sub-account with only allocated paper or live capital
   - Main holdings stay completely separate
   - Hard limits on capital exposure

5. **Audit & Monitoring**
   - Structured logging of signals, risk decisions, and any API interactions (no secrets)
   - Anomaly detection on trade sizes, frequency, or unexpected withdrawals
   - Independent kill switch / circuit breaker
   - Alerting on risk gate triggers

6. **Host Hardening**
   - Minimal OS image, regular updates, automated patching
   - Non-root process, capability dropping
   - 2FA on all accounts (exchange, GitHub, cloud, email)
   - Immutable infrastructure where possible

7. **Data Security**
   - Encrypt sensitive local data (positions, history) if stored (AES-256)
   - Least data retention (auto-purge old logs)
   - Access controls on any dashboard or database
   - No PII collection

8. **CI/CD Security Gates**
   - Automated linting, dependency scanning
   - Secret scanning in commits
   - Permission checks in workflows

## Implementation Notes
- `key_manager.py`: Loads exclusively from environment; raises if missing; supports validation placeholders
- `audit_logger.py`: Structured event logging with timestamps
- Risk manager is strategy-agnostic and can veto any signal
- Indicators module provides real RSI/ATR for multi-factor decisions
- Future: integrate real permission introspection via exchange APIs, secrets backends, encrypted local stores, and on-chain monitoring for DeFi

**Never enable withdrawal on bot keys. Prefer paper trading indefinitely. This system defaults to paper mode.**
