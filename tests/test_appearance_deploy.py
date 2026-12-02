import importlib.util
import json
from pathlib import Path
import plistlib

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("appearance", ROOT / "scripts/appearance.py")
appearance = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(appearance)


def test_updates_default_profile_only():
    prefs = {"Default Bookmark Guid": "local", "New Bookmarks": [
        {"Guid": "local", "Name": "Mine", "Command": "/bin/zsh"},
        {"Guid": "other", "Name": "Other"},
    ]}
    updated = appearance.iterm_profiles(prefs, {"Normal Font": "Menlo-Regular 14"})
    assert updated == [{"Guid": "local", "Name": "Mine", "Command": "/bin/zsh",
                        "Normal Font": "Menlo-Regular 14"}, prefs["New Bookmarks"][1]]
    assert "Normal Font" not in prefs["New Bookmarks"][0]
    assert plistlib.loads(plistlib.dumps(updated)) == updated


def test_merges_cursor_jsonc_and_reapply_is_stable(tmp_path):
    settings = tmp_path / "User/settings.json"
    settings.parent.mkdir()
    settings.write_text('''{
      // Keep this setting
      "editor.fontSize": 18,
      "some.url": "https://test.invalid/path",
      "workbench.colorCustomizations": {
        "[Example]": {"editor.background": "#111111",},
      },
    }''')
    values = {"workbench.colorTheme": "Cursor Dark",
              "workbench.colorCustomizations": {"terminal.background": "#15191f"}}
    appearance.cursor_settings(settings, values, True)
    assert "// Keep this setting" in settings.read_text()
    appearance.cursor_settings(settings, values, False)
    contents = settings.read_text()
    data = json.loads(contents)
    assert data["some.url"] == "https://test.invalid/path"
    assert data["editor.fontSize"] == 18
    assert data["workbench.colorCustomizations"] == {
        "[Example]": {"editor.background": "#111111"}, "terminal.background": "#15191f"}
    appearance.cursor_settings(settings, values, False)
    assert settings.read_text() == contents
    assert len(list(settings.parent.glob("settings.json.bak.*"))) == 1


def test_first_cursor_settings_is_created(tmp_path):
    settings = tmp_path / "User/settings.json"
    values = {"workbench.colorTheme": "Cursor Dark"}
    appearance.cursor_settings(settings, values, True)
    assert not settings.parent.exists()
    appearance.cursor_settings(settings, values, False)
    assert json.loads(settings.read_text()) == values
