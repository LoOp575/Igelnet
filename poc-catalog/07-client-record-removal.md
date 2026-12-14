# 07 — Authentication-frame client-record removal

Original file: `07_auth_frame_client_removal.py`

## Reported behavior
The article reports paths where an unprotected authentication frame can remove a connected station record before the required SA Query/PMF protection check.

## Code area
AP authentication FSM, station-record teardown, and SA Query ordering; the article references `ap_mgmt_auth.c`.

## Evidence
Some cases were tested on hardware; other frame variants were only emulated or inferred from code.

## Safe validation
Test the state machine with mocked frame metadata. Verify that PMF-protected sessions cannot be removed until SA Query completes successfully or an authenticated teardown is received.

## Expected invariant
No station teardown occurs before the applicable robust-management-frame protection and SA Query checks.
