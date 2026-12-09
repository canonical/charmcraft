.. meta::
    :description: How to set up Charmcraft and a build provider on major Linux distributions and macOS.

.. _manage-charmcraft:
.. _how-to-set-up-charmcraft:

Set up Charmcraft
=================

Charmcraft is installable on all major Linux distributions compatible with systemd and
on macOS.

This guide works through the installation and setup for Charmcraft and the tools it
uses to create build environments.


Install Charmcraft
------------------

.. tab-set::

    .. tab-item:: Linux
        :sync: linux

        If your Linux distribution :external+snap:ref:`has the snap daemon installed
        <tutorials-install-the-daemon-index>`, the easiest way to install Charmcraft is
        from the Snap Store:

        .. code-block:: bash

            snap install charmcraft --classic

    .. tab-item:: macOS
        :sync: mac

        Charmcraft is available on macOS through its community-maintained Homebrew
        package. If this is your first time installing packages from the command line,
        you'll first need to `install Homebrew <https://brew.sh#install>`__.

        Then, install Charmcraft by running the following command in your terminal:

        .. code-block:: bash

            brew install charmcraft

Set up a build provider
-----------------------

Charmcraft performs its builds in an isolated build environment to protect the host
machine.

.. tab-set::

    .. tab-item:: Linux
        :sync: linux

        On Linux, Charmcraft creates its build environments with LXD. Install the LXD
        snap with:

        .. code-block:: bash

            snap install lxd

        Next, add your user account the ``lxd`` group and select its group ID so the
        changes take effect in the current session:

        .. code-block:: bash

            sudo usermod -aG lxd $USER
            newgrp lxd

        Finally, initialize LXD:

        .. code-block:: bash

            lxd init --auto

    .. tab-item:: macOS
        :sync: mac

        On macOS, Charmcraft creates its build environments with Multipass. Set it up
        by working through the Multipass documentation's
        :external+multipass:ref:`how-to-guides-install-multipass` guide.


Test the installation
---------------------

To verify that everything is working as expected, run:

.. code-block:: bash

    charmcraft version

If this outputs a version string, you're ready to start crafting charms.
