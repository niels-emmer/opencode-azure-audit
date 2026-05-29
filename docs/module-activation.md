# Module Activation Model

This platform uses a hybrid activation model.

## Layer 1: Profile Activation

Profiles define which module set is active:

- `base`: no cloud module
- `azure`: base + Azure cloud-platform module
- `aws`: base + AWS cloud-platform module
- `multi-cloud`: base + Azure + AWS modules
- `local-app`: base + local-app module

## Layer 2: Command Routing

Shared cloud commands route by explicit target:

- `/cloud-plan <target> ...`
- `/cloud-verify <target> ...`
- `/cloud-arch-review <target> ...`

`<target>` must be one of:

- `azure`
- `aws`

## Multi-Cloud Rule

When multiple cloud modules are active, target is mandatory for cloud-affecting commands.

No implicit target inference is allowed.

## Why This Model

- predictable behavior
- no silent cross-cloud drift
- reusable command interface for future modules
- separate local-app profile path without forcing cloud target semantics
