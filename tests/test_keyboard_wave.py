"""Checks the data sent to the keyboards. Needs no keyboard."""
import importlib.machinery
import importlib.util
import pathlib
import unittest
from unittest import mock

SCRIPT = str(pathlib.Path(__file__).parent.parent / "keyboard-wave")
loader = importlib.machinery.SourceFileLoader("keyboard_wave", SCRIPT)
wave = importlib.util.module_from_spec(importlib.util.spec_from_loader("keyboard_wave", loader))
loader.exec_module(wave)


class ColorTest(unittest.TestCase):
    def test_starts_on_the_first_color_and_loops(self):
        self.assertEqual(wave.color_at(0), list(wave.PALETTE[0]))
        self.assertEqual(wave.color_at(3.25), wave.color_at(0.25))

    def test_stays_in_range(self):
        for step in range(-1000, 1000):
            for value in wave.color_at(step / 333):
                self.assertTrue(0 <= value <= 255)


class LaptopTest(unittest.TestCase):
    def test_every_key_is_sent_once(self):
        with mock.patch.object(wave.fcntl, "ioctl") as ioctl:
            wave.draw_laptop(3, 0.4)
        codes = []
        for call in ioctl.call_args_list:
            _, request, report = call.args
            self.assertEqual(request, 0xC20D4806)
            self.assertEqual(len(report), 525)
            self.assertEqual(bytes(report[:5]), b"\x00\x0c\x00\x66\x00")
            codes += [report[i] for i in range(5, 5 + 64 * 4, 4) if report[i] != 0xFF]
        self.assertEqual(sorted(codes), sorted(wave.LAPTOP_KEYS))


class Apex3Test(unittest.TestCase):
    def test_sends_brightness_and_colors_but_never_saves(self):
        with mock.patch.object(wave.os, "write") as write:
            wave.start_apex(3)
            wave.draw_apex(3, 0.4)
        reports = [call.args[1] for call in write.call_args_list]
        self.assertEqual([len(report) for report in reports], [33, 33])
        # 0x06 and 0x09 would write to the keyboard's own memory
        self.assertEqual([report[1] for report in reports], [0x0A, 0x0B])


if __name__ == "__main__":
    unittest.main()
