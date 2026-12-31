from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from install import install

class Setup(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root/'.git').mkdir()

    def test_preview(self):
        self.assertEqual(install(self.root,['claude','copilot']),3)
        self.assertEqual(list(self.root.iterdir()),[self.root/'.git'])

    def test_repeat(self):
        agents = ['codex','claude','gemini','copilot','claude']
        self.assertEqual(install(self.root,agents,True),4)
        self.assertEqual(install(self.root,agents,True),0)
        self.assertIn('AGENTS.md',(self.root/'.github/copilot-instructions.md').read_text())

    def test_existing(self):
        for f in ['AGENTS.md','CLAUDE.md']:
            (self.root/f).write_bytes(b'keep me\r\n')
        self.assertEqual(install(self.root,['claude'],True),0)
        for f in ['AGENTS.md','CLAUDE.md']:
            self.assertEqual((self.root/f).read_bytes(),b'keep me\r\n')

    def test_link(self):
        (self.root/'.github').symlink_to(self.root,target_is_directory=True)
        with self.assertRaises(ValueError):
            install(self.root,['copilot'],True)
        self.assertFalse((self.root/'AGENTS.md').exists())

    def test_wrong_folder(self):
        with self.assertRaises(ValueError):
            install(self.root/'.git',apply=True)

    def test_broken_link(self):
        (self.root/'AGENTS.md').symlink_to(self.root/'absent')
        with self.assertRaises(ValueError):
            install(self.root,apply=True)
