# 04 — Data path before handshake completion

Original file: `04_preauth_plaintext_data.py`

## Reported behavior
The article reports that unencrypted data from a station may reach the network stack between association and completion/timeout of the WPA2 4-way handshake.

## Code area
RX data path and per-station handshake-completion gating, including `cmm_data.c`.

## Evidence
Reported as tested on a WPA2 guest network on the named device.

## Safe validation
Use code-level tests or packet-path mocks to verify that data-plane frames are dropped until the station's controlled port is authorized. Do not inject frames into a live network.

## Expected invariant
Only EAPOL handshake traffic is permitted before key installation and controlled-port authorization.
