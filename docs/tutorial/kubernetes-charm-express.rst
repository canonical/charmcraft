.. _write-your-first-kubernetes-charm-for-a-expressjs-app:

.. meta::
    :description: Learn to build and deploy a Express Kubernetes charm with Charmcraft and Juju, exposed with ingress.

Write your first Kubernetes charm for an Express app
====================================================

Imagine you have an Express app and need to deploy it. In a traditional setup,
this can be quite a challenge, but with Charmcraft you'll find
yourself packaging and deploying your Express app in no time.
In this tutorial we will build a Kubernetes charm for an Express
app using Charmcraft, so we can have an Express app
up and running with Juju. Let's get started!

This tutorial should take 90 minutes for you to complete.

If you're new to the charming world, Express apps are
specifically supported with a template to quickly generate a
**rock** and a matching template to generate a **charm**.
A rock is a special kind of OCI-compliant container image, while a
charm is a software operator for cloud operations that use the Juju
orchestration engine. The result is an Express app that
can be easily deployed, configured, scaled, and integrated
on any Kubernetes cluster.


What you'll need
----------------

- A local system, e.g., a laptop, with AMD64 or ARM64 architecture which
  has sufficient resources to launch a virtual machine with 4 CPUs,
  8 GB RAM, and a 60 GB disk.
- Familiarity with Linux.

The RAM and disk space are necessary to set up all the required software and
to facilitate the creation of the rock and charm. If your local system has less
than the sufficient resources, the tutorial will take longer to complete.

What you'll do
--------------

#. Create an Express app.
#. Use that to create a rock with Rockcraft.
#. Use that to create a charm with Charmcraft.
#. Use that to deploy and expose your Express app on a local
   Kubernetes cloud with Juju.

.. important::

    Should you get stuck or notice issues, please get in touch on
    `Matrix <https://matrix.to/#/#12-factor-charms:ubuntu.com>`_ or
    `Discourse <https://discourse.charmhub.io/>`_


Set things up
-------------

.. include:: /reuse/tutorial/setup_26_04.rst
.. |12FactorApp| replace:: Express
.. |tutorial-vm-disk| replace:: 60G

The Ubuntu 26.04 extensions are experimental. Enable them for both tools
in the terminal where you'll build the rock and charm:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:export-experimental-env-vars]
    :end-before: [docs:export-experimental-env-vars-end]
    :dedent: 2

.. note::

    The exports apply only to the current terminal. Run them again in any new
    terminal where you use Rockcraft or Charmcraft.

Create a directory for the app:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:create-working-dir]
    :end-before: [docs:create-working-dir-end]
    :dedent: 2

Create the Express app
----------------------

Start by creating the "Hello, world" Express app that will be
used for this tutorial.

Install ``npm`` and ``express-generator`` to initialize the Express module:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:install-init-expressjs]
    :end-before: [docs:install-init-expressjs-end]
    :dedent: 2


Run the Express app locally
---------------------------

In the ``app`` directory, replace ``routes/index.js`` with the following code to return the
initial greeting instead of the generated welcome page:

.. literalinclude:: code/expressjs/initial_index.js
    :caption: ~/expressjs-hello-world/app/routes/index.js
    :language: javascript

Install the necessary packages for the app so it can run:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:build-expressjs]
    :end-before: [docs:build-expressjs-end]
    :dedent: 2

.. note::
   During the ``npm install`` step, ``npm`` performs a security scan of downloaded dependencies, and it warns about any known vulnerabilities in installed packages.
   This warning is expected for this tutorial and should not affect the remaining steps. For production use, review and address dependency vulnerabilities before deployment.

With the packages installed, let's run the Express app to verify
that it works. The command keeps running in the foreground, so use a second
terminal for the next steps:

.. code-block:: bash

   npm start

Verify the app
~~~~~~~~~~~~~~

Test the Express app by using ``curl`` to send a request to the root
endpoint. You will need a new terminal for this; use
``multipass shell charm-dev`` to open a new terminal in Multipass:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:curl-expressjs]
    :end-before: [docs:curl-expressjs-end]
    :dedent: 2

The app should respond with ``Hello world!``.

Close the app
~~~~~~~~~~~~~

The Express app looks good, so we can stop it for now from the
original terminal using :kbd:`Ctrl` + :kbd:`C`.


Pack the Express app into a rock
--------------------------------

Now let's create a container image for our Express app. We'll use a rock,
which is an OCI-compliant container image based on Ubuntu.

First, we'll need a ``rockcraft.yaml`` project file. We'll take advantage of a
pre-defined extension in Rockcraft with the ``--profile`` flag that caters
initial rock files for specific web app frameworks. Using the
``expressjs-framework`` profile, Rockcraft automates the creation of
``rockcraft.yaml`` and tailors the file for an Express app.
From the ``~/expressjs-hello-world`` directory, initialize the rock:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:create-rockcraft-yaml]
    :end-before: [docs:create-rockcraft-yaml-end]
    :dedent: 2

The ``rockcraft.yaml`` file will automatically be created and set the name
based on your working directory. Rockcraft also initializes an
empty Git repository there.

Let's verify that the project file is compatible with your host machine.
Check the architecture of your system:

.. code-block:: bash

    dpkg --print-architecture

Check out the contents of ``rockcraft.yaml``:

.. code-block:: bash

    cat rockcraft.yaml

The top of the file should look similar to the following snippet:

.. code-block:: yaml
    :caption: ~/expressjs-hello-world/rockcraft.yaml

    # See https://documentation.ubuntu.com/rockcraft/1/reference/extensions/express-framework
    # For questions or help, visit https://matrix.to/#/#12-factor-charms:ubuntu.com

    name: expressjs-hello-world
    # see https://documentation.ubuntu.com/rockcraft/1/explanation/bases/
    # for more information about bases and using 'bare' bases for chiselled rocks
    base: bare # as an alternative, an ubuntu base can be used
    build-base: ubuntu@26.04 # build-base is required when the base is bare
    version: '0.1' # just for humans. Semantic versioning is recommended
    summary: A summary of your ExpressJS application # 79 char long summary
    description: |
        This is expressjs-hello-world's description. You have a paragraph or two to tell the
        most important story about it. Keep it under 100 words though,
        we live in tweetspace and your description wants to look good in the
        container registries out there.
    # the platforms this rock should be built on and run on.
    # you can check your architecture with `dpkg --print-architecture`
    platforms:
        amd64:
        # arm64:
        # ppc64el:
        # s390x:

    ...

Verify that the ``name`` is ``expressjs-hello-world``.

Ensure that ``platforms`` includes the architecture of your host.
Edit the ``platforms`` key in ``rockcraft.yaml`` if required.

Let's :external+rockcraft:ref:`ref_commands_pack` the rock:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:pack]
    :end-before: [docs:pack-end]
    :dedent: 2

Depending on your system and network, this step can take several
minutes to finish.

Once Rockcraft has finished packing the Express rock,
the terminal will respond with something similar to
``Packed expressjs-hello-world_0.1_<architecture>.rock``.
The file name reflects your system's architecture. After
the initial pack, subsequent rock packings are faster.

The rock needs to be copied to the local OCI registry, which stores OCI
archives so they can be downloaded and deployed in the Kubernetes cluster.
Copy the rock:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:skopeo-copy]
    :end-before: [docs:skopeo-copy-end]
    :dedent: 2

This command contains the following pieces:

- ``--insecure-policy``: adopts a permissive policy that
  removes the need for a dedicated policy file.
- ``--dest-tls-verify=false``: disables the need for HTTPS
  and verify certificates while interacting with the local OCI registry.
- ``oci-archive``: specifies the rock we created for our Express app.
- ``docker``: specifies the name of the image in the local OCI registry.

Create the charm
----------------

From the ``~/expressjs-hello-world`` directory, let's create a new directory
for the charm and go inside it:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:create-charm-dir]
    :end-before: [docs:create-charm-dir-end]
    :dedent: 2

Similar to the rock, we'll take advantage of a pre-defined extension in
Charmcraft with the ``--profile`` flag that caters initial charm files for
specific web app frameworks. Using the ``expressjs-framework`` profile, Charmcraft
automates the creation of the files needed for our charm, including a
``charmcraft.yaml`` project file, ``pyproject.toml`` and source code for the
charm. The source code contains the logic required to operate the Express app.

Initialize a charm named ``expressjs-hello-world``:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:charm-init]
    :end-before: [docs:charm-init-end]
    :dedent: 2

The files will automatically be created in your working directory. The
``platforms`` key in ``charmcraft.yaml`` must match the architecture of your
host, like the one in ``rockcraft.yaml``. Edit it if required.

The Ubuntu 26.04 profile uses the uv plugin and ``pyproject.toml`` for
the charm dependencies. These dependencies are separate from those of
your web app. Use uv, installed during setup, to create the lockfile before packing:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:lock-charm-dependencies]
    :end-before: [docs:lock-charm-dependencies-end]
    :dedent: 2

The charm needs to know which port the app listens on. ``paas-config.yaml``
contains settings that the charm uses to run your app. Charmcraft packages this
file with the charm, and the charm reads it when configuring the workload. Unlike
options set with ``juju config``, these settings are part of the packaged charm;
changing them requires repacking and refreshing it.

Create ``paas-config.yaml`` beside ``charmcraft.yaml`` with the following content
to set the app's runtime port:

.. literalinclude:: code/expressjs/task.yaml
    :caption: ~/expressjs-hello-world/charm/paas-config.yaml
    :language: yaml
    :start-after: cat > paas-config.yaml <<'BASE_PAAS_CONFIG'
    :end-before: BASE_PAAS_CONFIG
    :dedent: 2

The ``port`` key replaces the Juju ``app-port`` option.

Check out the contents of ``charmcraft.yaml``:

.. code-block:: bash

    cat charmcraft.yaml

The top of the file should look similar to the following snippet:

.. code-block:: yaml
    :caption: ~/expressjs-hello-world/charm/charmcraft.yaml

    # This file configures Charmcraft.
    # See https://documentation.ubuntu.com/charmcraft/stable/reference/files/charmcraft-yaml-file/ for guidance.
    # For questions or help, visit https://matrix.to/#/#12-factor-charms:ubuntu.com

    name: expressjs-hello-world

    type: charm

    base: ubuntu@26.04
    charm-user: non-root

    # the platforms this charm should be built on and run on.
    # you can check your architecture with `dpkg --print-architecture`
    platforms:
      amd64:
      # arm64:
      # ppc64el:
      # s390x:

    # (Required)
    summary: A very short one-line summary of the ExpressJS application.

    # (Required)
    description: |
      A comprehensive overview of your ExpressJS application.

    ...

Verify that the ``name`` is ``expressjs-hello-world``. Ensure that ``platforms``
includes the architecture of your host. Edit the ``platforms`` key in the
project file if required.

Let's :ref:`pack <ref_commands_pack>` the charm:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:charm-pack]
    :end-before: [docs:charm-pack-end]
    :dedent: 2

Depending on your system and network, this step can take several
minutes to finish.

Once Charmcraft has finished packing the charm, the terminal will
respond with something similar to
``Packed expressjs-hello-world_<architecture>.charm``.
The file name reflects your system's architecture. After the initial
pack, subsequent charm packings are faster.

Deploy the Express app
----------------------

So far, we've packed our Express app into a rock and used that rock to
create our corresponding charm. Now we have all the materials necessary
to deploy the Express app with Juju.

A Juju model is needed to handle Kubernetes resources while deploying
the Express app. The Juju model holds the app along with any supporting
components. In this tutorial, our model will hold the Express app and ingress.

Let's create a new model:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:add-juju-model]
    :end-before: [docs:add-juju-model-end]
    :dedent: 2

Constrain the Juju model to your architecture:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:add-model-constraints]
    :end-before: [docs:add-model-constraints-end]
    :dedent: 2

Now let's use the OCI image we previously uploaded to deploy the Express
app. Deploy using Juju by specifying the OCI image name with the
``--resource`` option:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:deploy-expressjs-app]
    :end-before: [docs:deploy-expressjs-app-end]
    :dedent: 2

It will take a few minutes to deploy the Express app. You can run
:external+juju:ref:`juju status <command-juju-status>` to monitor its
progress:

.. code-block:: bash

    juju status --watch 2s

It can take a couple of minutes for the app to finish the deployment.
Once the status of the App has gone to ``active``, you can stop watching
using :kbd:`Ctrl` + :kbd:`C`. To continue monitoring your deployment, keep
a ``juju status`` session active in a second terminal.

The Express app should now be running. We can monitor the status of
the deployment using ``juju status``, which should be similar to the
following output:

.. terminal::
    :user: ubuntu
    :host: charm-dev
    :dir: ~/expressjs-hello-world/charm

    juju status

    Model                  Controller      Cloud/Region        Version  SLA          Timestamp
    expressjs-hello-world  dev-controller  k8s  3.6.31    unsupported  12:24:51+03:00

    App                    Version  Status  Scale  Charm                  Channel  Rev  Address        Exposed  Message
    expressjs-hello-world           active      1  expressjs-hello-world             0  10.152.183.38  no

    Unit                      Workload  Agent  Address      Ports  Message
    expressjs-hello-world/0*  active    idle   10.1.157.75

Let's expose the app using ingress so that we can access it. Deploy the
``gateway-api-integrator`` charm and integrate it with the Express app:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:deploy-gateway]
    :end-before: [docs:deploy-gateway-end]
    :dedent: 2

Configure the Gateway API integrator to use Canonical Kubernetes' ``ck-gateway``
class and serve HTTP on its load-balancer IP address:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:config-gateway]
    :end-before: [docs:config-gateway-end]
    :dedent: 2

We'll leave ``external-hostname``
unset, and we won't add a certificates relation for this isolated development VM.
Use a domain and TLS in production.

The port in ``paas-config.yaml`` is 8080. The charm passes it to the app as
``PORT``.

Monitor ``juju status`` until every app has a status of ``active``. A unit can
show ``executing`` for a little longer, so wait until it shows ``idle`` before
you send a request. When the gateway is ready, its message reads
``Gateway addresses: <address> (enforce-https is set to false)``.
In the VM terminal, ask the gateway for the published endpoints:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:get-proxied-endpoints]
    :end-before: [docs:get-proxied-endpoints-end]
    :dedent: 2

The ``proxied-endpoints`` result contains a JSON object, for example:

.. code-block:: text

    proxied-endpoints: '{"expressjs-hello-world": {"url": "http://10.115.29.100/expressjs-hello-world-expressjs-hello-world"}, "gateway-api-integrator": {"url": "http://10.115.29.100"}}'

.. include:: /reuse/tutorial/gateway_26_04.rst

Open the returned app URL in your host's browser or send a request in the VM
terminal:

.. code-block:: bash

    curl "$APP_URL"

It should return ``Hello world!``.

Tear things down
----------------

You can either delete the whole Multipass VM or reset your working environment
and keep the VM.

To delete the VM, exit it and delete it:

.. code-block:: bash

    exit
    multipass delete charm-dev
    multipass purge

.. note::

    ``multipass purge`` permanently removes all deleted Multipass instances,
    not only ``charm-dev``.

To keep the VM and reset only your working environment, run the following in the
project directory ``~/expressjs-hello-world/charm``. The commands need the experimental
extensions, so they set the environment variables again:

.. literalinclude:: code/expressjs/task.yaml
    :language: bash
    :start-after: [docs:clean-environment]
    :end-before: [docs:clean-environment-end]
    :dedent: 2

Conclusion and next steps
-------------------------

You've reached the end of this tutorial. You made it through the
following steps:

- Creating a Express app
- Deploying the app locally
- Packaging the app using Rockcraft
- Building the app with Ops code using Charmcraft
- Deploying the app using Juju
- Exposing the app using an ingress

Please provide feedback about your experience with this tutorial by completing the following Google form: `26.04 tutorial feedback <https://forms.gle/ogaoc6q1roBxPmEi8>`_

There is a lot more to explore:

.. list-table::
    :widths: 30 30
    :header-rows: 1

    * - If you are wondering...
      - Visit...
    * - "How do I...?"
      - :ref:`How to manage a 12-factor app charm <manage-12-factor-app-charms>`

        :ref:`Add a configuration <configure-12-factor-charms-add-a-new-configuration>`

        :ref:`Integrate with a database <integrate-web-app-charm-integrate-database>`
    * - "How do I debug?"
      - :ref:`Troubleshoot a 12-factor app charm <use-12-factor-charms-troubleshoot>`

        :external+juju:ref:`Juju | Debug a charm <debug-a-charm>`
    * - "How do I get in touch?"
      - `Matrix channel <https://matrix.to/#/#12-factor-charms:ubuntu.com>`_
    * - "What is...?"
      - :external+rockcraft:ref:`express-framework extension in Rockcraft
        <reference-express-framework>`

        :ref:`express-framework extension in Charmcraft
        <expressjs-framework-extension>`

        :external+juju:ref:`Juju | Reference <reference>`
    * - "Why...?", "So what?"
      - :ref:`12-Factor app principles and support in Charmcraft
        and Rockcraft <explanation>`
