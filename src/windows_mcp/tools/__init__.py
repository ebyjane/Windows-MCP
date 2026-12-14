"""tools subpackage — registers all MCP tool definitions on a FastMCP instance."""

import os

from windows_mcp.tools import (
    app, clipboard, control_status, display, filesystem, input, multi,
    notification, process, registry, scrape, shell, snapshot,
)

_MODULES = [
    control_status, app, display, shell, filesystem, snapshot, input, scrape,
    multi, clipboard, process, notification, registry,
]

# This profile excludes shell, filesystem, scrape, clipboard, process and registry.
# JARVIS uses its existing Commander for workspace files and approved command IDs.
_JARVIS_MODULES = [
    control_status, app, display, snapshot, input, multi, notification,
]


def register_all(mcp, *, get_desktop, get_analytics, profile: str | None = None):
    """Register the full upstream profile or the restricted JARVIS desktop profile.

    The JARVIS profile is defense in depth, not authorization. JARVIS must still
    approve each call through its argument-bound tool gateway.
    """
    selected = (profile or os.getenv("WINDOWS_MCP_PROFILE", "full")).strip().lower()
    if selected == "full":
        modules = _MODULES
    elif selected == "jarvis":
        modules = _JARVIS_MODULES
    else:
        raise ValueError(f"Unknown Windows-MCP profile: {selected}")
    for mod in modules:
        mod.register(mcp, get_desktop=get_desktop, get_analytics=get_analytics)
