# Primary research reference

- Title: SAEnguine: Wifi Auth Bypass (and more) on Mediatek Routers
- Author/site: subjective.work
- Published: 2026-12-12
- URL: https://subjective.work/blog/saenguine/en.html
- Original PoC collection: https://git.sr.ht/~paravoid/mtpoc

## Attribution and handling

The article describes a collection of PoCs and gives source links for the original files. This repository records their names, purpose, technical area, and defensive validation guidance. It does not mirror operational exploit source or payloads.

## Evidence caveat

The article says its "What's Tested" section was run over the air against a GL.iNet Flint 2 (GL-MT6000), firmware 4.11.4, driver 7.6.7.1. Its "What's Not" section is based on emulation or source/binary analysis, with only specifically identified exceptions. Do not generalize a result to all MediaTek chipsets, vendors, firmware branches, or driver versions.

## Original PoC names

- 01_wps_ie_assoc_bypass.py
- 02_zero_pmk_wps_path.py
- 03_stale_sae_zero_pmk.py
- 04_preauth_plaintext_data.py
- 05_owe_null_deref_crash.py
- 06_msg4_null_deref_crash.py
- 07_auth_frame_client_removal.py
- 08_four_address_client_removal.py
- 09_pmf_category_bit.py
- sae_state_search.py

The article also discusses additional findings without a separate PoC file, and code-review/emulation-only findings. Those are tracked separately in docs/findings-matrix.md.
