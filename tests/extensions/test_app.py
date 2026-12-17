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
import copy
import pathlib

import pytest

from charmcraft import errors, extensions
from charmcraft.errors import ExtensionError
from charmcraft.extensions.app import (
    DjangoFrameworkV1,
    DjangoFrameworkV2,
    ExpressJSFrameworkFactory,
    ExpressJSFrameworkV1,
    FastAPIFrameworkFactory,
    FastAPIFrameworkV1,
    FlaskFrameworkFactory,
    FlaskFrameworkV1,
    FlaskFrameworkV2,
    GoFrameworkFactory,
    GoFrameworkV1,
    SpringBootFrameworkFactory,
    SpringBootFrameworkV1,
)

NON_OPTIONAL_OPTIONS = {
    "options": {
        "non-optional-string": {
            "description": "Example of a non-optional string configuration option.",
            "type": "string",
            "optional": False,
        }
    }
}


def make_flask_input_yaml():
    return {
        "type": "charm",
        "name": "test-flask",
        "summary": "test summary",
        "description": "test description",
        "bases": [{"name": "ubuntu", "channel": "22.04"}],
        "extensions": ["flask-framework"],
        "config": copy.deepcopy(NON_OPTIONAL_OPTIONS),
    }


@pytest.fixture(name="flask_input_yaml")
def flask_input_yaml_fixture():
    return make_flask_input_yaml()


def make_spring_boot_input_yaml():
    return {
        "type": "charm",
        "name": "test-springboot",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@24.04",
        "platforms": {"amd64": None},
        "extensions": ["spring-boot-framework"],
        "config": copy.deepcopy(NON_OPTIONAL_OPTIONS),
    }


@pytest.mark.parametrize(
    ("input_yaml", "experimental", "expected"),
    [
        (
            make_flask_input_yaml(),
            False,
            {
                "actions": FlaskFrameworkV1.actions,
                "assumes": ["k8s-api"],
                "bases": [{"channel": "22.04", "name": "ubuntu"}],
                "containers": {
                    "flask-app": {"resource": "flask-app-image"},
                },
                "description": "test description",
                "name": "test-flask",
                "charm-libs": [
                    {"lib": "traefik_k8s.ingress", "version": "2"},
                    {"lib": "observability_libs.juju_topology", "version": "0"},
                    {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
                    {"lib": "loki_k8s.loki_push_api", "version": "1"},
                    {"lib": "data_platform_libs.data_interfaces", "version": "0"},
                    {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
                    {"lib": "data_platform_libs.s3", "version": "0"},
                    {"lib": "saml_integrator.saml", "version": "0"},
                    {"lib": "smtp_integrator.smtp", "version": "0"},
                    {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
                    {"lib": "redis_k8s.redis", "version": "0"},
                    {"lib": "tempo_coordinator_k8s.tracing", "version": "0"},
                    {"lib": "openfga_k8s.openfga", "version": "1"},
                    {"lib": "hydra.oauth", "version": "0"},
                ],
                "config": {
                    "options": {
                        **FlaskFrameworkV1.options,
                        **NON_OPTIONAL_OPTIONS["options"],
                    },
                },
                "parts": {
                    "charm": {
                        "plugin": "charm",
                        "source": ".",
                        "build-snaps": ["rustup"],
                        "override-build": "rustup default stable\ncraftctl default",
                    }
                },
                "peers": {"secret-storage": {"interface": "secret-storage"}},
                "provides": {
                    "metrics-endpoint": {"interface": "prometheus_scrape"},
                    "grafana-dashboard": {"interface": "grafana_dashboard"},
                },
                "requires": {
                    "logging": {"interface": "loki_push_api"},
                    "ingress": {"interface": "ingress", "limit": 1},
                },
                "resources": {
                    "flask-app-image": {
                        "description": "flask application image.",
                        "type": "oci-image",
                    },
                },
                "summary": "test summary",
                "type": "charm",
            },
        ),
        (
            {
                "type": "charm",
                "name": "test-django",
                "summary": "test summary",
                "description": "test description",
                "base": "ubuntu@22.04",
                "platforms": {
                    "amd64": None,
                    "arm64": None,
                    "armhf": None,
                    "ppc64el": None,
                    "riscv64": None,
                    "s390x": None,
                },
                "extensions": ["django-framework"],
                "config": NON_OPTIONAL_OPTIONS,
            },
            False,
            {
                "actions": DjangoFrameworkV1.actions,
                "assumes": ["k8s-api"],
                "base": "ubuntu@22.04",
                "platforms": {
                    "amd64": None,
                    "arm64": None,
                    "armhf": None,
                    "ppc64el": None,
                    "riscv64": None,
                    "s390x": None,
                },
                "containers": {
                    "django-app": {"resource": "django-app-image"},
                },
                "description": "test description",
                "name": "test-django",
                "charm-libs": [
                    {"lib": "traefik_k8s.ingress", "version": "2"},
                    {"lib": "observability_libs.juju_topology", "version": "0"},
                    {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
                    {"lib": "loki_k8s.loki_push_api", "version": "1"},
                    {"lib": "data_platform_libs.data_interfaces", "version": "0"},
                    {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
                    {"lib": "data_platform_libs.s3", "version": "0"},
                    {"lib": "saml_integrator.saml", "version": "0"},
                    {"lib": "smtp_integrator.smtp", "version": "0"},
                    {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
                    {"lib": "redis_k8s.redis", "version": "0"},
                    {"lib": "tempo_coordinator_k8s.tracing", "version": "0"},
                    {"lib": "openfga_k8s.openfga", "version": "1"},
                    {"lib": "hydra.oauth", "version": "0"},
                ],
                "config": {
                    "options": {
                        **DjangoFrameworkV1.options,
                        **NON_OPTIONAL_OPTIONS["options"],
                    },
                },
                "parts": {
                    "charm": {
                        "plugin": "charm",
                        "source": ".",
                        "build-snaps": ["rustup"],
                        "override-build": "rustup default stable\ncraftctl default",
                    }
                },
                "peers": {"secret-storage": {"interface": "secret-storage"}},
                "provides": {
                    "metrics-endpoint": {"interface": "prometheus_scrape"},
                    "grafana-dashboard": {"interface": "grafana_dashboard"},
                },
                "requires": {
                    "logging": {"interface": "loki_push_api"},
                    "ingress": {"interface": "ingress", "limit": 1},
                },
                "resources": {
                    "django-app-image": {
                        "description": "django application image.",
                        "type": "oci-image",
                    },
                },
                "summary": "test summary",
                "type": "charm",
            },
        ),
        (
            {
                "type": "charm",
                "name": "test-go",
                "summary": "test summary",
                "description": "test description",
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "extensions": ["go-framework"],
                "config": NON_OPTIONAL_OPTIONS,
            },
            False,
            {
                "actions": GoFrameworkV1.actions,
                "assumes": ["k8s-api"],
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "containers": {
                    "app": {"resource": "app-image"},
                },
                "description": "test description",
                "name": "test-go",
                "charm-libs": [
                    {"lib": "traefik_k8s.ingress", "version": "2"},
                    {"lib": "observability_libs.juju_topology", "version": "0"},
                    {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
                    {"lib": "loki_k8s.loki_push_api", "version": "1"},
                    {"lib": "data_platform_libs.data_interfaces", "version": "0"},
                    {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
                    {"lib": "data_platform_libs.s3", "version": "0"},
                    {"lib": "saml_integrator.saml", "version": "0"},
                    {"lib": "smtp_integrator.smtp", "version": "0"},
                    {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
                    {"lib": "redis_k8s.redis", "version": "0"},
                    {"lib": "tempo_coordinator_k8s.tracing", "version": "0"},
                    {"lib": "openfga_k8s.openfga", "version": "1"},
                    {"lib": "hydra.oauth", "version": "0"},
                ],
                "config": {
                    "options": {
                        **GoFrameworkV1.options,
                        **NON_OPTIONAL_OPTIONS["options"],
                    },
                },
                "parts": {
                    "charm": {
                        "plugin": "charm",
                        "source": ".",
                        "build-snaps": ["rustup"],
                        "override-build": "rustup default stable\ncraftctl default",
                        "charm-binary-python-packages": ["pydantic-core"],
                    }
                },
                "peers": {"secret-storage": {"interface": "secret-storage"}},
                "provides": {
                    "metrics-endpoint": {"interface": "prometheus_scrape"},
                    "grafana-dashboard": {"interface": "grafana_dashboard"},
                },
                "requires": {
                    "logging": {"interface": "loki_push_api"},
                    "ingress": {"interface": "ingress", "limit": 1},
                },
                "resources": {
                    "app-image": {
                        "description": "go application image.",
                        "type": "oci-image",
                    },
                },
                "summary": "test summary",
                "type": "charm",
            },
        ),
        (
            {
                "type": "charm",
                "name": "test-fastapi",
                "summary": "test summary",
                "description": "test description",
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "extensions": ["fastapi-framework"],
                "config": NON_OPTIONAL_OPTIONS,
            },
            False,
            {
                "actions": FastAPIFrameworkV1.actions,
                "assumes": ["k8s-api"],
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "containers": {
                    "app": {"resource": "app-image"},
                },
                "description": "test description",
                "name": "test-fastapi",
                "charm-libs": [
                    {"lib": "traefik_k8s.ingress", "version": "2"},
                    {"lib": "observability_libs.juju_topology", "version": "0"},
                    {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
                    {"lib": "loki_k8s.loki_push_api", "version": "1"},
                    {"lib": "data_platform_libs.data_interfaces", "version": "0"},
                    {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
                    {"lib": "data_platform_libs.s3", "version": "0"},
                    {"lib": "saml_integrator.saml", "version": "0"},
                    {"lib": "smtp_integrator.smtp", "version": "0"},
                    {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
                    {"lib": "redis_k8s.redis", "version": "0"},
                    {"lib": "tempo_coordinator_k8s.tracing", "version": "0"},
                    {"lib": "openfga_k8s.openfga", "version": "1"},
                    {"lib": "hydra.oauth", "version": "0"},
                ],
                "config": {
                    "options": {
                        **FastAPIFrameworkV1.options,
                        **NON_OPTIONAL_OPTIONS["options"],
                    },
                },
                "parts": {
                    "charm": {
                        "plugin": "charm",
                        "source": ".",
                        "build-snaps": ["rustup"],
                        "override-build": "rustup default stable\ncraftctl default",
                    }
                },
                "peers": {"secret-storage": {"interface": "secret-storage"}},
                "provides": {
                    "metrics-endpoint": {"interface": "prometheus_scrape"},
                    "grafana-dashboard": {"interface": "grafana_dashboard"},
                },
                "requires": {
                    "logging": {"interface": "loki_push_api"},
                    "ingress": {"interface": "ingress", "limit": 1},
                },
                "resources": {
                    "app-image": {
                        "description": "fastapi application image.",
                        "type": "oci-image",
                    },
                },
                "summary": "test summary",
                "type": "charm",
            },
        ),
        (
            {
                "type": "charm",
                "name": "test-expressjs",
                "summary": "test summary",
                "description": "test description",
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "extensions": ["expressjs-framework"],
                "config": NON_OPTIONAL_OPTIONS,
            },
            False,
            {
                "actions": ExpressJSFrameworkV1.actions,
                "assumes": ["k8s-api"],
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "containers": {
                    "app": {"resource": "app-image"},
                },
                "description": "test description",
                "name": "test-expressjs",
                "charm-libs": [
                    {"lib": "traefik_k8s.ingress", "version": "2"},
                    {"lib": "observability_libs.juju_topology", "version": "0"},
                    {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
                    {"lib": "loki_k8s.loki_push_api", "version": "1"},
                    {"lib": "data_platform_libs.data_interfaces", "version": "0"},
                    {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
                    {"lib": "data_platform_libs.s3", "version": "0"},
                    {"lib": "saml_integrator.saml", "version": "0"},
                    {"lib": "smtp_integrator.smtp", "version": "0"},
                    {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
                    {"lib": "redis_k8s.redis", "version": "0"},
                    {"lib": "tempo_coordinator_k8s.tracing", "version": "0"},
                    {"lib": "openfga_k8s.openfga", "version": "1"},
                    {"lib": "hydra.oauth", "version": "0"},
                ],
                "config": {
                    "options": {
                        **ExpressJSFrameworkV1.options,
                        **NON_OPTIONAL_OPTIONS["options"],
                    },
                },
                "parts": {
                    "charm": {
                        "plugin": "charm",
                        "source": ".",
                        "build-snaps": ["rustup"],
                        "override-build": "rustup default stable\ncraftctl default",
                    }
                },
                "peers": {"secret-storage": {"interface": "secret-storage"}},
                "provides": {
                    "metrics-endpoint": {"interface": "prometheus_scrape"},
                    "grafana-dashboard": {"interface": "grafana_dashboard"},
                },
                "requires": {
                    "logging": {"interface": "loki_push_api"},
                    "ingress": {"interface": "ingress", "limit": 1},
                },
                "resources": {
                    "app-image": {
                        "description": "expressjs application image.",
                        "type": "oci-image",
                    },
                },
                "summary": "test summary",
                "type": "charm",
            },
        ),
        (
            make_spring_boot_input_yaml(),
            True,
            {
                "actions": SpringBootFrameworkV1.actions,
                "assumes": ["k8s-api"],
                "base": "ubuntu@24.04",
                "platforms": {
                    "amd64": None,
                },
                "containers": {
                    "app": {"resource": "app-image"},
                },
                "description": "test description",
                "name": "test-springboot",
                "charm-libs": [
                    {"lib": "traefik_k8s.ingress", "version": "2"},
                    {"lib": "observability_libs.juju_topology", "version": "0"},
                    {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
                    {"lib": "loki_k8s.loki_push_api", "version": "1"},
                    {"lib": "data_platform_libs.data_interfaces", "version": "0"},
                    {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
                    {"lib": "data_platform_libs.s3", "version": "0"},
                    {"lib": "saml_integrator.saml", "version": "0"},
                    {"lib": "smtp_integrator.smtp", "version": "0"},
                    {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
                    {"lib": "redis_k8s.redis", "version": "0"},
                    {"lib": "tempo_coordinator_k8s.tracing", "version": "0"},
                    {"lib": "openfga_k8s.openfga", "version": "1"},
                    {"lib": "hydra.oauth", "version": "0"},
                ],
                "config": {
                    "options": {
                        **SpringBootFrameworkV1.options,
                        **NON_OPTIONAL_OPTIONS["options"],
                    },
                },
                "parts": {
                    "charm": {
                        "plugin": "charm",
                        "source": ".",
                        "build-snaps": ["rustup"],
                        "override-build": "rustup default stable\ncraftctl default",
                    }
                },
                "peers": {"secret-storage": {"interface": "secret-storage"}},
                "provides": {
                    "metrics-endpoint": {"interface": "prometheus_scrape"},
                    "grafana-dashboard": {"interface": "grafana_dashboard"},
                },
                "requires": {
                    "logging": {"interface": "loki_push_api"},
                    "ingress": {"interface": "ingress", "limit": 1},
                },
                "resources": {
                    "app-image": {
                        "description": "spring-boot application image.",
                        "type": "oci-image",
                    },
                },
                "summary": "test summary",
                "type": "charm",
            },
        ),
    ],
)
def test_apply_extensions_correct(
    monkeypatch, experimental, tmp_path, input_yaml, expected
):
    if experimental:
        monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")

    applied = extensions.apply_extensions(tmp_path, copy.deepcopy(input_yaml))
    assert applied == expected


def test_go_framework_26_04_uses_v2_snippet(monkeypatch, tmp_path):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-go-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["go-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert applied["containers"] == {"app": {"resource": "app-image"}}
    assert applied["resources"] == {
        "app-image": {
            "type": "oci-image",
            "description": "go application image.",
        }
    }
    assert applied["peers"] == {"peers": {"interface": "peers"}}
    assert applied["config"]["options"]["app-secret-key"]["type"] == "secret"
    assert "app-secret-key-id" not in applied["config"]["options"]
    assert applied["parts"]["charm"] == {
        "plugin": "uv",
        "source": ".",
        "build-snaps": ["astral-uv", "rustup"],
        "override-build": "rustup default stable\ncraftctl default",
        "uv-groups": ["charmlibs-pydeps"],
    }


def test_flask_framework_26_04_uses_v2_snippet(monkeypatch, tmp_path):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-flask-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert applied["containers"] == {"app": {"resource": "app-image"}}
    assert applied["resources"] == {
        "app-image": {
            "type": "oci-image",
            "description": "flask application image.",
        }
    }
    assert applied["peers"] == {"peers": {"interface": "peers"}}
    assert applied["config"]["options"]["app-secret-key"]["type"] == "secret"
    assert "app-secret-key-id" not in applied["config"]["options"]
    assert "flask-secret-key" not in applied["config"]["options"]
    assert "flask-secret-key-id" not in applied["config"]["options"]
    assert applied["parts"]["charm"] == {
        "plugin": "uv",
        "source": ".",
        "build-snaps": ["astral-uv", "rustup"],
        "override-build": "rustup default stable\ncraftctl default",
        "uv-groups": ["charmlibs-pydeps"],
    }


def test_django_framework_26_04_uses_v2_snippet(monkeypatch, tmp_path):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-django-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["django-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert applied["containers"] == {"app": {"resource": "app-image"}}
    assert applied["resources"] == {
        "app-image": {
            "type": "oci-image",
            "description": "django application image.",
        }
    }
    assert applied["peers"] == {"peers": {"interface": "peers"}}
    assert applied["config"]["options"]["app-secret-key"]["type"] == "secret"
    assert "app-secret-key-id" not in applied["config"]["options"]
    assert "django-secret-key" not in applied["config"]["options"]
    assert "django-secret-key-id" not in applied["config"]["options"]
    assert applied["parts"]["charm"] == {
        "plugin": "uv",
        "source": ".",
        "build-snaps": ["astral-uv", "rustup"],
        "override-build": "rustup default stable\ncraftctl default",
        "uv-groups": ["charmlibs-pydeps"],
    }


def test_fastapi_framework_26_04_uses_v2_snippet(monkeypatch, tmp_path):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-fastapi-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["fastapi-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert applied["containers"] == {"app": {"resource": "app-image"}}
    assert applied["resources"] == {
        "app-image": {
            "type": "oci-image",
            "description": "fastapi application image.",
        }
    }
    assert applied["peers"] == {"peers": {"interface": "peers"}}
    assert applied["config"]["options"]["app-secret-key"]["type"] == "secret"
    assert "app-secret-key-id" not in applied["config"]["options"]
    assert applied["parts"]["charm"] == {
        "plugin": "uv",
        "source": ".",
        "build-snaps": ["astral-uv", "rustup"],
        "override-build": "rustup default stable\ncraftctl default",
        "uv-groups": ["charmlibs-pydeps"],
    }


def test_expressjs_framework_26_04_uses_v2_snippet(monkeypatch, tmp_path):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-expressjs-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["expressjs-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert applied["containers"] == {"app": {"resource": "app-image"}}
    assert applied["resources"] == {
        "app-image": {
            "type": "oci-image",
            "description": "expressjs application image.",
        }
    }
    assert applied["peers"] == {"peers": {"interface": "peers"}}
    assert applied["config"]["options"]["app-secret-key"]["type"] == "secret"
    assert "app-secret-key-id" not in applied["config"]["options"]
    assert applied["parts"]["charm"] == {
        "plugin": "uv",
        "source": ".",
        "build-snaps": ["astral-uv", "rustup"],
        "override-build": "rustup default stable\ncraftctl default",
        "uv-groups": ["charmlibs-pydeps"],
    }


def test_spring_boot_framework_26_04_uses_v2_snippet(monkeypatch, tmp_path):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-springboot-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["spring-boot-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert applied["containers"] == {"app": {"resource": "app-image"}}
    assert applied["resources"] == {
        "app-image": {
            "type": "oci-image",
            "description": "spring-boot application image.",
        }
    }
    assert applied["peers"] == {"peers": {"interface": "peers"}}
    assert applied["config"]["options"]["app-secret-key"]["type"] == "secret"
    assert "app-secret-key-id" not in applied["config"]["options"]
    assert applied["parts"]["charm"] == {
        "plugin": "uv",
        "source": ".",
        "build-snaps": ["astral-uv", "rustup"],
        "override-build": "rustup default stable\ncraftctl default",
        "uv-groups": ["charmlibs-pydeps"],
    }


@pytest.mark.parametrize(
    "framework",
    ["django", "expressjs", "fastapi", "flask", "go", "spring-boot"],
)
def test_v2_frameworks_do_not_fetch_replaced_charm_libs(
    monkeypatch, tmp_path, framework
):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": f"test-{framework}-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": [f"{framework}-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)
    assert applied["charm-libs"] == [
        {"lib": "traefik_k8s.ingress", "version": "2"},
        {"lib": "observability_libs.juju_topology", "version": "0"},
        {"lib": "grafana_k8s.grafana_dashboard", "version": "0"},
        {"lib": "loki_k8s.loki_push_api", "version": "1"},
        {"lib": "data_platform_libs.data_interfaces", "version": "0"},
        {"lib": "prometheus_k8s.prometheus_scrape", "version": "0"},
        {"lib": "data_platform_libs.s3", "version": "0"},
        {"lib": "saml_integrator.saml", "version": "0"},
        {"lib": "smtp_integrator.smtp", "version": "0"},
        {"lib": "squid_forward_proxy.http_proxy", "version": "0"},
    ]
    generated_libraries = {library["lib"] for library in applied["charm-libs"]}

    assert generated_libraries.isdisjoint(
        {
            "hydra.oauth",
            "openfga_k8s.openfga",
            "redis_k8s.redis",
            "tempo_coordinator_k8s.tracing",
        }
    )


def test_go_framework_platforms_only_routes_to_v2(monkeypatch, tmp_path):
    """Test that go on 26.04 via platforms (no top-level base) routes to V2 (defect 3 fix)."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-go-platforms-v2",
        "summary": "test summary",
        "description": "test description",
        "platforms": {"ubuntu@26.04:amd64": None},
        "extensions": ["go-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    # V2 uses uv plugin and different image name
    assert applied["parts"]["charm"]["plugin"] == "uv"
    assert "charm-binary-python-packages" not in applied["parts"]["charm"]


def test_go_framework_24_04_still_routes_to_v1(monkeypatch, tmp_path):
    """Test that go on 24.04 still routes to V1 with charm plugin."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-go-v1",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@24.04",
        "platforms": {"amd64": None},
        "extensions": ["go-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    # V1 uses charm plugin
    assert applied["parts"]["charm"]["plugin"] == "charm"
    assert applied["parts"]["charm"]["charm-binary-python-packages"] == [
        "pydantic-core"
    ]


def test_12factor_extension_rejects_multi_base(monkeypatch, tmp_path):
    """Test that 12-factor extensions reject projects with multiple bases."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-multibase",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@24.04",
        "platforms": {"ubuntu@26.04:amd64": None},
        "extensions": ["flask-framework"],
    }

    with pytest.raises(
        errors.ExtensionError,
        match="does not support multiple bases",
    ):
        extensions.apply_extensions(tmp_path, input_yaml)


def test_v2_extension_experimental_gating_enforced(monkeypatch, tmp_path):
    """Test that V2 extensions require CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS env var."""
    monkeypatch.delenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", raising=False)
    input_yaml = {
        "type": "charm",
        "name": "test-flask-v2-no-env",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    with pytest.raises(
        errors.ExtensionError,
        match=".*experimental on base.*ubuntu@26.04.*",
    ):
        extensions.apply_extensions(tmp_path, input_yaml)


def test_v2_extension_experimental_gating_passes_with_env(monkeypatch, tmp_path):
    """Test that V2 extensions work with CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS env var."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-flask-v2-with-env",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    # Should succeed and produce V2 output
    assert applied["parts"]["charm"]["plugin"] == "uv"


def test_flask_framework_factory_get_supported_bases_no_duplicates():
    """Test that flask factory supported bases are deduped (defect 1 fix)."""
    bases = FlaskFrameworkFactory.get_supported_bases()
    assert bases == [("ubuntu", "22.04"), ("ubuntu", "24.04"), ("ubuntu", "26.04")]
    assert len(bases) == len(set(bases)), "Supported bases should not have duplicates"


def test_go_framework_factory_is_experimental_correct(monkeypatch):
    """Test that go factory is_experimental delegates to correct class per base (defect 2 fix)."""
    # Go V1 on 24.04 is now stable (not experimental)
    assert GoFrameworkFactory.is_experimental(("ubuntu", "24.04")) is False
    # Go V2 on 26.04 should be experimental
    assert GoFrameworkFactory.is_experimental(("ubuntu", "26.04")) is True


def test_fastapi_framework_factory_is_experimental_24_04(monkeypatch):
    """Test that fastapi on 24.04 is stable (was experimental, now GA)."""
    # FastAPI V1 on 24.04 is now stable
    assert FastAPIFrameworkFactory.is_experimental(("ubuntu", "24.04")) is False


def test_expressjs_framework_factory_is_experimental_24_04(monkeypatch):
    """Test that expressjs on 24.04 is stable (was experimental, now GA)."""
    # ExpressJS V1 on 24.04 is now stable
    assert ExpressJSFrameworkFactory.is_experimental(("ubuntu", "24.04")) is False


def test_spring_boot_framework_factory_is_experimental_24_04():
    assert SpringBootFrameworkFactory.is_experimental(("ubuntu", "24.04")) is True


def test_spring_boot_framework_experimental_gating_enforced(monkeypatch, tmp_path):
    monkeypatch.delenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", raising=False)

    with pytest.raises(
        errors.ExtensionError,
        match=".*experimental on base.*ubuntu@24.04.*",
    ):
        extensions.apply_extensions(tmp_path, make_spring_boot_input_yaml())


def test_v2_check_input_rejects_non_charm_type(monkeypatch, tmp_path):
    """Test that V2 _check_input validates type == charm."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "bundle",  # Invalid: not a charm
        "name": "test-bundle",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    with pytest.raises(
        errors.ExtensionError,
        match=".*incompatible with type 'bundle'",
    ):
        extensions.apply_extensions(tmp_path, input_yaml)


def test_v2_check_input_rejects_customized_charm_part(monkeypatch, tmp_path):
    """Test that V2 _check_input rejects customized charm part."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-custom-charm",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "parts": {"charm": {"plugin": "dump", "source": "."}},  # Custom
        "extensions": ["flask-framework"],
    }

    with pytest.raises(
        errors.ExtensionError,
        match=".*incompatible with customized charm part",
    ):
        extensions.apply_extensions(tmp_path, input_yaml)


def test_v2_paas_config_part_present(monkeypatch, tmp_path):
    """Test that V2 generates paas-config dump part when paas-config.yaml exists."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")

    # Create paas-config.yaml in the project
    (tmp_path / "paas-config.yaml").write_text("key: value\n")

    input_yaml = {
        "type": "charm",
        "name": "test-paas-config",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    # V2 should include config part for paas-config.yaml
    assert "config" in applied["parts"]
    assert applied["parts"]["config"]["plugin"] == "dump"
    assert applied["parts"]["config"]["stage"] == ["paas-config.yaml"]


def test_v2_paas_config_part_absent_when_no_file(monkeypatch, tmp_path):
    """Test that V2 does not generate paas-config part when file is absent."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")

    input_yaml = {
        "type": "charm",
        "name": "test-no-paas-config",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    # V2 should not include config part when paas-config.yaml is absent
    assert "config" not in applied["parts"]


PROTECTED_FIELDS_TEST_PARAMETERS = [
    pytest.param({"type": "bundle"}, id="type"),
    pytest.param({"containers": {"foobar": {"resource": "foobar"}}}, id="containers"),
    pytest.param({"peers": {"foobar": {"interface": "foobar"}}}, id="peers"),
    pytest.param({"resources": {"foobar": {"type": "oci-image"}}}, id="resources"),
]


@pytest.mark.parametrize("modification", PROTECTED_FIELDS_TEST_PARAMETERS)
def test_flask_protected_fields(modification, flask_input_yaml, tmp_path):
    flask_input_yaml.update(modification)
    with pytest.raises(ExtensionError):
        extensions.apply_extensions(tmp_path, flask_input_yaml)


def test_flask_merge_options(flask_input_yaml, tmp_path):
    added_options = {"api_secret": {"type": "string"}}
    flask_input_yaml["config"] = {"options": added_options}
    applied = extensions.apply_extensions(tmp_path, flask_input_yaml)
    assert applied["config"] == {
        "options": {
            **FlaskFrameworkV1.options,
            **added_options,
        }
    }


def test_flask_merge_action(flask_input_yaml, tmp_path):
    added_actions = {"foobar": {}}
    flask_input_yaml["actions"] = added_actions
    applied = extensions.apply_extensions(tmp_path, flask_input_yaml)
    assert applied["actions"] == {**FlaskFrameworkV1.actions, **added_actions}


def test_flask_merge_relation(flask_input_yaml, tmp_path):
    new_provides = {"provides-foobar": {"interface": "foobar"}}
    new_requires = {"requires-foobar": {"interface": "foobar"}}
    flask_input_yaml["provides"] = new_provides
    flask_input_yaml["requires"] = new_requires
    applied = extensions.apply_extensions(tmp_path, flask_input_yaml)
    assert applied["provides"] == {
        "metrics-endpoint": {"interface": "prometheus_scrape"},
        "grafana-dashboard": {"interface": "grafana_dashboard"},
        **new_provides,
    }
    assert applied["requires"] == {
        "logging": {"interface": "loki_push_api"},
        "ingress": {"interface": "ingress", "limit": 1},
        **new_requires,
    }


def test_flask_merge_charm_libs(flask_input_yaml, tmp_path):
    added_charm_libs = [{"lib": "smtp_integrator.smtp", "version": "0"}]
    flask_input_yaml["charm-libs"] = added_charm_libs
    applied = extensions.apply_extensions(tmp_path, flask_input_yaml)
    assert applied["charm-libs"] == [*FlaskFrameworkV1._CHARM_LIBS, *added_charm_libs]


INCOMPATIBLE_FIELDS_TEST_PARAMETERS = [
    pytest.param({"devices": {"gpu": {"type": "gpu"}}}, id="devices"),
    pytest.param({"extra-bindings": {"foobar": {}}}, id="extra-bindings"),
    pytest.param({"storage": {"foobar": {"type": "filesystem"}}}, id="storage"),
    pytest.param(
        {"config": {"options": {"webserver-wsgi-path": {"type": "string"}}}},
        id="duplicate-options",
    ),
    pytest.param(
        {"requires": {"ingress": {"interface": "ingress"}}},
        id="duplicate-requires",
    ),
    pytest.param(
        {"provides": {"metrics-endpoint": {"interface": "prometheus_scrape"}}},
        id="duplicate-provides",
    ),
    pytest.param(
        {"config": {"options": {"webserver-foobar": {"type": "string"}}}},
        id="reserved-config-prefix-webserver",
    ),
    pytest.param(
        {"config": {"options": {"flask-foobar": {"type": "string"}}}},
        id="reserved-config-prefix-flask",
    ),
    pytest.param(
        {
            "config": {
                "options": {
                    "non-optional": {
                        "type": "string",
                        "optional": False,
                        "default": "default value",
                    }
                }
            }
        },
        id="non-optional-config-with-default",
    ),
]


@pytest.mark.parametrize("modification", INCOMPATIBLE_FIELDS_TEST_PARAMETERS)
def test_flask_incompatible_fields(modification, flask_input_yaml, tmp_path):
    charm = copy.deepcopy(flask_input_yaml)
    charm.update(modification)
    with pytest.raises(ExtensionError):
        extensions.apply_extensions(tmp_path, copy.deepcopy(charm))


def test_cos_custom_rejects_root_file(flask_input_yaml, tmp_path: pathlib.Path):
    cos_dir = tmp_path / "cos_custom"
    cos_dir.mkdir()
    (cos_dir / "bad.txt").write_text("oops")

    with pytest.raises(ExtensionError) as exc:
        extensions.apply_extensions(tmp_path, flask_input_yaml)

    error = str(exc.value)
    assert "custom COS directory must only contain" in error
    assert "root files: bad.txt" in error


def test_cos_custom_rejects_unknown_subdir(flask_input_yaml, tmp_path: pathlib.Path):
    cos_dir = tmp_path / "cos_custom"
    (cos_dir / "unknown").mkdir(parents=True)

    with pytest.raises(ExtensionError) as exc:
        extensions.apply_extensions(tmp_path, flask_input_yaml)

    error = str(exc.value)
    assert "custom COS directory must only contain" in error
    assert "invalid subdirectories: unknown" in error


def test_cos_custom_allows_known_subdir(flask_input_yaml, tmp_path: pathlib.Path):
    grafana_dir = tmp_path / "cos_custom" / "grafana_dashboards"
    loki_dir = tmp_path / "cos_custom" / "loki_alert_rules"
    prometheus_dir = tmp_path / "cos_custom" / "prometheus_alert_rules"
    grafana_dir.mkdir(parents=True)
    loki_dir.mkdir()
    prometheus_dir.mkdir()
    (grafana_dir / "dash.json").write_text("{}")
    (loki_dir / "rules.yaml").write_text("groups: []")
    (prometheus_dir / "rules.yaml").write_text("groups: []")

    extensions.apply_extensions(tmp_path, flask_input_yaml)


def test_handle_charm_part_requires_no_parts(flask_input_yaml, tmp_path):
    # Currently, in the flask-framework extension, we will reject any project that
    # includes a charm part. This is to prevent issues where a non-default charm part is
    # incompatible with extensions.this extension. This might change in the future.
    # For the same reason, the Flask-Framework extension will also add a default charm part.
    flask_input_yaml["parts"] = {"charm": {}}
    with pytest.raises(ExtensionError):
        extensions.apply_extensions(tmp_path, flask_input_yaml)


def test_handle_charm_part_adds_part(flask_input_yaml, tmp_path):
    applied = extensions.apply_extensions(tmp_path, flask_input_yaml)
    assert applied["parts"]["charm"] == {
        "plugin": "charm",
        "source": ".",
        "build-snaps": ["rustup"],
        "override-build": "rustup default stable\ncraftctl default",
    }


def test_invalid_paas_config_yaml_fails_pack(flask_input_yaml, tmp_path):
    (tmp_path / "paas-config.yaml").write_text(
        "framework_logging_format: [json", encoding="utf-8"
    )

    with pytest.raises(ExtensionError, match=r"invalid YAML in paas-config.yaml"):
        extensions.apply_extensions(tmp_path, flask_input_yaml)


def test_json_framework_logging_disallowed_framework_fails_pack(tmp_path):
    go_input_yaml = {
        "type": "charm",
        "name": "test-go",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@24.04",
        "platforms": {
            "amd64": None,
        },
        "extensions": ["go-framework"],
        "config": NON_OPTIONAL_OPTIONS,
    }
    (tmp_path / "paas-config.yaml").write_text(
        "framework_logging_format: json\n", encoding="utf-8"
    )

    with pytest.raises(
        ExtensionError,
        match=r"framework_logging_format: json in paas-config.yaml is not supported for 'go-framework'",
    ):
        extensions.apply_extensions(tmp_path, go_input_yaml)


def test_json_framework_logging_supported_framework_passes(flask_input_yaml, tmp_path):
    (tmp_path / "paas-config.yaml").write_text(
        "framework_logging_format: json\n", encoding="utf-8"
    )
    extensions.apply_extensions(tmp_path, flask_input_yaml)


@pytest.mark.parametrize(
    ("input_yaml", "requires", "expected_options"),
    [
        pytest.param(
            make_flask_input_yaml(),
            {"oidc-foobar": {"interface": "oauth"}},
            {
                **FlaskFrameworkV1.options,
                **NON_OPTIONAL_OPTIONS["options"],
                "oidc-foobar-redirect-path": {
                    "type": "string",
                    "description": "The path that the user will be redirected upon completing login.",
                    "default": "/callback",
                },
                "oidc-foobar-scopes": {
                    "type": "string",
                    "description": "A list of scopes with spaces in between.",
                    "default": "openid profile email",
                },
            },
            id="one-oauth-relation-flask",
        ),
        pytest.param(
            make_spring_boot_input_yaml(),
            {"oidc-foobar": {"interface": "oauth"}},
            {
                **SpringBootFrameworkV1.options,
                **NON_OPTIONAL_OPTIONS["options"],
                "oidc-foobar-redirect-path": {
                    "type": "string",
                    "description": "The path that the user will be redirected upon completing login.",
                    "default": "/login/oauth2/code/oidc-foobar",
                },
                "oidc-foobar-scopes": {
                    "type": "string",
                    "description": "A list of scopes with spaces in between.",
                    "default": "openid profile email",
                },
                "oidc-foobar-user-name-attribute": {
                    "default": "sub",
                    "description": "The name of the attribute returned in the UserInfo Response that "
                    "references the Name or Identifier of the end-user.",
                    "type": "string",
                },
            },
            id="one-oauth-relation-spring-boot",
        ),
        pytest.param(
            make_flask_input_yaml(),
            {
                "oidc-foobar": {"interface": "oauth"},
                "other-oidc": {"interface": "oauth"},
            },
            {
                **FlaskFrameworkV1.options,
                **NON_OPTIONAL_OPTIONS["options"],
                "oidc-foobar-redirect-path": {
                    "type": "string",
                    "description": "The path that the user will be redirected upon completing login.",
                    "default": "/callback",
                },
                "oidc-foobar-scopes": {
                    "type": "string",
                    "description": "A list of scopes with spaces in between.",
                    "default": "openid profile email",
                },
                "other-oidc-redirect-path": {
                    "type": "string",
                    "description": "The path that the user will be redirected upon completing login.",
                    "default": "/callback",
                },
                "other-oidc-scopes": {
                    "type": "string",
                    "description": "A list of scopes with spaces in between.",
                    "default": "openid profile email",
                },
            },
            id="two-oauth-relations",
        ),
    ],
)
def test_oauth_relation(monkeypatch, tmp_path, input_yaml, requires, expected_options):
    if input_yaml["extensions"] == ["spring-boot-framework"]:
        monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml["requires"] = requires
    applied = extensions.apply_extensions(tmp_path, input_yaml)
    assert applied["config"] == {
        "options": {
            **expected_options,
        }
    }


def test_v2_paas_config_metrics_path_invalid(monkeypatch, tmp_path):
    """Test that invalid metrics-path in paas-config.yaml raises ExtensionError."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")

    (tmp_path / "paas-config.yaml").write_text("metrics-path: something\n")

    input_yaml = {
        "type": "charm",
        "name": "test-paas-config",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    with pytest.raises(
        ExtensionError,
        match=r"metrics-path in paas-config.yaml must be a valid URL path starting with '/'",
    ):
        extensions.apply_extensions(tmp_path, input_yaml)


def test_v2_paas_config_metrics_path_valid(monkeypatch, tmp_path):
    """Test that valid metrics-path in paas-config.yaml does not raise ExtensionError."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")

    (tmp_path / "paas-config.yaml").write_text("metrics-path: /something\n")

    input_yaml = {
        "type": "charm",
        "name": "test-paas-config",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    extensions.apply_extensions(tmp_path, input_yaml)


@pytest.mark.parametrize(
    ("key", "value", "message"),
    [
        pytest.param("port", "'8080'", "must be an integer", id="port-type"),
        pytest.param("port", "0", "must be between 1 and 65535", id="port-minimum"),
        pytest.param(
            "metrics-port",
            "65536",
            "must be between 1 and 65535",
            id="metrics-port-maximum",
        ),
    ],
)
def test_v2_paas_config_port_invalid(monkeypatch, tmp_path, key, value, message):
    """Test that invalid top-level ports fail extension expansion."""
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    (tmp_path / "paas-config.yaml").write_text(f"{key}: {value}\n")
    input_yaml = {
        "type": "charm",
        "name": "test-paas-config",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": ["flask-framework"],
    }

    with pytest.raises(ExtensionError, match=rf"{key} .* {message}"):
        extensions.apply_extensions(tmp_path, input_yaml)


def test_v1_secret_option_names_unchanged():
    """Test that V2 option renames do not change V1 compatibility."""
    assert "flask-secret-key" in FlaskFrameworkV1.options
    assert "flask-secret-key-id" in FlaskFrameworkV1.options
    assert "app-secret-key" not in FlaskFrameworkV1.options
    assert "django-secret-key" in DjangoFrameworkV1.options
    assert "django-secret-key-id" in DjangoFrameworkV1.options
    assert "app-secret-key" not in DjangoFrameworkV1.options
    assert "app-secret-key" in FlaskFrameworkV2.options
    assert "app-secret-key" in DjangoFrameworkV2.options


@pytest.mark.parametrize(
    ("extension", "expected_options"),
    [
        ("go-framework", {"app-secret-key"}),
        ("expressjs-framework", {"app-secret-key"}),
        (
            "fastapi-framework",
            {"app-secret-key", "webserver-workers", "webserver-log-level"},
        ),
        ("spring-boot-framework", {"app-secret-key", "app-profiles"}),
    ],
)
def test_v2_config_options_exclude_paas_config_options(
    monkeypatch, tmp_path, extension, expected_options
):
    monkeypatch.setenv("CHARMCRAFT_ENABLE_EXPERIMENTAL_EXTENSIONS", "1")
    input_yaml = {
        "type": "charm",
        "name": "test-v2",
        "summary": "test summary",
        "description": "test description",
        "base": "ubuntu@26.04",
        "platforms": {"amd64": None},
        "extensions": [extension],
    }

    applied = extensions.apply_extensions(tmp_path, input_yaml)

    assert set(applied["config"]["options"]) == expected_options
