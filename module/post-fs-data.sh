#!/system/bin/sh
# Passive scaffold only. Do not write to sysfs, change thermal policy, or alter properties.
MODDIR=${0%/*}
LOG="$MODDIR/nexus-passive.log"
{
  echo "KSU Nexus Engine passive module started"
  echo "No system settings were changed."
  date 2>/dev/null
} >> "$LOG"
exit 0
