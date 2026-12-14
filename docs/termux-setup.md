# Igelnet CLI on Termux

## Install

```sh
pkg update && pkg upgrade -y
pkg install git python bash coreutils -y
git clone https://github.com/LoOp575/Igelnet.git
cd Igelnet
python igelnet.py
```

## What it does

- Provides an interactive Python terminal menu.
- Reads device/OS details exposed to Termux.
- Runs the existing passive Wi-Fi inventory script.
- Saves reports under `reports/`.

No third-party Python packages are required.

## Limitations

Android restricts access to chipset identifiers, kernel modules, firmware logs,
and wireless driver details. Missing fields mean **inconclusive**, not safe.
This tool does not transmit test frames or execute exploit payloads. The
published research primarily concerns particular MediaTek Access Point driver
builds; an Android Wi-Fi client is not automatically exposed to the same flaws.

Only assess devices you own or are authorized to test. Do not include Wi-Fi
passwords, keys, or private network identifiers when sharing reports.
