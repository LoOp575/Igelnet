# 08 — Four-address peer bookkeeping

Original file: `08_four_address_client_removal.py`

## Reported behavior
The article describes incorrect client-record bookkeeping when a four-address frame claims that another station is behind the sender.

## Code areas
WDS/four-address peer registration, address-4 validation, and station ownership transitions.

## Evidence
Partial hardware validation was reported; the article notes that some victim-traffic redirection effects were not tested.

## Safe validation
Use state-machine tests to ensure a peer cannot claim an address already owned by an active station, and that registration requires an authenticated, authorized four-address peer.

## Expected invariant
Peer ownership changes are atomic, authenticated, and cannot silently evict an unrelated station.
