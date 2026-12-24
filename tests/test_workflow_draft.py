"""Workflow host checks; planner bytes come from the executed native case files."""
import json
import unittest
from pathlib import Path
from unittest.mock import patch
import tempfile

from host.bytehost.errors import HostError
from host.bytehost.storage import digest
from host.bytehost.vm import flow
from tests.reference import recorded

ROOT = Path(__file__).resolve().parents[1]


def plan(unit, request):
    result = recorded(unit, request)
    if not result or result[-1] or len(result) % 2 != 1:
        raise ValueError("planner refused plan")
    return list(zip(result[:-1:2], result[1:-1:2]))


class WorkflowDraftTests(unittest.TestCase):

    def test_each_plan_operand_is_present(self):
        for name in ("public-job", "private-vault-job", "java-job", "kotlin-job", "xax-job"):
            job = json.loads((ROOT / "config" / (name + ".example.json")).read_text())
            for command in range(1, 9):
                for opcode, operand in plan("cum", bytes([command, 1])):
                    if opcode != 22:
                        self.assertIn(str(operand), job["bindings"], (name, command, opcode))

    def test_service_failure_never_reaches_finalize(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            executable = directory / "placeholder"
            executable.write_bytes(b"not native; process mocked")
            spec = {"planner": {"executable": str(executable), "sha256": digest(executable)},
                    "planner_input_bytes": 2, "planner_timeout_seconds": 1, "planner_output_bytes": 100,
                    "journal": str(directory / "flow.json"), "bindings": {"1": {}, "2": {}}}
            with patch("host.bytehost.vm.checked", return_value={"stdout": bytes([49, 1, 17, 2, 0])}), \
                 patch.dict("host.bytehost.vm.SERVICES", {49: lambda _: (_ for _ in ()).throw(HostError("INJECTED", "stop"))}), \
                 patch("host.bytehost.vm.publish_tree") as finalize:
                with self.assertRaises(HostError):
                    flow(spec, 3)
                finalize.assert_not_called()


if __name__ == "__main__":
    unittest.main()
