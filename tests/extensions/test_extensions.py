# Copyright 2023 Canonical Ltd.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# For further info, check https://github.com/canonical/charmcraft

import re
from typing import Any

import pytest
from craft_cli.pytest_plugin import raises_craft_error
from overrides import override

from charmcraft import const, errors, extensions
from charmcraft.extensions.extension import Extension, SinglePlatformExtension


class FakeExtension(Extension):
    """A fake test Extension"""

    name = "fake-extension"
    bases = [("ubuntu", "22.04")]

    @classmethod
    def get_supported_bases(cls) -> list[tuple[str, str]]:
        """Return a list of tuple of supported bases."""
        return cls.bases

    @staticmethod
    def is_experimental(base: tuple[str, str] | None) -> bool:
        """Return whether or not this extension is unstable for given base."""
        return False

    def get_root_snippet(self) -> dict[str, Any]:
        """Return the root snippet to apply."""
        return {}

    def get_part_snippet(self) -> dict[str, Any]:
        """Return the part snippet to apply to existing parts."""
        return {}

    def get_parts_snippet(self) -> dict[str, Any]:
        """Return the parts to add to parts."""
        return {}


class ExperimentalExtension(FakeExtension):
    """A fake test Extension that is experimental"""

    name = "experimental-extension"
    bases = [("ubuntu", "22.04")]

    @staticmethod
    def is_experimental(base: tuple[str, str] | None) -> bool:
        return True


class InvalidPartExtension(FakeExtension):
    """A fake test Extension that has invalid parts snippet"""

    name = "invalid-extension"
    bases = [("ubuntu", "22.04")]

    @override
    def get_parts_snippet(self) -> dict[str, Any]:
        return {"bad-name": {"plugin": "dump", "source": None}}


class FullExtension(FakeExtension):
    """A fake test Extension that has complete behavior"""

    name = "full-extension"
    bases = [("ubuntu", "22.04")]

    @override
    def get_root_snippet(self) -> dict[str, Any]:
        """Return the root snippet to apply."""
        return {
            "terms": ["https://example.com/terms", "https://example.com/terms2"],
        }

    @override
    def get_part_snippet(self) -> dict[str, Any]:
        """Return the part snippet to apply to existing parts."""
        return {"stage-packages": ["new-package-1"]}

    @override
    def get_parts_snippet(self) -> dict[str, Any]:
        """Return the parts to add to parts."""
        return {"full-extension/new-part": {"plugin": "nil", "source": None}}


@pytest.fixture
def fake_extensions(stub_extensions):
    extensions.register(FakeExtension.name, FakeExtension)
    extensions.register(ExperimentalExtension.name, ExperimentalExtension)
    extensions.register(InvalidPartExtension.name, InvalidPartExtension)
    extensions.register(FullExtension.name, FullExtension)


def test_experimental_with_env(fake_extensions, tmp_path, monkeypatch):
    charmcraft_config = {
        "type": "charm",
        "name": "test-charm-name-from-charmcraft-yaml",
        "summary": "test summary",
        "description": "test description",
        "bases": [{"name": "ubuntu", "channel": "22.04"}],
        "extensions": [ExperimentalExtension.name],
    }
    monkeypatch.setenv(const.EXPERIMENTAL_EXTENSIONS_ENV_VAR, "1")
    project_root = tmp_path
    extensions.apply_extensions(project_root, charmcraft_config)


def test_experimental_no_env(fake_extensions, tmp_path):
    charmcraft_config = {
        "type": "charm",
        "name": "test-charm-name-from-charmcraft-yaml",
        "summary": "test summary",
        "description": "test description",
        "bases": [
            {
                "build-on": [
                    {"name": "ubuntu", "channel": "22.04", "architectures": ["amd64"]}
                ],
                "run-on": [
                    {"name": "ubuntu", "channel": "22.04", "architectures": ["amd64"]}
                ],
            }
        ],
        "extensions": [ExperimentalExtension.name],
    }
    expected_message = (
        f"Extension {ExperimentalExtension.name!r} is experimental on base(s): "
        "ubuntu@22.04"
    )
    with raises_craft_error(errors.ExtensionError, match=re.escape(expected_message)):
        extensions.apply_extensions(tmp_path, charmcraft_config)


def test_wrong_base(fake_extensions, tmp_path):
    charmcraft_config = {
        "type": "charm",
        "name": "test-charm-name-from-charmcraft-yaml",
        "summary": "test summary",
        "description": "test description",
        "bases": [
            {
                "build-on": [
                    {"name": "ubuntu", "channel": "20.04", "architectures": ["amd64"]}
                ],
                "run-on": [
                    {"name": "ubuntu", "channel": "20.04", "architectures": ["amd64"]}
                ],
            }
        ],
        "extensions": [FakeExtension.name],
    }
    expected_message = (
        f"Extension '{FakeExtension.name}' does not support base(s): ubuntu@20.04"
    )
    with raises_craft_error(errors.ExtensionError, match=re.escape(expected_message)):
        extensions.apply_extensions(tmp_path, charmcraft_config)


def test_invalid_parts(fake_extensions, tmp_path):
    charmcraft_config = {
        "type": "charm",
        "name": "test-charm-name-from-charmcraft-yaml",
        "summary": "test summary",
        "description": "test description",
        "bases": [{"name": "ubuntu", "channel": "22.04"}],
        "extensions": [InvalidPartExtension.name],
    }

    with pytest.raises(ValueError) as exc:
        extensions.apply_extensions(tmp_path, charmcraft_config)

    assert "Extension has invalid part names" in str(exc.value)


def test_apply_extensions(fake_extensions, tmp_path):
    charmcraft_config = {
        "type": "charm",
        "name": "test-charm-name-from-charmcraft-yaml",
        "summary": "test summary",
        "description": "test description",
        "bases": [{"name": "ubuntu", "channel": "22.04"}],
        "extensions": [FullExtension.name],
        "parts": {
            "my-part": {
                "plugin": "nil",
                "source": None,
                "stage-packages": ["old-package"],
            }
        },
    }

    applied = extensions.apply_extensions(tmp_path, charmcraft_config)

    # Part snippet extends the existing part
    parts = applied["parts"]
    assert parts["my-part"]["stage-packages"] == [
        "new-package-1",
        "old-package",
    ]

    # New part
    assert parts[f"{FullExtension.name}/new-part"] == {"plugin": "nil", "source": None}


def test_validate_with_base_key(tmp_path):
    yaml_data = {"base": "ubuntu@22.04"}
    ext = FakeExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("fake")  # Should not raise


def test_validate_with_shortform_bases_unsupported(tmp_path):
    yaml_data = {"bases": [{"name": "ubuntu", "channel": "20.04"}]}
    ext = FakeExtension(project_root=tmp_path, yaml_data=yaml_data)
    with pytest.raises(
        errors.ExtensionError, match=r"does not support base\(s\): ubuntu@20.04"
    ):
        ext.validate("fake")


def test_validate_with_unsupported_base_key(tmp_path):
    yaml_data = {"base": "ubuntu@20.04"}
    ext = FakeExtension(project_root=tmp_path, yaml_data=yaml_data)
    with pytest.raises(
        errors.ExtensionError, match=r"does not support base\(s\): ubuntu@20.04"
    ):
        ext.validate("fake")


def test_validate_overridden(tmp_path):
    called = False

    class OverriddenExtension(FakeExtension):
        def validate(self, extension_name: str):
            nonlocal called
            called = True
            super().validate(extension_name)

    yaml_data = {"base": "ubuntu@22.04"}
    ext = OverriddenExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("overridden")
    assert called


class MockSinglePlatformExtension(SinglePlatformExtension):
    @classmethod
    def get_supported_bases(cls) -> list[tuple[str, str]]:
        return [("ubuntu", "22.04"), ("ubuntu", "24.04")]

    @staticmethod
    def is_experimental(base: tuple[str, str] | None) -> bool:
        return False

    def get_root_snippet(self) -> dict[str, Any]:
        return {}

    def get_part_snippet(self) -> dict[str, Any]:
        return {}

    def get_parts_snippet(self) -> dict[str, Any]:
        return {}


def test_single_platform_extension_validation(tmp_path):
    # Test with 'base' key
    ext = MockSinglePlatformExtension(
        project_root=tmp_path, yaml_data={"base": "ubuntu@22.04"}
    )
    ext.validate("mock")

    # Test with single platform label
    ext = MockSinglePlatformExtension(
        project_root=tmp_path, yaml_data={"platforms": {"ubuntu@22.04:amd64": None}}
    )
    ext.validate("mock")

    # Test with multiple platforms, same base
    yaml_data = {"platforms": {"ubuntu@22.04:amd64": None, "ubuntu@22.04:arm64": None}}
    ext = MockSinglePlatformExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("mock")

    # Test with multiple bases in labels
    yaml_data = {"platforms": {"ubuntu@22.04:amd64": None, "ubuntu@24.04:amd64": None}}
    ext = MockSinglePlatformExtension(project_root=tmp_path, yaml_data=yaml_data)
    with pytest.raises(
        errors.ExtensionError, match="Extension does not support multiple bases"
    ):
        ext.validate("mock")

    # Test with build-for (list form)
    yaml_data = {"platforms": {"my-amd64": {"build-for": ["ubuntu@22.04:amd64"]}}}
    ext = MockSinglePlatformExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("mock")

    # Test with build-for (scalar form)
    yaml_data = {"platforms": {"my-amd64": {"build-for": "ubuntu@22.04:amd64"}}}
    ext = MockSinglePlatformExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("mock")

    # Test with unsupported base in platform label
    yaml_data = {"platforms": {"ubuntu@20.04:amd64": None}}
    ext = MockSinglePlatformExtension(project_root=tmp_path, yaml_data=yaml_data)
    with pytest.raises(
        errors.ExtensionError, match=r"does not support base\(s\): ubuntu@20.04"
    ):
        ext.validate("mock")
    # Test with different build-for
    yaml_data = {
        "platforms": {
            "my-amd64": {"build-for": ["ubuntu@22.04:amd64"]},
            "my-arm64": {"build-for": ["ubuntu@24.04:arm64"]},
        }
    }
    ext = MockSinglePlatformExtension(project_root=tmp_path, yaml_data=yaml_data)
    with pytest.raises(
        errors.ExtensionError, match="Extension does not support multiple bases"
    ):
        ext.validate("mock")


def test_validate_platforms_unsupported_base(tmp_path):
    yaml_data = {"platforms": {"ubuntu@20.04:amd64": None}}
    ext = FakeExtension(project_root=tmp_path, yaml_data=yaml_data)
    with pytest.raises(
        errors.ExtensionError, match=r"does not support base\(s\): ubuntu@20.04"
    ):
        ext.validate("fake")


def test_validate_platforms_supported_base(tmp_path):
    # '22.04' should pass if FakeExtension supports it
    yaml_data = {"platforms": {"ubuntu@22.04:amd64": None}}
    ext = FakeExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("fake")  # Should not raise


def test_validate_with_bases_legacy(tmp_path):
    # Legacy 'bases' should still work
    yaml_data = {"bases": [{"build-on": [{"name": "ubuntu", "channel": "22.04"}]}]}
    ext = FakeExtension(project_root=tmp_path, yaml_data=yaml_data)
    ext.validate("fake")
