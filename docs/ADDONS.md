# Add-on development

## Philosophy

Add-ons extend the product without expanding the trusted core unnecessarily. The first format is declarative JSON metadata and UI contributions. Executable extensions are out of scope until a real sandbox and permission broker exist.

## Manifest

See `schemas/addon-manifest.schema.json` and `addons/example-addon/manifest.json`.

Required fields:
- `id`: stable reverse-domain identifier.
- `name`: human-readable title.
- `version`: add-on version.
- `engine_api`: compatible engine API version.
- `description`: concise purpose.
- `permissions`: minimal requested capability list.

## Validate locally

```bash
nexus addon validate addons/example-addon/manifest.json
```

## Compatibility

Declare the minimum engine API. Do not claim device support unless the add-on checks the relevant capability and handles missing/unknown states gracefully.

## Future execution model

Any future executable add-on system must define signing, provenance, isolation, resource limits, permission prompts, update policy, revocation, audit logs, and rollback. A manifest permission list alone is not a sandbox.
