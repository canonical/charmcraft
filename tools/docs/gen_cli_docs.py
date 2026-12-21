#!/usr/bin/env python3

import argparse
import os
import pathlib
import sys

import craft_application
from craft_cli.dispatcher import _CustomArgumentParser

from charmcraft.application.main import create_app

this_dir = pathlib.Path(os.path.split(__file__)[0])
sys.path.insert(0, str((this_dir / "..").absolute()))

from charmcraft import application, services


def command_page_header(cmd, options_str, required_str):
    underline = "=" * len(cmd.name)
    overview = fix_spelling(cmd.overview)
    return f"""
.. _ref_commands_{cmd.name}:

{cmd.name}
{underline}
{overview}

Usage
-----

:command:`charmcraft {cmd.name}{options_str}{required_str}`

"""


# Temporary fix for spelling checks.
def fix_spelling(t):
    for old, new in [("artifact", "artefact"), ("Initialize", "Initialise")]:
        t = t.replace(old, new)
    return t


def make_sentence(t):
    return t[:1].upper() + t[1:].rstrip(".") + "."


def not_none(*args):
    return [x for x in args if x != None]


def make_section(title, items):
    s = ""
    if items:
        underline = "-" * len(title)
        s = f"{title}\n{underline}\n\n"

    for dest, (names, help_str) in sorted(items):
        names = " or ".join([f"``{name}``" for name in names])
        description = make_sentence(fix_spelling(help_str))
        s += f"{names}\n   {description}\n"

    s += "\n"
    return s


def main(docs_dir):
    """Generate reference documentation for the command line interface,
    creating pages in the docs/reference/commands directory and creating the
    directory itself if necessary."""

    # Create the directory for the commands reference.
    commands_ref_dir = docs_dir / "reference" / "commands"
    if not commands_ref_dir.exists():
        commands_ref_dir.mkdir()

    # Create a dispatcher like Charmcraft does to get access to the same options.
    app = create_app()
    command_groups = app.command_groups

    dispatcher = app._create_dispatcher()

    help_builder = dispatcher._help_builder

    global_options = {}
    for arg in dispatcher.global_arguments:
        opts = not_none(arg.short_option, arg.long_option)
        global_options[arg.name] = (opts, arg.help_message)

    toc = []

    for group in command_groups:
        group_name = group.name.lower() + "-commands" + os.extsep + "rst"
        group_path = commands_ref_dir / group_name
        g = group_path.open("w")

        for cmd_class in group.commands:
            if cmd_class.hidden:
                continue
            cmd = cmd_class({"app": app.app, "services": app.services})
            p = _CustomArgumentParser(help_builder)
            cmd.fill_parser(p)

            options = {}
            required = []
            usage_args = []
            options_str = " "

            # Keep the parser's order so positional arguments appear in the usage
            # line in the order the command expects them, as in `charmcraft help`.
            for action in p._actions:
                # argparse leaves metavar as None unless the command sets it.
                names = action.option_strings or [action.metavar or action.dest]
                if not action.option_strings:
                    usage_args.append(f"<{names[0]}>")
                if action.required:
                    required.append((action.dest, (names, action.help)))
                elif action.option_strings and action.dest not in global_options:
                    options[action.dest] = (action.option_strings, action.help)

            cmd_path = commands_ref_dir / (cmd.name + os.extsep + "rst")

            if options or global_options:
                options_str += "[options]"
            required_str = "".join(f" {arg}" for arg in usage_args)

            f = cmd_path.open("w")
            f.write(command_page_header(cmd, options_str, required_str))
            f.write(make_section("Required", required))
            f.write(make_section("Options", options.items()))
            f.write(make_section("Global options", global_options.items()))

            # Add a section for the command to be included in the group reference.
            g.write(f":ref:`ref_commands_{cmd.name}`\n")
            g.write(
                "   " + make_sentence(fix_spelling(cmd.help_msg)).replace("\n", "\n   ") + "\n\n"
            )

            # Add an entry in the table of contents.
            toc.append(cmd.name)

    toc_path = commands_ref_dir / "toc.rst"
    f = toc_path.open("w")
    f.write(".. toctree::\n   :hidden:\n\n")
    for name in sorted(toc):
        f.write(f"   /reference/commands/{name}\n")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        main(pathlib.Path(sys.argv[1]))
