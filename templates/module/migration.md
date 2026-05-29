# Legacy Overlay Migration Notes

When adapting legacy overlays to this template:

1. Add `module.json`.
2. Prefix command/agent file names with module namespace.
3. Add both pipeline target placeholders.
4. Ensure explicit cloud target handling for shared cloud commands.
5. Validate with `python scripts/ci/validate_repo.py`.
