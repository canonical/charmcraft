def init():
    juju.observe("config_changed", on_config_changed)

def on_config_changed(event):
    juju.set_status("config changed", kind="active")
