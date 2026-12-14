# 06 — EAPOL message-role confusion and NULL dereference

Original file: `06_msg4_null_deref_crash.py`

## Reported behavior
The article describes a message-3-shaped EAPOL frame reaching client-role processing on an access point, where the code expects an associated upstream AP context that does not exist.

## Code areas
EAPOL role dispatch, interface role checks, peer-state validation, and message-4 construction.

## Evidence
Reported as causing a reboot on the named hardware/firmware.

## Safe validation
Unit-test role dispatch with AP, station, and uninitialized interface contexts. Assert that role-inappropriate EAPOL messages are rejected before state access.

## Expected invariant
EAPOL handlers must be selected by explicit interface role and validated handshake state, not solely by frame shape.
