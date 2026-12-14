# 05 — OWE association NULL dereference

Original file: `05_owe_null_deref_crash.py`

## Reported behavior
The article describes an OWE association parsing path that uses a Diffie-Hellman structure that was not allocated when a required key element is absent.

## Code area
OWE AKM selection, DH element parsing, allocation checks, and response construction.

## Evidence
Reported as causing a reboot on the named hardware/firmware.

## Safe validation
Add parser unit tests for absent, truncated, malformed, and oversized OWE DH elements. Assert graceful rejection and no dereference of absent state.

## Expected invariant
Response construction is impossible until a validated, allocated DH context exists.
