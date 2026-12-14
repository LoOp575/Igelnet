# Defensive regression tests

This directory is reserved for passive checks and isolated unit tests. No wireless frame injection or exploit payloads belong here.

## Initial test plan

1. **Association policy:** every accepted association satisfies the configured RSN policy.
2. **Station-state reset:** rejected association and disconnect clear all transient authentication and handshake state.
3. **Handshake gate:** data-plane traffic is blocked until key installation and controlled-port authorization.
4. **SAE cache lifecycle:** PMKID, identity, and expiration are validated; disconnect invalidates stale state.
5. **OWE parser:** absent, truncated, malformed, and oversized elements are rejected without memory access faults.
6. **EAPOL role separation:** AP and station handlers cannot be crossed by frame-shape confusion.
7. **PMF validation:** normalized action category is used consistently for robust-frame validation and dispatch.
8. **PRNG audit:** security-critical values use the OS/kernel CSPRNG; no uptime-derived deterministic generator is used.

## Test evidence format

For each test, record: test ID, source commit, firmware/driver build, test harness, expected result, observed result, and evidence level. Do not test against networks or devices without explicit authorization.
