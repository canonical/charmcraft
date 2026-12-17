.. meta::
    :description: Learn about the new features, changes, and fixes introduced in Charmcraft 4.6.

.. _release-4.6:

Charmcraft 4.6 release notes
============================

5 January 2027

Learn about the new features, changes, and fixes introduced in Charmcraft 4.6.


Requirements and compatibility
------------------------------

For development and testing, Charmcraft requires a host with a minimum of 4GB RAM
running a Linux distribution compatible with systemd.

All versions of Charmcraft require the following software:

- systemd
- `snapd`_
- Either `LXD`_ or `Multipass`_

We recommend you install the `Charmcraft snap <https://snapcraft.io/charmcraft>`__. It
comes bundled with all its dependencies.

Non-snap installations of Charmcraft have the following dependencies:

- Python 3.10 or higher
- libgit2 1.7
- `skopeo`_
- `Spread`_


What's new
----------

Charmcraft 4.6 brings the following features, integrations, and improvements.


Minor features
--------------

Charmcraft 4.6 brings the following minor changes.


A new github-ci profile
~~~~~~~~~~~~~~~~~~~~~~~

- The new ``github-ci`` profile adds a ``.github`` directory with GitHub Actions and
  Dependabot configuration to charms created with the ``machine`` and ``kubernetes``
  profiles.
- The ``pyproject.toml`` file of the ``machine`` and ``kubernetes`` profiles now has a
  ``ci`` dependency group with the tools that the ``github-ci`` workflows use.
- The integration workflow takes a ``concierge-preset`` input, ``k8s`` or ``machine``.
  By default, ``ci.yaml`` passes ``k8s``; for a machine charm, change it to ``machine``.
  The publish workflow resolves the resource to attach in its own step and uses the
  step's output in the upload; remove the step and the ``--resource`` option if your
  charm doesn't have any resources. See :ref:`the workflows reference
  <github-workflows-directory>` for details.

Minor init profile improvements
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The ``machine`` and ``kubernetes`` profiles now include a ``SECURITY.md`` file, as a
  placeholder security policy for the charm.
- The pytest configuration of the ``machine`` and ``kubernetes`` profiles now writes
  debug-level logs to a file when you invoke pytest with the ``--log-file`` option. The
  integration test workflow in the ``github-ci`` profile uses this option to save the
  logs.


Fixed bugs and issues
---------------------

The following issues have been resolved in Charmcraft 4.6.

- `#2071 <https://github.com/canonical/charmcraft/issues/2071>`__
  Packing a charm with an empty ``metadata.yaml`` reports an unhelpful validation error
- `#2437 <https://github.com/canonical/charmcraft/issues/2437>`__
  A charm initialized with a name beginning with ``test`` fails its unit tests
- `#2991 <https://github.com/canonical/charmcraft/issues/2991>`__
  Errors from skopeo don't include skopeo's error output
- `#3031 <https://github.com/canonical/charmcraft/issues/3031>`__
  Project-local ``actions.yaml``/``config.yaml`` dropped when model key is absent
- LXD instance launches that fail with a ``forkstart`` error are now retried, up
  to 3 attempts, and launches that fail on a transient remote image download or
  Ubuntu Pro subscription attachment are retried as well
- A failed snap store query now waits for ``snapd`` to be ready before retrying,
  reducing transient failures when installing build snaps
- The Go framework extension now allows a binary wheel for ``pydantic-core`` in
  Ubuntu 24.04 charm builds when a compatible wheel is available


Known issues
------------

The following issues were reported and are scheduled to be fixed in upcoming
patch releases.

See individual issue links for any mitigations.

- `#2078 <https://github.com/canonical/charmcraft/issues/2078>`__
  ``charmcraft clean`` does not clean all platforms for a charm
- `#1990 <https://github.com/canonical/charmcraft/issues/1990>`__ Cannot stage
  packages with Charmcraft
- `#2492 <https://github.com/canonical/charmcraft/issues/2492>`__ Internal error when
  uploading a charm outside of a project directory
- `#2788 <https://github.com/canonical/charmcraft/issues/2788>`__
  uv plugin fails on core26: dispatch script uses system Python instead of venv


Contributors
------------

We would like to express a big thank you to all the people who contributed to
this release:

:literalref:`@abedalawieh <https://github.com/abedalawieh>`,
:literalref:`@abhiramshaji-cyber <https://github.com/abhiramshaji-cyber>`,
:literalref:`@activus-d <https://github.com/activus-d>`,
:literalref:`@alesancor1 <https://github.com/alesancor1>`,
:literalref:`@artivis <https://github.com/artivis>`,
:literalref:`@ayushpratap27 <https://github.com/ayushpratap27>`,
:literalref:`@barkya28 <https://github.com/barkya28>`,
:literalref:`@bepri <https://github.com/bepri>`,
:literalref:`@carlcsaposs-canonical <https://github.com/carlcsaposs-canonical>`,
:literalref:`@cmatsuoka <https://github.com/cmatsuoka>`,
:literalref:`@cyh2012aa <https://github.com/cyh2012aa>`,
:literalref:`@dwilding <https://github.com/dwilding>`,
:literalref:`@erinecon <https://github.com/erinecon>`,
:literalref:`@florentianayuwono <https://github.com/florentianayuwono>`,
:literalref:`@gaborbk-canonical <https://github.com/gaborbk-canonical>`,
:literalref:`@gcomneno <https://github.com/gcomneno>`,
:literalref:`@GreyViperTooth <https://github.com/GreyViperTooth>`,
:literalref:`@Harsh23Kashyap <https://github.com/Harsh23Kashyap>`,
:literalref:`@jahn-junior <https://github.com/jahn-junior>`,
:literalref:`@james-garner-canonical <https://github.com/james-garner-canonical>`,
:literalref:`@lczyk <https://github.com/lczyk>`,
:literalref:`@lengau <https://github.com/lengau>`,
:literalref:`@medubelko <https://github.com/medubelko>`,
:literalref:`@mr-cal <https://github.com/mr-cal>`,
:literalref:`@Shahzeb-DataEngineer <https://github.com/Shahzeb-DataEngineer>`,
:literalref:`@sidalit <https://github.com/sidalit>`,
:literalref:`@skdas20 <https://github.com/skdas20>`,
:literalref:`@smethnani <https://github.com/smethnani>`,
:literalref:`@steinbro <https://github.com/steinbro>`,
:literalref:`@Subzero-005 <https://github.com/Subzero-005>`,
:literalref:`@tigarmo <https://github.com/tigarmo>`,
:literalref:`@tromai <https://github.com/tromai>`,
and :literalref:`@upils <https://github.com/upils>`
