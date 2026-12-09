load("status.star", "other_file_func")

def init():
    juju.observe("config_changed", on_config_changed)

def on_config_changed(event):
    other_file_func()
    juju.set_status("config changed", kind="active")
