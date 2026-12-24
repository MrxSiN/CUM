"""Independent dialect and continuation checks for the BF-authored filter."""
from pathlib import Path
import os
import tempfile
import unittest

from host.bytehost.errors import HostError
from host.bytehost.storage import digest
from host.bytehost.worker import map_file


@unittest.skipUnless(os.environ.get('BYTEHOST_NATIVE_INTEGRATION') == '1', 'Native annotated workers require explicit opt-in')
class NativeAnnotationTests(unittest.TestCase):
    def test_native_mapping_preserves_line_state_and_does_not_publish_rejected_code(self):
        worker = Path(os.environ['BYTEHOST_NATIVE_DIRECTORY']) / 'annotated_filter.exe'
        with tempfile.TemporaryDirectory(prefix='native-annotations-') as temporary:
            root = Path(temporary)
            key = root / 'checkpoint.key'
            key.write_bytes(os.urandom(32))
            source = root / 'input.bf'
            source.write_bytes(b' \t# .,[\x00\xff]\r\n,+.\n#tail')
            base = {'worker': {'executable': str(worker), 'sha256': digest(worker)},
                    'source': str(source), 'state_key': str(key), 'initial_state_hex': '0100',
                    'input_capacity_bytes': 4096, 'output_capacity_bytes': 65536,
                    'max_output_bytes': 1048576, 'timeout_seconds': 30}
            for width in (1, 7, 31):
                output = root / ('out-' + str(width))
                map_file(dict(base, destination=str(output), journal=str(root / ('state-' + str(width))), record_payload_bytes=width))
                self.assertEqual(output.read_bytes(), b',+.')
            source.write_bytes(b'+\n#valid\n+#inline')
            rejected = root / 'rejected'
            with self.assertRaises(HostError):
                map_file(dict(base, destination=str(rejected), journal=str(root / 'bad-state'), record_payload_bytes=1))
            self.assertFalse(rejected.exists())


if __name__ == '__main__': unittest.main()
