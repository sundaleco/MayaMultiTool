from maya import cmds


def get_selection():

    return cmds.ls(selection=True, transforms=True)


def add_prefix_and_suffix(name, prefix, suffix):

    return prefix + name + suffix


def watch_selection(on_selection_function):

    return cmds.scriptJob(event=["SelectionChanged", on_selection_function])


def stop_watch_selection(job):

    if cmds.scriptJob(exists=job):

        cmds.scriptJob(kill=job)


def replace_text(name, find_text, replace_text):

    if find_text != "":
        name = name.replace(find_text, replace_text)

    return name


def add_color(selection, rgb):

    for obj in selection:

        cmds.setAttr(obj + ".useOutlinerColor", True)

        cmds.setAttr(
            obj + ".outlinerColor",
            rgb[0], rgb[1], rgb[2],
            type="double3"
        )


def apply_changes(selection, prefix, suffix, find_text, replacement, rgb):

    cmds.undoInfo(openChunk=True)

    try:

        add_color(selection, rgb)

        for obj in selection:

            new_name = replace_text(obj, find_text, replacement)

            new_name = add_prefix_and_suffix(new_name, prefix, suffix)

            cmds.rename(obj, new_name)

    finally:

        cmds.undoInfo(closeChunk=True)