import unittest
from dataclasses import dataclass
from unittest.mock import Mock, call

from tools.preflight import JOINTS
from tools.read_registers import read_once


@dataclass
class Record:
    id: int


class ReadOnlyTests(unittest.TestCase):
    def test_read_sequence(self):
        bus = Mock()
        bus.read_calibration.return_value = {j: Record(i) for i, j in enumerate(JOINTS, 1)}
        bus.sync_read.return_value = dict.fromkeys(JOINTS, 1500)
        result = read_once(bus)
        self.assertEqual(result["registers"]["gripper"]["id"], 6)
        self.assertEqual(bus.mock_calls, [
            call.connect(), call.read_calibration(),
            call.sync_read("Present_Position", normalize=False),
            call.disconnect(disable_torque=False),
        ])

    def test_disconnect_after_read_failure(self):
        bus = Mock()
        bus.read_calibration.side_effect = OSError("missing servo")
        with self.assertRaises(OSError):
            read_once(bus)
        bus.disconnect.assert_called_once_with(disable_torque=False)

    def test_incomplete_read_rejected(self):
        bus = Mock()
        bus.read_calibration.return_value = {}
        bus.sync_read.return_value = {}
        with self.assertRaises(ValueError):
            read_once(bus)
        bus.disconnect.assert_called_once_with(disable_torque=False)
