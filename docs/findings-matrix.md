# Findings matrix

Source: [SAEnguine](../references/SAEnguine.md). This matrix is a research index, not an assertion that every issue is exploitable on every device.

| ID | Finding | Main component / area | Evidence described by article | Defensive priority |
|---|---|---|---|---|
| F01 | WPS IE can bypass RSN validation path | Association handling; WPAValidateRSNIE / WPS state | Hardware | Critical |
| F02 | Stale station state plus missing PMK/address initialization | Association state and 4-way handshake | Hardware | Critical |
| F03 | Stale WPA3 SAE authentication record | SAE station bookkeeping / PMKID handling | Hardware + emulation detail | Critical |
| F04 | Plaintext data accepted before handshake completion | RX data path | Hardware | High |
| F05 | OWE element path can dereference an unallocated DH structure | OWE association parser | Hardware | High |
| F06 | EAPOL message-role confusion can reach NULL AP state | EAPOL peer/client-role handling | Hardware | High |
| F07 | Authentication frame can remove a connected station record | AP authentication FSM / SA Query | Hardware for specified cases; others emulated/source | High |
| F08 | Four-address bookkeeping can remove or redirect client state | WDS / four-address peer tracking | Partial hardware validation | High |
| F09 | PMF category-bit inconsistency | Robust action-frame validation and dispatch | Hardware for tested categories | High |
| F10 | Predictable 32-bit PRNG state used by SAE | RandomByte / SAE secret generation | Hardware capture analysis | Critical |
| F11 | Group master key and group nonce may share generated value | GenRandom / group-key setup | Memory inspection and code analysis | High |
| F12+ | Bounds, integer overflow, NULL dereference, unchecked dispatch, state exhaustion, MIC validation, bridge learning, relay, and configuration issues | Multiple management/action/data handlers | Mostly emulation or source analysis | Varies |

## Evidence labels

- **Hardware**: directly tested over the air on the named device/firmware.
- **Emulation**: exercised in the author's emulation harness, not necessarily the target firmware.
- **Source analysis**: inferred from source or disassembly.
- **Partial**: only part of the claimed behavior was demonstrated.
- **Inference**: effect follows from code path but was not directly demonstrated.

## Review checklist

For each vendor firmware build, record:

- Exact model and hardware revision.
- Firmware release and build hash.
- Driver version and module hash.
- Whether authentication is handled in-kernel or by hostapd.
- Whether WPS, WDS/four-address, fast roaming, OWE, WPA2, and WPA3 are enabled.
- Whether vendor patches differ from upstream MediaTek source.
- Evidence method and reproducible, non-destructive observations.
