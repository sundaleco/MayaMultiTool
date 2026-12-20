from maya import cmds
from maya import mel


def create_shelf():

    shelf_name = "MayaMultiTool"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exists=True):

        buttons = cmds.shelfLayout(shelf_name, query=True, childArray=True) or []

        for button in buttons:
            cmds.deleteUI(button)

    else:
        cmds.shelfLayout(shelf_name, parent=top_shelf)

    cmds.shelfButton(
        parent=shelf_name,
        label="MayaMultiTool",
        annotation="Open Maya Multi Tool",
        image1="MayaMultiTool.png",
        imageOverlayLabel="MultiTool",
        command="import Main; Main.main()",
        sourceType="python",
    )