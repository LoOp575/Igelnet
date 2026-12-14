# 02 — Stale station state and zero-PMK handshake path

Original file: `02_zero_pmk_wps_path.py`

## Reported behavior
The article describes stale station metadata surviving a refused association, combined with a WPS shortcut that skips initialization of handshake state. A later handshake can therefore use unset key/address state.

## Code areas
Station-entry lifecycle, association state transitions, EAPOL-start handling, PMK initialization, and `GenRandom`.

## Evidence
Reported as tested over the air on the named GL-MT6000 firmware.

## Safe validation
Build state-machine unit tests that start with a refused association and assert that all per-station authentication, AKM, PMK, address, nonce, and handshake fields are cleared before a subsequent request is processed.

## Expected invariant
No handshake may start unless the station has completed the required authentication method and a valid PMK plus both peer addresses are present.
