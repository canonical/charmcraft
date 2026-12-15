.. meta::
    :description: How to log in to Charmhub in local and remote environments.

.. _manage-the-current-charmhub-user:
.. _how-to-log-in-to-charmhub:

Log in to Charmhub
==================

Before publishing your charms to Charmhub, you must first log in to your Ubuntu One
account. If you don't already have an account, create one on the `Ubuntu One login page
<https://login.ubuntu.com>`__.

Once you're ready, log in by running the following command in your terminal:

.. code-block:: bash

    charmcraft login

This will prompt you to enter your email, password, and if applicable, your
second-factor authentication code.

If you're publishing charms in an environment where you can't log in interactively,
read on for instructions on exporting and logging in with an authentication token.


Export Charmhub account credentials
-----------------------------------

To export your Charmhub account credentials, pass the file path you'd like the token
saved to with the ``--export`` option.

.. code-block:: bash

    charmcraft login --export <path>

By default, the exported credentials are able to perform all the same actions as your
account. Depending on your needs, it may be best to restrict these to certain charms,
channels, or specific operations. To limit what can be accessed with the credentials,
add any of the following options:

.. list-table::
    :header-rows: 1

    * - Option
      - Description
    * - ``--charm``
      - A charm the credentials can perform store operations on. If unset, all of the
        account's charms are accessible.
    * - ``--bundle``
      - A bundle the credentials can perform store operations on. If unset, all of the
        account's bundles are accessible.
    * - ``--permission``
      - An action the credentials can perform on allowed charms. Individual permissions
        are listed in the following table.
    * - ``--channel``
      - A channel the credentials can perform store operations on.
    * - ``--ttl``
      - How long the token remains usable in seconds. By default, the token is usable
        for 30 hours.

All of the previous options accept only a single argument. Comma-separated lists aren't
supported, so each charm, bundle, permission, and channel must be specified with its
own option.

The following actions can be explicitly allowed by passing them with a ``--permission``
option:

.. list-table::
    :header-rows: 1

    * - Permission
      - Description
    * - ``account-register-package``
      - Register a new charm name.
    * - ``account-view-packages``
      - View charms that the account has owner or collaborator permissions on.
    * - ``package-manage``
      - Perform any of the following actions prefixed with ``package-manage-``.
    * - ``package-manage-acl``
      - Add, invite, and remove collaborators.
    * - ``package-manage-metadata``
      - Add, edit, or remove metadata and other media to the charm's Charmhub page.
    * - ``package-manage-releases``
      - Release revisions and close channels.
    * - ``package-manage-revisions``
      - Upload new blobs and check a revision's upload status.
    * - ``package-view``
      - Perform any of the following actions prefixed with ``package-view-``.
    * - ``package-view-acl``
      - List the collaborators for a charm.
    * - ``package-view-metadata``
      - View the metadata and other media on a charm's Charmhub page.
    * - ``package-view-metrics``
      - View a charm's metrics.
    * - ``package-view-releases``
      - List current and historical releases for a charm.
    * - ``package-view-revisions``
      - List current charm revisions and their status.


.. _login-remote-environments:

Log in with exported credentials
--------------------------------

After exporting credentials with your desired permissions, set the ``CHARMCRAFT_AUTH``
environment variable to the contents of the credentials file:

.. code-block:: bash

    export CHARMCRAFT_AUTH=$(cat <credentials-path>)

Then, any Charmcraft commands that require Charmhub authentication will use these
credentials. To view the charms the credentials can access and the actions they can
perform, run:

.. code-block:: bash

    charmcraft whoami

To log in to another account, unset the ``CHARMCRAFT_AUTH`` environment variable and run
``charmcraft login`` again.
