from PySide6.QtWidgets import (QWidget,
                                QVBoxLayout, 
                                 QGroupBox, 
                                   QListWidget, 
                                  QHBoxLayout,
                                 QPushButton,
                                QLabel, 
                                 QLineEdit,
                                   QListWidgetItem,
                                     QTabWidget,
                                    QColorDialog,
                                   QCheckBox,
                                  QButtonGroup,
                                          )
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
import maya.cmds as cmds

import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance

import importlib
import Rename
importlib.reload(Rename)

import wasd
importlib.reload(wasd)


def maya_main_window():  #always on top
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)


class ProgramUI(QWidget):

#region ui


    def __init__(self):
        super().__init__(maya_main_window())

        self.custom_color = (0.8, 0.8, 0.8)

        self.setWindowTitle("Maya Rename Tool")
        self.setWindowFlags(Qt.Window)
        self.create_ui()

        self.connect_selection_changed()
  

    def create_ui(self):         # ui         

        self.layout_main = QVBoxLayout(self)

        self.create_tabs()
        self.create_preview_ui()
        self.create_preview_selection_ui()
        self.create_preview_changes_ui()
        self.create_prefix_setting()
        self.create_suffix_setting()
        self.create_replace_setting()
        self.create_custom_color_setting()
        self.create_apply_button()

        self.create_wasd_button()
        self.create_spawn_setting()

        self.tabs.currentChanged.connect(self.on_tab_changed)

        self.on_selection_changed()


    def create_tabs(self):

        self.tabs = QTabWidget()

        self.first_tab = QWidget()
        self.second_tab = QWidget()
       

        self.tabs.addTab(self.first_tab, "Rename Tool")
        self.tabs.addTab(self.second_tab, "WASD")


        self.layout_first_tab = QVBoxLayout(self.first_tab)
        self.layout_second_tab = QVBoxLayout(self.second_tab)
        

        self.layout_main.addWidget(self.tabs)


    def create_preview_ui(self):

        self.preview_layout = QHBoxLayout()

        self.layout_first_tab.addLayout(self.preview_layout)


    def create_preview_changes_ui(self):

        group_changes = QGroupBox("Preview Changes")

        layout_changes = QVBoxLayout()
        self.selection_changes = QListWidget()

        layout_changes.addWidget(self.selection_changes)

        group_changes.setLayout(layout_changes)

        self.preview_layout.addWidget(group_changes)


    def create_preview_selection_ui(self):

        group_selection = QGroupBox("Preview Selection")
        layout_selection = QVBoxLayout()

        self.selection_list = QListWidget()

        layout_selection.addWidget(self.selection_list)
        group_selection.setLayout(layout_selection)

        self.preview_layout.addWidget(group_selection)


    def create_apply_button(self):

        self.apply_button = QPushButton("Apply Changes")

        self.layout_first_tab.addWidget(self.apply_button)

        self.apply_button.clicked.connect(self.apply_changes)


    def create_prefix_setting(self):

        self.prefix_hbox = QHBoxLayout()

        self.prefix_line_edit = QLineEdit()
        self.prefix_label = QLabel("Prefix : ")

        self.prefix_hbox.addWidget(self.prefix_label)
        self.prefix_hbox.addWidget(self.prefix_line_edit)

        self.layout_first_tab.addLayout(self.prefix_hbox)

        self.prefix_line_edit.textChanged.connect(self.show_changes)


    def create_suffix_setting(self):

        self.suffix_hbox = QHBoxLayout()

        self.suffix_line_edit = QLineEdit()
        self.suffix_label = QLabel("Suffix : ")

        self.suffix_hbox.addWidget(self.suffix_label)
        self.suffix_hbox.addWidget(self.suffix_line_edit)

        self.layout_first_tab.addLayout(self.suffix_hbox)

        self.suffix_line_edit.textChanged.connect(self.show_changes)


    def create_replace_setting(self):

        self.replace_hbox = QHBoxLayout()

        self.find_label = QLabel("Find text : ")
        self.find_line_edit = QLineEdit()

        self.replace_label = QLabel("Replace with : ")
        self.replace_line_edit = QLineEdit()

        self.replace_hbox.addWidget(self.find_label)
        self.replace_hbox.addWidget(self.find_line_edit)

        self.replace_hbox.addWidget(self.replace_label)
        self.replace_hbox.addWidget(self.replace_line_edit)

        self.layout_first_tab.addLayout(self.replace_hbox)

        self.find_line_edit.textChanged.connect(self.show_changes)
        self.replace_line_edit.textChanged.connect(self.show_changes)


    def create_custom_color_setting(self):     # color menu ui

        self.custom_color_hbox = QHBoxLayout()

        self.custom_color_label = QLabel("Color : ")
        self.custom_color_button = QPushButton("Choose Color")

        self.custom_color_hbox.addWidget(self.custom_color_label)
        self.custom_color_hbox.addWidget(self.custom_color_button)

        self.layout_first_tab.addLayout(self.custom_color_hbox)

        self.custom_color_button.clicked.connect(self.choose_color)


    def create_wasd_button(self):          #wasd ui

        group = QGroupBox("Navigation")
        layout = QVBoxLayout()

        self.wasd_button = QPushButton("Navigate WASD")
        self.wasd_button.setCheckable(True)

        layout.addWidget(self.wasd_button)

        group.setLayout(layout)

        self.layout_second_tab.addWidget(group)

        self.wasd_button.toggled.connect(wasd.activate_walk)


    def create_spawn_setting(self):

        group = QGroupBox("Spawn Settings")

        layout = QVBoxLayout()
        mesh_layout = QHBoxLayout()
        other_layout = QHBoxLayout()

        # Geometry

        self.cube_check = QCheckBox("Cube")
        self.sphere_check = QCheckBox("Sphere")
        self.cylinder_check = QCheckBox("Cylinder")

        # Others

        self.spot_check = QCheckBox("Spot Light")
        self.point_check = QCheckBox("Point Light")
        self.camera_check = QCheckBox("Camera")
        self.locator_check = QCheckBox("Locator")

        # Button Group

        self.mesh_group = QButtonGroup(self)

        self.mesh_group.addButton(self.cube_check, 1)
        self.mesh_group.addButton(self.sphere_check, 2)
        self.mesh_group.addButton(self.cylinder_check, 3)
        self.mesh_group.addButton(self.spot_check, 4)
        self.mesh_group.addButton(self.point_check, 5)
        self.mesh_group.addButton(self.camera_check, 6)
        self.mesh_group.addButton(self.locator_check, 7)

        self.cube_check.setChecked(True)

        # Geometry Layout

        mesh_layout.addWidget(self.cube_check)
        mesh_layout.addWidget(self.sphere_check)
        mesh_layout.addWidget(self.cylinder_check)

        layout.addWidget(QLabel("Geometry :"))
        layout.addLayout(mesh_layout)

        # Others Layout

        other_layout.addWidget(self.spot_check)
        other_layout.addWidget(self.point_check)
        other_layout.addWidget(self.camera_check)
        other_layout.addWidget(self.locator_check)

        layout.addWidget(QLabel("Others :"))
        layout.addLayout(other_layout)

        # Spawn Button

        self.spawn_button = QPushButton("Spawn Object At Current Location")

        layout.addWidget(self.spawn_button)

        group.setLayout(layout)

        self.layout_second_tab.addWidget(group)

        self.spawn_button.clicked.connect(self.spawn_mesh)

#endregion


#region functions

    def choose_color(self):

            color = QColorDialog.getColor()

            if color.isValid():

                self.custom_color = (color.redF(), color.greenF(), color.blueF())

                self.show_changes()


    def show_selection(self):

        selection = Rename.get_selection()

        self.selection_list.clear()

        for obj in selection:

            self.selection_list.addItem(obj)


    def show_changes(self):

        selection = Rename.get_selection()

        prefix = self.prefix_line_edit.text()
        suffix = self.suffix_line_edit.text()
        find_text = self.find_line_edit.text()
        replace_text = self.replace_line_edit.text()

        rgb = self.custom_color

        self.selection_changes.clear()

        for obj in selection:

            new_name = Rename.replace_text(obj, find_text, replace_text)

            new_name = Rename.add_prefix_and_suffix(new_name, prefix, suffix)

            item = QListWidgetItem(new_name)

            item.setForeground(QColor.fromRgbF(rgb[0], rgb[1], rgb[2]))

            self.selection_changes.addItem(item)


    def apply_changes(self):

        selection = Rename.get_selection()

        prefix = self.prefix_line_edit.text()
        suffix = self.suffix_line_edit.text()
        find_text = self.find_line_edit.text()
        replace_text = self.replace_line_edit.text()

        rgb = self.custom_color

        Rename.apply_changes(

            selection, prefix, suffix,
            find_text, replace_text, rgb

        )

      

        self.prefix_line_edit.clear()
        self.suffix_line_edit.clear()
        self.find_line_edit.clear()
        self.replace_line_edit.clear()

        self.on_selection_changed()

       
    def spawn_mesh(self):

        mesh_type = self.mesh_group.checkedId()

        can_wasd = self.wasd_button.isChecked()

        wasd.spawn_mesh_at_location(can_wasd, mesh_type)


    def on_tab_changed(self, index):
        if index == 0:
            self.wasd_button.setChecked(False)
        

    #endregion


#region scriptjob

    def connect_selection_changed(self):
        selection_change_event = "SelectionChanged"
        self.selection_job = cmds.scriptJob(
            event=[selection_change_event, self.on_selection_changed]
    )    


    def on_selection_changed(self):
        selected_objects = cmds.ls(selection=True, transforms=True)

        self.show_selection()
        self.show_changes()

        if not selected_objects:
            return


    def closeEvent(self, event):

        if cmds.scriptJob(exists=self.selection_job):
                cmds.scriptJob(kill=self.selection_job, force=True)

        super().closeEvent(event)


#endregion    