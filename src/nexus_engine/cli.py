"""Command-line entry point."""
import argparse
import json
import sys

from .addons import ManifestError, load_manifest
from .capabilities import host_report


def main() -> int:
    parser = argparse.ArgumentParser(prog="nexus", description="KSU Nexus Engine tooling")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inspect", help="Show the current host/device probe status")
    addon = sub.add_parser("addon", help="Add-on utilities")
    addon_sub = addon.add_subparsers(dest="addon_command", required=True)
    validate = addon_sub.add_parser("validate", help="Validate a declarative add-on manifest")
    validate.add_argument("manifest")
    args = parser.parse_args()

    if args.command == "inspect":
        print(json.dumps(host_report().as_dict(), indent=2))
        return 0

    if args.command == "addon" and args.addon_command == "validate":
        try:
            manifest = load_manifest(args.manifest)
        except ManifestError as exc:
            print(f"Invalid manifest: {exc}", file=sys.stderr)
            return 2
        print(f"Valid add-on manifest: {manifest['id']} ({manifest['version']})")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
