import unittest

import codeocean.components
import codeocean.models.components


class TestComponents(unittest.TestCase):
    def test_top_level_module_reexports_models_components(self):
        """codeocean.components must expose the same classes as codeocean.models.components, not copies."""
        public = [
            name for name, value in vars(codeocean.models.components).items()
            if isinstance(value, type) and value.__module__ == codeocean.models.components.__name__
        ]
        self.assertTrue(public)
        for name in public:
            with self.subTest(name=name):
                self.assertIs(getattr(codeocean.components, name), getattr(codeocean.models.components, name))
