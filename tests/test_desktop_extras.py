import importlib.machinery
import importlib.util
import os
import tempfile
import unittest

BIN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bin")


def load(name):
    loader = importlib.machinery.SourceFileLoader(name.replace("-", "_"), os.path.join(BIN, name))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


class Extras(unittest.TestCase):
    def test_lid_values_are_checked_and_idle_conf_keeps_other_lines(self):
        c = load("nema-control")
        self.assertEqual(c.lid_command("suspend", "ignore")[-2:], ["suspend", "ignore"])
        self.assertRaises(ValueError, c.lid_command, "x; rm -rf /", "lock")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "idle.conf")
            c.set_key(path, "lock_seconds", 300)
            c.set_key(path, "battery_lock_seconds", 120)
            c.set_key(path, "battery_lock_seconds", 60)
            self.assertEqual(c.get_key(path, "battery_lock_seconds", "0"), "60")
            with open(path) as f:
                self.assertEqual(f.read(), "lock_seconds=300\nbattery_lock_seconds=60\n")

    def test_battery_detection(self):
        idle = load("nema-idle")
        with tempfile.TemporaryDirectory() as d:
            os.mkdir(os.path.join(d, "BAT0"))
            with open(os.path.join(d, "BAT0", "status"), "w") as f:
                f.write("Discharging\n")
            self.assertTrue(idle.on_battery(d))
        self.assertFalse(idle.on_battery("/nonexistent"))

    def test_history_is_unique_bounded_and_ignores_blank(self):
        h = load("nema-clipboard").History(limit=2)
        for t in ("a", "b", "a", " ", "c"):
            h.add(t)
        self.assertEqual(h.items, ["c", "a"])

    def test_idle_waits_for_inhibitors_and_full_screen(self):
        idle = load("nema-idle")
        self.assertTrue(idle.inhibited(lambda a: "(true,)" if a[0] == "gdbus" else ""))
        full = lambda a: "" if a[0] == "gdbus" else (
            "x # 0x1a" if "-root" in a else "_NET_WM_STATE_FULLSCREEN")
        self.assertTrue(idle.inhibited(full))
        self.assertFalse(idle.inhibited(lambda a: ""))
