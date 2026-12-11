"""The dependency check must reject stale or unpinned reference inputs."""

import copy
import unittest

from tools.check_integrations import manifest_errors


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.sha = "a" * 40
        self.manifest = {"schema_version": "seed-g.integrations/1", "submodules": [
            {"path": "related/example", "commit": self.sha,
             "url": "https://github.com/example/example.git"}]}
        self.modules = '[submodule "related/example"]\npath = related/example\nurl = https://github.com/example/example.git\n'
        self.staged = f"160000 {self.sha} 0\trelated/example\n"

    def test_pins_agree(self):
        self.assertEqual([], manifest_errors(self.manifest, self.modules, self.staged))

    def test_stale_gitlink_is_rejected(self):
        self.assertTrue(manifest_errors(self.manifest, self.modules, self.staged.replace(self.sha, "b" * 40)))

    def test_branch_name_is_not_a_pin(self):
        changed = copy.deepcopy(self.manifest)
        changed["submodules"][0]["commit"] = "main"
        self.assertTrue(manifest_errors(changed, self.modules, self.staged))

    def test_unlisted_gitlink_is_rejected(self):
        self.assertTrue(manifest_errors(self.manifest, self.modules,
                                       self.staged + f"160000 {self.sha} 0\trelated/extra\n"))

    def test_url_change_is_rejected(self):
        self.assertTrue(manifest_errors(self.manifest, self.modules.replace("example.git", "changed.git"), self.staged))


if __name__ == "__main__":
    unittest.main()
