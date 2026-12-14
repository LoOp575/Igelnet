# 01 — WPS IE association validation

Original file: `01_wps_ie_assoc_bypass.py`

## Reported behavior
The article reports that an association request containing a WPS vendor IE can take a path that skips RSN validation, even when the user-facing WPS setting is disabled.

## Code area
Association management handling; the article identifies `WPAValidateRSNIE`, `bWpsEnable`, and `WscConfMode`.

## Evidence
Reported as tested over the air on GL-MT6000, firmware 4.11.4, `mt_wifi` 7.6.7.1.

## Safe validation
Review the association decision path and verify that every accepted association has a valid RSN negotiation for the configured security mode. Use source-level unit tests with synthetic parsed-element structures; do not transmit crafted association requests to production networks.

## Expected invariant
A WPS information element must never disable RSN policy checks unless WPS is explicitly enabled and the request enters a valid WPS flow.
