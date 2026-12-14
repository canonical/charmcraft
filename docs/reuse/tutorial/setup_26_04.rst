First, :external+multipass:ref:`install Multipass <how-to-guides-install-multipass>`.
Launch an Ubuntu 26.04 VM named ``charm-dev``:

.. parsed-literal::

    multipass launch --cpus 4 --disk |tutorial-vm-disk| --memory 8G --name charm-dev 26.04
    multipass shell charm-dev

Unless stated otherwise, work entirely within the VM from now on.

Install Rockcraft, Charmcraft, and uv
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Install Rockcraft, Charmcraft, and uv, the charm's Python dependency manager,
with classic confinement, which grants them access to the whole file system:

.. code-block:: bash

    sudo snap install rockcraft --channel latest/stable --classic
    sudo snap install charmcraft --channel latest/stable --classic
    sudo snap install astral-uv --classic

Install LXD, Canonical Kubernetes, and Juju
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

LXD provides the build environment for the rock and charm.
Make sure it is installed:

.. code-block:: bash

    lxd --version

If LXD is not installed, install it with ``sudo snap install lxd``. On some
images, ``lxd --version`` installs the snap the first time, which can take a few
minutes.

Initialize LXD:

.. code-block:: bash

    lxd init --auto

Canonical Kubernetes will host the |12FactorApp| app and the other workloads
in this tutorial.
Install the Kubernetes and Juju snaps:

.. code-block:: bash

    sudo snap install k8s --channel 1.34-classic/stable --classic
    sudo snap install juju --channel 3.6/stable

Bootstrap a single-node cluster and enable local storage and Gateway API:

.. literalinclude:: /reuse/tutorial/bootstrap_26_04.sh
    :language: bash
    :start-after: [docs:bootstrap-k8s]
    :end-before: [docs:bootstrap-k8s-end]

The ``--wait-ready`` option waits for the cluster to become ready.
Local storage supplies the volumes needed by Juju and the image registry.
Gateway API supplies the ingress controller used later in the tutorial.

Configure the load balancer to use the VM's address, so the app will be
accessible from outside the VM. Enable the load balancer:

.. literalinclude:: /reuse/tutorial/bootstrap_26_04.sh
    :language: bash
    :start-after: [docs:enable-load-balancer]
    :end-before: [docs:enable-load-balancer-end]

Save the node's internal address in an environment variable and use it to set
the address range for the load balancer:

.. code-block:: bash

    export VM_IP=$(sudo k8s kubectl get nodes \
      -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
    sudo k8s set load-balancer.cidrs="${VM_IP}/32"
    printf 'VM address: %s\n' "$VM_IP"

Keep the printed VM address for any browser checks on your host machine.
Later, the gateway action will return the full deployed app URL for browser
and ``curl`` checks. The ``VM_IP`` variable is local to this VM terminal;
it is not available in terminals on your host machine.

Create a local image registry
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Canonical Kubernetes doesn't include a registry addon. We'll deploy an OCI
registry in the cluster to store the rocks built during this tutorial.
Download the registry manifest from the ``charmcraft`` repository:

.. code-block:: bash

    curl --fail --location --output registry.yaml \
      https://raw.githubusercontent.com/canonical/charmcraft/main/docs/reuse/tutorial/registry_26_04.yaml

Apply the downloaded ``registry.yaml`` and wait for the registry to be ready:

.. literalinclude:: /reuse/tutorial/bootstrap_26_04.sh
    :language: bash
    :start-after: [docs:deploy-registry]
    :end-before: [docs:deploy-registry-end]

You can access the registry at ``localhost:32000`` from within the VM.
It uses a persistent volume so its images survive pod restarts.
The NodePort service also exposes port 32000 on the VM's network interfaces.

Bootstrap Juju
~~~~~~~~~~~~~~~

Register Canonical Kubernetes as a Juju cloud, then bootstrap the development
controller:

.. literalinclude:: /reuse/tutorial/bootstrap_26_04.sh
    :language: bash
    :start-after: [docs:bootstrap-juju]
    :end-before: [docs:bootstrap-juju-end]

It can take a few minutes to download the controller images.
