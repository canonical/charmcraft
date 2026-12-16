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
# If you're new to Sphinx and don't want any advanced or custom features,
# just go through the items marked 'TODO'.
#
# A complete list of built-in Sphinx configuration values:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
#
# The Sphinx Stack uses the Ulwazi theme:
# https://github.com/canonical/ulwazi


#######################
# Project information #
#######################

# Project name
project = "Charmcraft"

# Author name; used in the default copyright statement in the page footer
author = "Canonical"

# Version string in sidebar
major, minor, *_ = charmcraft.__version__.split(".")
release = "dev" if os.environ.get("READTHEDOCS_VERSION") == "latest" else f"{major}.{minor}"

# The year in the copyright statement
copyright = f"2023-{datetime.date.today().year}"

# String appended to the title of individual HTML pages
html_title = project

# Documentation website URL
ogp_site_url = "https://canonical.com/juju/docs/charmcraft"

# Preview name of the documentation website
ogp_site_name = project

# Preview image URL
#
# TODO: To customise the preview image, update as needed.
ogp_image = "https://assets.ubuntu.com/v1/cc828679-docs_illustration.svg"

# Product favicon; shown in bookmarks, browser tabs, etc.
# TODO: To customise the favicon, uncomment and update the next line.
# html_favicon = "_static/favicon.png"

# The Theme for the HTML output
html_theme = "ulwazi"

# Dictionary of values to pass into every page's template.
html_context = {
    # Community links for the 'Resources' dropdown menu.
    # TODO: Add community links; empty values hide individual links.
    "discourse": "https://discourse.charmhub.io",
    "mattermost": "",
    # Your Matrix channel URL
    "matrix": "https://matrix.to/#/#charmhub-charmcraft:ubuntu.com",
    # Your documentation GitHub repository URL
    "github_url": "https://github.com/canonical/charmcraft",
    # Feedback and edit/view links require a valid `github_url`.
    "feedback": True,
    # Brand configuration for the leftmost entry in the banner
    "logo_title": "Canonical",
    "logo_link_URL": "https://canonical.com",
    "logo_img_URL": "https://assets.ubuntu.com/v1/82818827-CoF_white.svg",
    # License information to be rendered in the footer
    "author": author,
    "license": {
        "name": "Apache-2.0",
        "url": "https://github.com/canonical/charmcraft/blob/main/LICENSE",
    },
}

# The project slug passed to the sphinx-notfound-page extension
# TODO: Set this to the project's RTD slug
slug = "juju/docs/charmcraft"


#########################
# Sitemap configuration #
#########################

# Use RTD canonical URL to ensure duplicate pages have a specific canonical URL
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "/")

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


#############
# Redirects #
#############

# Add redirects to the 'redirects.txt' file
# https://sphinxext-rediraffe.readthedocs.io/en/latest/

# To set up redirects in the Read the Docs project dashboard:
# https://docs.readthedocs.io/en/stable/guides/redirects.html

rediraffe_redirects = "redirects.txt"

# Strips '/index.html' from destination URLs when building with 'dirhtml'
rediraffe_dir_only = True

############################
# sphinx-llm configuration #
############################

# This description is included in llms.txt to provide some initial context for your
# product docs. Prefer reusing the first sentence of your home page (docs/index.rst)
# here, so the description stays in sync with the home page.
# If your home page does not have a sentence that works as a description yet, you can
# write one in the form "This is the documentation for <product name>, <summary>".
# Do not maintain a second, hand-authored description alongside the home page:
# it will drift from the home page over time.
llms_txt_description = textwrap.dedent(
    """\
    This is the documentation for Charmcraft, the CLI tool for initialising,
    packaging, and publishing charms, the software operators used by Juju.
    """
)

# Generate an 'llms-full.txt' file containing all of the documentation content
llms_txt_full_build = True

# Suppress warnings from upstream markdown builder
llms_txt_suppress_unknown_node_warnings = True

# The base URL for references built by sphinx-markdown-builder.
if os.environ.get("READTHEDOCS"):
    markdown_http_base = html_baseurl


###########################
# Link checker exceptions #
###########################

# Whole sites and individuals URLs to ignore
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
    r"^https://gitlab.gnome.org",
    "http://django-hello-world",
    "http://www.inkscape.org",
    "https://matrix.to",
    "https://www.npmjs.com/",
    r"^https://www.mysql.com/$",
    # 2026-06-03: Ignore Canonical sites until filtering is resolved
    "https://snapcraft.io",
    "https://juju.is",
    # 2026-12-15: Intermittent failures from manpages.ubuntu.com
    r"^https://manpages.ubuntu.com",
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
extensions = [
    "ulwazi",
    "sphinx_design",
    "sphinx_rerediraffe",
    "sphinxext.opengraph",
    "sphinx_llm.txt",
    "sphinx_related_links",
    "sphinx_roles",
    "sphinx_terminal",
    "sphinx.ext.intersphinx",
    "sphinx_sitemap",
    # Custom Craft extensions
    "pydantic_kitbash",
    "sphinx_structured_toc",
    "sphinx_substitution_extensions",
    "sphinx.ext.autodoc",
    "sphinx.ext.doctest",
    "sphinx.ext.viewcode",
]

# Excludes files or directories from processing
exclude_patterns = [
    "README.md",  # Docs README
    "reuse",
    "_dev",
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
    "https://assets.ubuntu.com/v1/d86746ef-cookie_banner.css",
]

# Adds custom JavaScript files, located under 'html_static_path'
html_js_files = [
    "https://assets.ubuntu.com/v1/287a5e8f-bundle.js",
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

# Exclude externally included docs from git-last-updated checks.
git_exclude_patterns = [
    "common/craft-parts/**",
    "common/craft-application/**",
]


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
    assert docs_module.__file__ is not None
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
