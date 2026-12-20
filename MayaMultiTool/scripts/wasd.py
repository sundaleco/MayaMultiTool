import maya.mel as mel
import maya.cmds as cmds
from PySide6.QtWidgets import QMessageBox

def activate_walk(checked):

    
    if checked:
        cmds.setFocus("modelPanel4")
        mel.eval("WalkTool;")

        
    else:
        cmds.setToolTo("selectSuperContext")


    
def spawn_mesh_at_location(can_wasd, mesh_type):


    if can_wasd == True : 

        camera = cmds.modelEditor("modelPanel4", query=True, camera=True)

        position = cmds.xform(camera, query=True, worldSpace=True, translation=True)


        if mesh_type == 1:
            mesh = cmds.polyCube()[0]

        elif mesh_type == 2:
            mesh = cmds.polySphere()[0]

        elif mesh_type == 3:
            mesh = cmds.polyCylinder()[0]

        elif mesh_type == 4:
            light = cmds.spotLight()
            mesh = cmds.listRelatives(light, parent=True)[0]

        elif mesh_type == 5:
            light = cmds.pointLight()
            mesh = cmds.listRelatives(light, parent=True)[0]

        elif mesh_type == 6:
            mesh = cmds.camera()[0]

        elif mesh_type == 7:
            mesh = cmds.spaceLocator()[0]

        else:
            return

        
        rotation = cmds.xform(camera, query=True, worldSpace=True, rotation=True)
        cmds.xform(mesh, worldSpace=True, rotation=rotation)
        cmds.xform(mesh, worldSpace=True, translation=position)

    else : 

        QMessageBox.warning(None, "Error", "Enable WASD navigation first.")