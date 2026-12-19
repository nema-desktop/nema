"""Tests for nema-snap (geometry) and nema-settings (reading and writing the settings files)."""
import importlib.machinery
import importlib.util
import os
import tempfile
import unittest

BIN = os.path.join(os.path.dirname(__file__), "..", "bin")


def load(name):
    path = os.path.join(BIN, name)
    loader = importlib.machinery.SourceFileLoader(name.replace("-", "_"), path)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


class SnapGeometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snap = load("nema-snap")

    def test_halves_and_quarters_cover_the_work_area(self):
        area = (0, 0, 1280, 760)
        z = self.snap.zone_rect
        self.assertEqual(z("left", area), (0, 0, 640, 760))
        self.assertEqual(z("right", area), (640, 0, 640, 760))
        self.assertEqual(z("topleft", area), (0, 0, 640, 380))
        self.assertEqual(z("bottomright", area), (640, 380, 640, 380))

    def test_odd_sizes_leave_no_gap(self):
        left, right = self.snap.zone_rect("left", (0, 0, 1281, 700)), self.snap.zone_rect("right", (0, 0, 1281, 700))
        self.assertEqual(left[0] + left[2], right[0])
        self.assertEqual(right[0] + right[2], 1281)

    def test_thirds_fill_the_width(self):
        parts = [self.snap.zone_rect(n, (100, 0, 1500, 800)) for n in ("third-left", "third-center", "third-right")]
        self.assertEqual(parts[0][0], 100)
        self.assertEqual(parts[-1][0] + parts[-1][2], 1600)
        self.assertEqual(parts[0][0] + parts[0][2], parts[1][0])

    def test_edge_zones(self):
        box, z = (0, 0, 1280, 800), self.snap.edge_zone
        self.assertEqual(z(0, 400, box), "left")
        self.assertEqual(z(1279, 400, box), "right")
        self.assertEqual(z(640, 0, box), "maximize")
        self.assertEqual(z(0, 0, box), "topleft")
        self.assertEqual(z(1279, 799, box), "bottomright")
        self.assertEqual(z(30, 799, box), "bottomleft")
        self.assertIsNone(z(640, 400, box))
        self.assertIsNone(z(5, 400, box))


try:
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk  # noqa: F401
    HAVE_GTK = True
except (ImportError, ValueError):
    HAVE_GTK = False


@unittest.skipUnless(HAVE_GTK, "GTK is not installed")
class SettingsFiles(unittest.TestCase):
    def setUp(self):
        self.mod = load("nema-settings")
        self.dir = tempfile.TemporaryDirectory()
        self.mod.PREFS = os.path.join(self.dir.name, "wm", "preferences")
        self.mod.NEMA_CONF = os.path.join(self.dir.name, "nema.conf")
        self.mod.schedule_shell_restart = lambda: None            # no desktop shell in the test

    def tearDown(self):
        self.dir.cleanup()

    def test_preference_is_replaced_in_place(self):
        self.mod._write(self.mod.PREFS, '# comment\nTaskBarAtTop=0\n# TaskBarAutoHide=0\nTimeFormat="%I:%M %p"\n')
        self.mod.set_pref("TaskBarAtTop", 1)
        self.mod.set_pref("TimeFormat", "%H:%M")
        text = self.mod._read(self.mod.PREFS)
        self.assertIn("TaskBarAtTop=1\n", text)
        self.assertIn('TimeFormat="%H:%M"\n', text)
        self.assertIn("# comment", text)
        self.assertEqual(text.count("TaskBarAtTop"), 1)
        self.assertEqual(self.mod.get_pref("TaskBarAtTop", "0"), "1")
        self.assertEqual(self.mod.get_pref("TimeFormat", ""), "%H:%M")

    def test_commented_key_is_not_replaced_but_added(self):
        self.mod._write(self.mod.PREFS, "# TaskBarAutoHide=0\n")
        self.mod.set_pref("TaskBarAutoHide", True)
        text = self.mod._read(self.mod.PREFS)
        self.assertIn("# TaskBarAutoHide=0\n", text)
        self.assertIn("\nTaskBarAutoHide=1\n", text)

    def test_missing_file_is_created_and_default_is_used(self):
        self.assertEqual(self.mod.get_pref("SnapMove", "1"), "1")
        self.mod.set_pref("SnapMove", 0)
        self.assertEqual(self.mod.get_pref("SnapMove", "1"), "0")

    def test_nema_conf_values(self):
        self.mod._write(self.mod.NEMA_CONF, '# comment\nNEMA_DISABLE=""\nNEMA_KBD_LAYOUTS="us,ara"   # layouts\n')
        self.assertEqual(self.mod.get_conf("NEMA_KBD_LAYOUTS"), "us,ara")
        self.mod.set_conf("NEMA_DISABLE", "nema-network nema-snap")
        self.mod.set_conf("NEMA_DESKTOP_SHOW", "home")
        self.assertEqual(self.mod.get_conf("NEMA_DISABLE"), "nema-network nema-snap")
        self.assertEqual(self.mod.get_conf("NEMA_DESKTOP_SHOW"), "home")
        self.assertIn("# comment", self.mod._read(self.mod.NEMA_CONF))


if __name__ == "__main__":
    unittest.main()
