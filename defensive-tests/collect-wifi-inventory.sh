#!/usr/bin/env bash
# Igelnet passive Wi-Fi adapter inventory
# Read-only: does not inject frames, change interfaces, or test exploitability.
set -u

section() { printf '\n===== %s =====\n' "$1"; }
have() { command -v "$1" >/dev/null 2>&1; }

section "SYSTEM"
printf 'Date: '; date -Is 2>/dev/null || date
printf 'Kernel: '; uname -r 2>/dev/null || echo unknown
printf 'OS: '; ( . /etc/os-release 2>/dev/null; echo "${PRETTY_NAME:-unknown}" )

section "WIRELESS INTERFACES (iw)"
if have iw; then
  iw dev 2>&1
else
  echo "iw not installed. On Debian/Ubuntu: sudo apt install iw"
fi

section "NETWORK DEVICE DRIVER DETAILS"
found=0
for p in /sys/class/net/*; do
  [ -e "$p" ] || continue
  iface=${p##*/}
  [ -d "$p/phy80211" ] || [ -L "$p/phy80211" ] || continue
  found=1
  echo
  echo "Interface: $iface"
  printf 'MAC: '; cat "$p/address" 2>/dev/null || echo unknown
  printf 'Driver: '
  if [ -L "$p/device/driver" ]; then
    basename "$(readlink -f "$p/device/driver")"
  else
    echo "not exposed in sysfs"
  fi
  printf 'Device path: '; readlink -f "$p/device" 2>/dev/null || echo unknown
  if have ethtool; then
    echo "-- ethtool -i $iface"
    ethtool -i "$iface" 2>&1
  fi
done
[ "$found" -eq 1 ] || echo "No wireless interface found under /sys/class/net."

section "PCI DEVICES"
if have lspci; then
  lspci -nnk 2>&1 | grep -i -A3 -B1 -E 'network controller|wireless|wi-fi' || true
else
  echo "lspci not installed (optional: pciutils)"
fi

section "USB DEVICES"
if have lsusb; then
  lsusb 2>&1 | grep -i -E 'mediatek|ralink|wireless|wi-fi|802\.11' || echo "No obvious USB Wi-Fi entry matched; inspect full lsusb output if needed."
else
  echo "lsusb not installed (optional: usbutils)"
fi

section "LOADED WI-FI RELATED MODULES"
if have lsmod; then
  lsmod | grep -i -E 'mtk|mediatek|mt76|mt_wifi|rt2|ath|iwl|brcm|rtl' || echo "No common Wi-Fi module name matched."
fi

section "FIRMWARE LOG HINTS"
if have dmesg; then
  dmesg 2>/dev/null | grep -i -E 'firmware.*(mediatek|mtk|wifi)|mtk.*firmware|mt_wifi|mt76' | tail -n 40 || echo "No matching firmware log lines (permission or no match)."
else
  echo "dmesg unavailable"
fi

section "NEXT STEP"
echo "Send this report to Igelnet for a preliminary chipset/driver assessment."
echo "Do not include passwords, Wi-Fi keys, or private network names."
echo "This inventory alone cannot prove a device vulnerable or not vulnerable."
