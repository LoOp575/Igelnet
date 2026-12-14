# 03 — Stale WPA3 SAE authentication state

Original file: `03_stale_sae_zero_pmk.py`

## Reported behavior
The article reports that a prior SAE-success record can persist after a client leaves and may be accepted without validating a fresh PMKID or a current SAE exchange.

## Code areas
SAE station records, PMKID validation, disconnect cleanup, and expiry.

## Evidence
Hardware behavior was reported; extended persistence was also observed in emulation.

## Safe validation
Unit-test disconnect, timeout, MAC reuse, reboot, and PMKID mismatch paths. Confirm records are invalidated on disconnect and expire according to a bounded lifetime.

## Expected invariant
A cached SAE record is usable only when its identity, PMKID, lifetime, and key context all match the current association.
