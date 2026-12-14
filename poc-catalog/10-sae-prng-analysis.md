# 10 — SAE random-generator analysis

Original file: `sae_state_search.py`

## Reported behavior
The article describes a 32-bit LFSR-style generator used for values involved in SAE, alongside a separate nonce-generation issue involving `GenRandom`.

## Code areas
`RandomByte`, `GenRandom`, entropy initialization, and cryptographic key/nonce generation.

## Evidence
The article reports analysis of WPA3 captures and inspection of the target's generator behavior. Exact applicability depends on driver build and vendor patches.

## Safe validation
Review source and binary call sites. Verify that cryptographic operations use the operating system CSPRNG and that no deterministic uptime/tick-derived state is used for secrets. Statistical tests alone cannot establish cryptographic security.

## Expected invariant
All secret keys, SAE ephemeral values, and security-critical nonces come from a vetted CSPRNG with correct error handling.
