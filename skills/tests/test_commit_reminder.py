"""The Stop hook nudges once about the agent's own uncommitted edits and ignores everything else."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parents[1] / "hooks" / "commit-reminder"


class CommitReminderTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(os.path.realpath(tmp.name))
        self.env = {**os.environ, "TMPDIR": str(root / "state")}
        self.env.pop("COMMIT_REMINDER", None)
        self.repo = root / "repo"
        self.repo.mkdir()
        for args in (["init", "-q"], ["config", "user.email", "t@t"], ["config", "user.name", "t"]):
            subprocess.run(["git", "-C", str(self.repo), *args], check=True)
        (self.repo / "mine.txt").write_text("a")
        (self.repo / "theirs.txt").write_text("a")
        self.git("add", ".")
        self.git("commit", "-qm", "init")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True)

    def hook(self, mode, **event):
        event = {"session_id": "s1", **event}
        r = subprocess.run([str(HOOK), mode], input=json.dumps(event), capture_output=True, text=True, env=self.env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout) if r.stdout.strip() else None

    def edit(self, name, text="b"):
        (self.repo / name).write_text(text)
        self.hook("mark", tool_name="Write", tool_input={"file_path": str(self.repo / name)})

    def test_blocks_stop_once_for_agent_edit(self):
        self.edit("mine.txt")
        reply = self.hook("stop")
        self.assertEqual(reply["decision"], "block")
        self.assertIn("mine.txt", reply["reason"])
        self.assertIsNone(self.hook("stop", stop_hook_active=True))

    def test_user_changes_alone_do_not_block(self):
        (self.repo / "theirs.txt").write_text("user edit")
        self.assertIsNone(self.hook("stop"))
        self.edit("mine.txt")
        reply = self.hook("stop")
        self.assertNotIn("theirs.txt", reply["reason"])

    def test_committed_and_new_untracked_files(self):
        self.edit("new.txt")
        self.assertIn("new.txt", self.hook("stop")["reason"])
        self.git("add", "new.txt")
        self.git("commit", "-qm", "add new")
        self.assertIsNone(self.hook("stop"))

    def test_secrets_and_non_repo_files_are_skipped(self):
        self.edit(".env", "KEY=1")
        outside = Path(self.env["TMPDIR"]).parent / "loose.txt"
        outside.write_text("x")
        self.hook("mark", tool_name="Write", tool_input={"file_path": str(outside)})
        self.assertIsNone(self.hook("stop"))


if __name__ == "__main__":
    unittest.main()
