import pytest

from windows_mcp.tools import _JARVIS_MODULES, _MODULES, register_all


def _module_names(modules):
    return {module.__name__.rsplit(".", 1)[-1] for module in modules}


def test_jarvis_profile_registers_only_reviewed_desktop_modules():
    assert _module_names(_JARVIS_MODULES) == {
        "control_status",
        "app",
        "display",
        "snapshot",
        "input",
        "multi",
        "notification",
    }


def test_jarvis_profile_excludes_shell_and_system_mutation_modules():
    excluded = {"shell", "filesystem", "scrape", "clipboard", "process", "registry"}
    assert _module_names(_JARVIS_MODULES).isdisjoint(excluded)
    assert excluded.issubset(_module_names(_MODULES))


def test_full_profile_remains_the_default_upstream_profile():
    assert len(_MODULES) > len(_JARVIS_MODULES)


def test_unknown_profile_fails_closed_before_registration():
    with pytest.raises(ValueError, match="Unknown Windows-MCP profile"):
        register_all(None, get_desktop=lambda: None, get_analytics=lambda: None, profile="unknown")
