# Igelnet — MediaTek Wi-Fi Security Research

This repository tracks the MediaTek `mt_wifi` security research published in **SAEnguine: Wifi Auth Bypass (and more) on Mediatek Routers** (2026-12-12).

## Scope

This is a defensive research and regression-testing repository. It records the published PoC inventory, affected code areas, evidence level, and mitigations. It does **not** reproduce operational payloads or runnable exploit chains for unauthorized Wi-Fi access, client disruption, key recovery, or router crashes.

## Research baseline

The article reports direct over-the-air testing on a GL.iNet Flint 2 (GL-MT6000), firmware 4.11.4, driver `mt_wifi` 7.6.7.1. Other findings were derived from source review or emulation and must not be treated as hardware-confirmed.

## Published PoC inventory

| File in original research | Topic | Defensive tracking |
|---|---|---|
| `01_wps_ie_assoc_bypass.py` | WPS information-element association validation | [01 record](poc-catalog/01-wps-ie-association.md) |
| `02_zero_pmk_wps_path.py` | Stale station state / zero-PMK handshake / dependent 4-address path | [02 record](poc-catalog/02-zero-pmk-handshake.md) |
| `03_stale_sae_zero_pmk.py` | Stale WPA3 SAE login state | [03 record](poc-catalog/03-stale-sae-state.md) |
| `04_preauth_plaintext_data.py` | Data forwarding before handshake completion | [04 record](poc-catalog/04-preauth-data.md) |
| `05_owe_null_deref_crash.py` | OWE parsing / NULL dereference | [05 record](poc-catalog/05-owe-null-deref.md) |
| `06_msg4_null_deref_crash.py` | EAPOL message-role confusion / NULL dereference | [06 record](poc-catalog/06-eapol-role-confusion.md) |
| `07_auth_frame_client_removal.py` | Client station-record removal / PMF handling | [07 record](poc-catalog/07-client-record-removal.md) |
| `08_four_address_client_removal.py` | Four-address peer bookkeeping | [08 record](poc-catalog/08-four-address-bookkeeping.md) |
| `09_pmf_category_bit.py` | Protected Management Frames category-bit validation | [09 record](poc-catalog/09-pmf-category-validation.md) |
| `sae_state_search.py` | Weak PRNG state analysis affecting SAE | [PRNG record](poc-catalog/10-sae-prng-analysis.md) |

The filenames above identify the original research artifacts. They are not copied into this repository as executable attack tools. Follow the source attribution in [references/SAEnguine.md](references/SAEnguine.md).

## Repository layout

- `poc-catalog/`: one research record per published PoC or closely related finding.
- `docs/`: evidence matrix, scope, and mitigation notes.
- `defensive-tests/`: safe checks and regression-test design that do not transmit attack frames.
- `references/`: source attribution and research limitations.

## Rules for contributions

1. Keep tests passive or confined to an isolated, explicitly authorized lab.
2. Do not add credential bypass, key-recovery, client-kick, packet-redirection, or crash-triggering payloads.
3. Record device model, firmware, driver version, test method, and evidence level.
4. Distinguish hardware validation, emulation, source analysis, and inference.
5. Never label a finding fixed without checking the exact vendor firmware build.

## Status

Initial catalog and defensive documentation. No exploit PoC has been reproduced or run by this repository.
