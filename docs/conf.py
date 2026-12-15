import datetime
import importlib
import os
import pathlib
import sys
import re
import textwrap

import craft_parts_docs
import craft_application_docs

import charmcraft

# Configuration for the Sphinx documentation builder.
# All configuration specific to your project should be done in this file.
#
# A complete list of built-in Sphinx configuration values:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
#
# Our starter pack uses the custom Canonical Sphinx extension
# to keep all documentation based on it consistent and on brand:
# https://github.com/canonical/canonical-sphinx


#######################
# Project information #
#######################

# Project name
project = "Charmcraft"
author = "Canonical"

# Version string in sidebar
major, minor, *_ = charmcraft.__version__.split(".")
release = "dev" if os.environ.get("READTHEDOCS_VERSION") == "latest" else f"{major}.{minor}"

# Copyright string; shown at the bottom of the page
copyright = f"2023-{datetime.date.today().year}"

# Documentation website URL
ogp_site_url = "https://canonical.com/juju/docs/charmcraft"

# Preview name of the documentation website
ogp_site_name = project

# Preview image URL
#
# TODO: To customise the preview image, update as needed.
ogp_image = "https://assets.ubuntu.com/v1/cc828679-docs_illustration.svg"

# Product favicon; shown in bookmarks, browser tabs, etc.
# html_favicon = '_static/favicon.png'

# Dictionary of values to pass into the Sphinx context for all pages:
# https://www.sphinx-doc.org/en/master/usage/configuration.html#confval-html_context
html_context = {
    # Product page URL; can be different from product docs URL
    "product_page": "juju.is",
    # Product tag image; the orange part of your logo, shown in the page header
    "product_tag": "_static/assets/juju-logo-no-text.png",
    "discourse": "https://discourse.charmhub.io",
    # Your Mattermost channel URL
    # "mattermost": "https://chat.canonical.com/canonical/channels/documentation",
    # Your Matrix channel URL
    "matrix": "https://matrix.to/#/#charmhub-charmcraft:ubuntu.com",
    # Your documentation GitHub repository URL
    "github_url": "https://github.com/canonical/charmcraft",
    "github_issues": "https://github.com/canonical/charmcraft/issues",
    # Docs branch in the repo; used in links for viewing the source files
    # 'repo_default_branch': 'main',
    # Docs location in the repo; used in links for viewing the source files
    # "repo_folder": "/docs/",
    # List contributors on individual pages
    "display_contributors": False,
    # Required for feedback button
    'github_issues': 'enabled',
    # Passes the top-level 'author' value to the theme
    "author": author,
    # Documentation license information
    "license": {
        "name": "Apache-2.0",
        "url": "https://github.com/canonical/charmcraft/blob/main/LICENSE",
    },
}

#html_extra_path = []

# Enable the edit button on pages
# html_theme_options = {
#   'source_edit_link': "https://github.com/canonical/charmcraft",
# }

# Project slug; see https://meta.discourse.org/t/what-is-category-slug/87897
slug = "juju/docs/charmcraft"


#########################
# Sitemap configuration #
#########################

# Use RTD canonical URL to ensure duplicate pages have a specific canonical URL
html_baseurl = f"{ogp_site_url}/latest/" if release == "dev" else f"{ogp_site_url}/{major}/"

# sphinx-sitemap uses html_baseurl to generate the full URL for each page:
sitemap_url_scheme = "{link}"

# Include `lastmod` dates in the sitemap:
# sitemap_show_lastmod = True

# Exclude generated pages from the sitemap:
sitemap_excludes = [
    "404/",
    "genindex/",
    "search/",
]


################################
# Template and asset locations #
################################

html_static_path = ["_static"]
templates_path = ["_templates"]


#############
# Redirects #
#############

rediraffe_redirects = "redirects.txt"

# Strips '/index.html' from destination URLs when building with 'dirhtml'
rediraffe_dir_only = True


############################
# sphinx-llm configuration #
############################

# This description is included in llms.txt to provide some initial context for your
# product docs.
llms_txt_description = textwrap.dedent(
    """\
    This is the documentation for Charmcraft, the CLI tool for initialising,
    packaging, and publishing charms, the software operators used by Juju.
    """
)

# The base URL for references built by sphinx-markdown-builder.
if os.environ.get("READTHEDOCS"):
    markdown_http_base = html_baseurl


###########################
# Link checker exceptions #
###########################

# A regex list of URLs that are ignored by 'make linkcheck'
linkcheck_anchors_ignore = [
    "#",
    ":",
]
linkcheck_ignore = [
    # Entire domains to ignore due to flakiness or issues
    "https://github.com",
    r"^https://www.gnu.org/",
    r"^https://crates.io/",
    r"^https://([\w-]*\.)?npmjs.org",
    r"^https://rsync.samba.org",
    r"^https://ubuntu.com",
    "http://django-hello-world",
    "http://www.inkscape.org",
    "https://matrix.to",
    "https://www.npmjs.com/",
    r"^https://www.mysql.com/$",
    # 2026-06-03: Ignore Canonical sites until filtering is resolved
    "https://snapcraft.io",
    "https://juju.is",
]

# Give linkcheck multiple tries on failure
linkcheck_retries = 20

# Report timeouts as 'timeout' instead of 'broken'
linkcheck_report_timeouts_as_broken = False


########################
# Configuration extras #
########################

# Custom Sphinx extensions; see
# https://www.sphinx-doc.org/en/master/usage/extensions/index.html
# NOTE: The canonical_sphinx extension is required for the starter pack.
extensions = [
    "canonical_sphinx",
    "notfound.extension",
    "sphinx_design",
    # "sphinx_tabs.tabs",
    # "sphinxcontrib.jquery"
    "sphinxext.opengraph",
    # "sphinx_config_options",
    # "sphinx_contributor_listing",
    # "sphinx_filtered_toctree",
    "sphinx_llm.txt",
    "sphinx_related_links",
    "sphinx_roles",
    "sphinx_terminal",
    # "sphinx_ubuntu_images",
    # "sphinx_youtube_links",
    # "sphinxcontrib.cairosvgconverter",
    # "sphinx_last_updated_by_git",
    "sphinx.ext.intersphinx",
    "sphinx_sitemap",
    # Custom Craft extensions
    "pydantic_kitbash",
    "sphinx_rerediraffe",
    "sphinx_structured_toc",
    "sphinx.ext.autodoc",
    "sphinx.ext.doctest",
    "sphinx.ext.viewcode",
    "sphinx_substitution_extensions",
    "sphinx_unified_search",
]

# Excludes files or directories from processing
exclude_patterns = [
    ".venv*",
    "README.md",  # Docs README
    "reuse",
    "common/craft-parts/explanation/lifecycle.rst",
    "common/craft-parts/explanation/overlay_parameters.rst",
    "common/craft-parts/explanation/overlays.rst",
    "common/craft-parts/explanation/parts.rst",
    "common/craft-parts/explanation/how_parts_are_built.rst",
    "common/craft-parts/explanation/dump_plugin.rst",
    "common/craft-parts/explanation/file-migration.rst",
    "common/craft-parts/explanation/gradle_plugin.rst",
    "common/craft-parts/explanation/overlay_step.rst",
    "common/craft-parts/how-to/craftctl.rst",
    "common/craft-parts/how-to/customise-the-build-with-craftctl.rst",
    "common/craft-parts/how-to/include_files.rst",
    "common/craft-parts/how-to/use_parts.rst",
    "common/craft-parts/how-to/override_build.rst",
    "common/craft-parts/reference/partition_specific_output_directory_variables.rst",
    "common/craft-parts/reference/step_output_directories.rst",
    "common/craft-parts/reference/plugins/ant_plugin.rst",
    "common/craft-parts/reference/plugins/autotools_plugin.rst",
    "common/craft-parts/reference/plugins/bazel_plugin.rst",
    "common/craft-parts/reference/plugins/cargo_use_plugin.rst",
    "common/craft-parts/reference/plugins/cmake_plugin.rst",
    "common/craft-parts/reference/plugins/colcon_plugin.rst",
    "common/craft-parts/reference/plugins/dotnet_plugin.rst",
    "common/craft-parts/reference/plugins/dotnet_v2_plugin.rst",
    "common/craft-parts/reference/plugins/go_plugin.rst",
    "common/craft-parts/reference/plugins/gradle_plugin.rst",
    "common/craft-parts/reference/plugins/gradle_use_plugin.rst",
    "common/craft-parts/reference/plugins/jlink_plugin.rst",
    "common/craft-parts/reference/plugins/make_plugin.rst",
    "common/craft-parts/reference/plugins/maven_plugin.rst",
    "common/craft-parts/reference/plugins/maven_use_plugin.rst",
    "common/craft-parts/reference/plugins/meson_plugin.rst",
    "common/craft-parts/reference/plugins/npm_plugin.rst",
    "common/craft-parts/reference/plugins/npm_use_plugin.rst",
    "common/craft-parts/reference/plugins/poetry_plugin.rst",
    "common/craft-parts/reference/plugins/python_plugin.rst",
    "common/craft-parts/reference/plugins/python_v2_plugin.rst",
    "common/craft-parts/reference/plugins/qmake_plugin.rst",
    "common/craft-parts/reference/plugins/ruby_plugin.rst",
    "common/craft-parts/reference/plugins/rust_plugin.rst",
    "common/craft-parts/reference/plugins/scons_plugin.rst",
    "common/craft-parts/reference/plugins/go_plugin.rst",
    "common/craft-parts/reference/plugins/go_use_plugin.rst",
    "common/craft-parts/reference/plugins/uv_plugin.rst",
    # Excluded craft-application documents that need substitutions:
    "common/craft-application/how-to-guides/build-remotely.rst",
    "common/craft-application/how-to-guides/pack-a-pro-artifact.rst",
    "common/craft-application/how-to-guides/reuse-packages-between-builds.rst",
    "common/craft-application/reference/fetch-service.rst",
    "common/craft-application/reference/remote-builds.rst",
    # Snippets that are incorporated into existing pages.
    "common/craft-application/reference/strict-platform-names.rst",
]

# Adds custom CSS files, located under 'html_static_path'
html_css_files = [
    "css/cookie-banner.css"
]

# Adds custom JavaScript files, located under 'html_static_path'
html_js_files = [
    "js/bundle.js",
    "js/overwrite-links.js",
]

# Specifies a reST snippet to be appended to each .rst file
rst_epilog = """
.. include:: /reuse/links.txt
"""

# Feedback button at the top; enabled by default
# disable_feedback_button = True

# Your manpage URL
# manpages_url = 'https://manpages.ubuntu.com/manpages/{codename}/en/' + \
#     'man{section}/{page}.{section}.html'

# Specifies a reST snippet to be prepended to each .rst file
# This defines a :center: role that centers table cell content.
# This defines a :h2: role that styles content for use with PDF generation.
rst_prolog = """
.. role:: center
   :class: align-center
.. role:: h2
    :class: hclass2
.. role:: woke-ignore
    :class: woke-ignore
.. role:: vale-ignore
    :class: vale-ignore
"""

# Workaround for https://github.com/canonical/canonical-sphinx/issues/34
if "discourse_prefix" not in html_context and "discourse" in html_context:
    html_context["discourse_prefix"] = f"{html_context['discourse']}/t/"

# Add configuration for intersphinx mapping
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "craft-parts": ("https://documentation.ubuntu.com/craft-parts/latest", None),
    "juju": ("https://canonical.com/juju/docs/juju-cli/3.6", None),
    "ops": ("https://canonical.com/juju/docs/ops/latest", None),
    "rockcraft": ("https://ubuntu.com/containers/rockcraft/docs/stable", None),
    "12-factor": ("https://canonical.com/juju/docs/12-factor/latest", None),
    "charmlibs": ("https://canonical.com/juju/docs/charmlibs", None),
    "multipass": ("https://canonical.com/multipass/docs/latest", None),
    "gateway-api-integrator-charm": ("https://canonical.com/juju/docs/gateway-api-integrator-charm/latest/", None),
    "launchpad": ("https://ubuntu.com/docs/launchpad", None),
    "concierge": ("https://canonical.com/juju/docs/concierge", None),
    "snap": ("https://snapcraft.io/docs", None),
}

# Block Intersphinx from looking up external sources with internal references. In other
# words, only :external+<project>... will search in other projects.
intersphinx_disabled_reftypes = ["std:*"]


##############################
# Custom Craft configuration #
##############################

# Type hints configuration
set_type_checking_flag = True
typehints_fully_qualified = False
always_document_param_types = True

# Autodoc settings
autodoc_default_options = {"exclude-members": "model_post_init"}

# Automated documentation
project_dir = pathlib.Path(__file__).parents[1].resolve()
sys.path.insert(0, str(project_dir.absolute()))

def generate_cli_docs(nil):
    gen_cli_docs_path = (project_dir / "tools/docs/gen_cli_docs.py").resolve()
    os.system("%s %s" % (gen_cli_docs_path, project_dir / "docs"))

def setup(app):
    app.connect("builder-inited", generate_cli_docs)

# Setup libraries documentation snippets for use in charmcraft docs.
common_docs_path = pathlib.Path(__file__).parent / "common"
def link_common_docs(library_name: str) -> None:
    """Create a link to the appropriate common documentation directory."""
    common_lib_path = common_docs_path / library_name

    docs_module_name = f"{library_name.replace('-', '_')}_docs"
    docs_module = importlib.import_module(docs_module_name)
    docs_path = pathlib.Path(docs_module.__file__).parent / library_name

    if common_lib_path.is_symlink() and common_lib_path.readlink() == docs_path:
        return

    common_lib_path.unlink(missing_ok=True)
    common_lib_path.symlink_to(docs_path, target_is_directory=True)

link_common_docs("craft-parts")
link_common_docs("craft-application")

# Source 12-factor framework versions from Spread test materials and inject into docs
def sub_12f_version(prolog: str, path: str, package: str, variable: str) -> str:
    path = os.path.abspath(os.path.join(os.path.dirname(__file__), path))

    with open(path, encoding="utf-8") as f:
        match = re.search(rf"{re.escape(package)}([\d.]+)", f.read())
        if match:
            version = match.group(1)
            prolog += f"\n.. |{variable}| replace:: {version}"

    return prolog

rst_prolog = sub_12f_version(rst_prolog, "tutorial/code/django/requirements.txt", "Django==", "conf_django_version")

rst_prolog = sub_12f_version(rst_prolog, "tutorial/code/fastapi/requirements.txt", "fastapi[standard]==", "conf_fastapi_version")

rst_prolog = sub_12f_version(rst_prolog, "tutorial/code/flask/requirements.txt", "Flask==", "conf_flask_version")

# sphinx-unified-search configuration

# Downloads remote docs index once per `make run` to reduce rebuild time
unified_search_cache_remote_indexes = True

# Enable filter function in search results page
unified_search_project_filter = True
unified_search_local_project_name = "Charmcraft"   # optional, defaults to `project`

# Remote documentation projects that are part of the Juju ecosystem
unified_search_projects = [
    # Public project - no auth needed, plain HTTP fetch
    {
        "name": "Juju CLI",
        "base_url": "https://canonical.com/juju/docs/juju-cli/3.6/",
        "searchindex_url": "https://canonical.com/juju/docs/juju-cli/3.6/searchindex.js",
    },
    {
        "name": "Ops",
        "base_url": "https://canonical.com/juju/docs/ops/latest/",
        "searchindex_url": "https://canonical.com/juju/docs/ops/latest/searchindex.js",
    },
]
