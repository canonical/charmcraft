.. _tutorial:

Tutorials
=========

The tutorials are guided lessons that help you develop skills by using Charmcraft. Each
is self-contained and delivers a working result that marks a learning milestone and is
an opportunity for further exploration. If you're a newcomer to Charmcraft, this is the
best way to start.


12-factor app extensions
------------------------

With Charmcraft extensions, you can charm 12-factor web applications with just a few
modifications to the YAML template content. Each tutorial takes a "Hello, world" app
from source to a running, exposed Kubernetes charm on Ubuntu 26.04 LTS. To get started,
check out the tutorial for your desired web framework:

- :ref:`write-your-first-kubernetes-charm-for-a-django-app`
- :ref:`write-your-first-kubernetes-charm-for-a-expressjs-app`
- :ref:`write-your-first-kubernetes-charm-for-a-fastapi-app`
- :ref:`write-your-first-kubernetes-charm-for-a-flask-app`
- :ref:`write-your-first-kubernetes-charm-for-a-go-app`
- :ref:`write-your-first-kubernetes-charm-for-a-spring-boot-app`


Once you have a running charm, the :ref:`how-to guides <manage-12-factor-app-charms>`
show you how to configure it, integrate it with a database, and keep it up to date.

.. toctree::
    :hidden:

    kubernetes-charm-django
    kubernetes-charm-express
    kubernetes-charm-fastapi
    kubernetes-charm-flask
    kubernetes-charm-go
    kubernetes-charm-spring-boot
