#!/usr/bin/env python
# SETMODE 777

# ----------------------------------------------------------------------------------------#
# ------------------------------------------------------------------------------ HEADER --#

"""
:author:
    Audrey Fuex, Ayden Maher and Lazarus Avila-Fisher
    ajm230018
    axf230029
    lxa240031

:synopsis:
    This module creates the layout and logic for a spotlight editor.

:description:
    The module will create three seperate layouts that will modify a maya spotlight.
    These layouts will include the intenstiy, cone angle, and color.

:applications:
    Maya

:see_also:
    It will be apart of three seperate modules
"""

# ----------------------------------------------------------------------------------------#
# ----------------------------------------------------------------------------- IMPORTS --#

# Default Python Imports
import os
import maya.cmds as cmds
from PySide6 import QtWidgets, QtGui
from PySide6.QtWidgets import QColorDialog
from PySide6.QtGui import QColor
#Delete later
from importlib import reload
# Imports That You Wrote
from td_maya_tools.guis import lighter
reload(lighter)
from td_maya_tools.guis.lighter import affect_light, read_light_xml, apply_transformations
from td_maya_tools.guis.maya_gui_utils import get_maya_window
from td_maya_tools.guis import maya_gui_utils
reload(maya_gui_utils)
from td_maya_tools.guis.maya_gui_utils import HLine, VLine
from td_maya_tools.guis.lighter import Autovivification


# ----------------------------------------------------------------------------------------#
# --------------------------------------------------------------------------- FUNCTIONS --#

# ----------------------------------------------------------------------------------------#
# ----------------------------------------------------------------------------- CLASSES --#

class SpotLightLayout(QtWidgets.QDialog):
    """
    This class creates the layout for the spotlight adjustment GUI
    """

    def __init__(self, shape_node=None):
        QtWidgets.QDialog.__init__(self, parent=get_maya_window())
        self.main_vb = QtWidgets.QVBoxLayout()
        self.main_hb = QtWidgets.QHBoxLayout(self)
        self.spotlight = shape_node
        self.intensity_le = None
        self.cone_angle_le = None
        self.color_preview_lbl = None
        self.light_cb = None
        self.r = None
        self.g = None
        self.b = None

    def build_layout(self):
        """
        Creates the Main GUI layout and verifies if a spotlight exists
        :return: True
        """
        if self.spotlight:

            # Creates label for spotlight
            spotlight_transform = cmds.listRelatives(self.spotlight, parent=True)
            light_lbl = QtWidgets.QLabel(spotlight_transform[0], self)
            light_lbl.setStyleSheet("font-size: 14pt; font-weight: bold;")

            #create checkbox and place it next to the label
            self.light_cb = QtWidgets.QCheckBox()
            title_hb = QtWidgets.QHBoxLayout()
            title_hb.addWidget(light_lbl)
            title_hb.addWidget(self.light_cb)
            title_hb.addStretch()

            #Makes horizontal lines to seperate layouts
            lbl_line = HLine()
            lbl_line.make_line()
            color_line = HLine()
            color_line.make_line()

            # create vertical lines to seperate layouts
            vert_line = VLine()
            vert_line.make_line()

            # Adds Widgets to main Layout
            self.main_vb.addLayout(title_hb)
            self.main_vb.addWidget(lbl_line)
            self.main_vb.addLayout(self.build_color_layout())
            self.main_vb.addWidget(color_line)
            self.main_vb.addLayout(self.build_intensity_layout())

            # add vb to hb and add vertical divider
            self.main_hb.addLayout(self.main_vb)
            self.main_hb.addWidget(vert_line)
            self.setLayout(self.main_hb)

            return True

        else:
            cmds.warning('No spotlight in scene')
            return None

    def build_color_layout(self):
        """
        Creates GUI layout for the color selection
        :return: Layout created
        """
        # Creates the HBox and Vbox layouts for the color and label
        color_vb = QtWidgets.QVBoxLayout(self)
        label_hb = QtWidgets.QHBoxLayout()
        color_hb = QtWidgets.QHBoxLayout()

        # Creates the label and button for the color selection
        color_title_lbl = QtWidgets.QLabel('Set Light Color')
        color_picker_btn = QtWidgets.QPushButton('Open Picker')

        # Creates box label for the color
        self.color_preview_lbl = QtWidgets.QLabel()
        self.color_preview_lbl.setFixedSize(100, 25)

        #Gets default color values
        r = cmds.getAttr(f'{self.spotlight}.colorR') * 255
        g = cmds.getAttr(f'{self.spotlight}.colorG') * 255
        b = cmds.getAttr(f'{self.spotlight}.colorB') * 255

        #Displays default color values on to labek
        self.color_preview_lbl.setStyleSheet(f"background-color: rgb({r}, {g}, {b})")

        #Connects color button to color picker
        color_picker_btn.clicked.connect(self.open_color_picker)

        # Adds the label and button to their HBox layouts
        label_hb.addWidget(color_title_lbl)
        color_hb.addWidget(color_picker_btn)
        color_hb.addWidget(self.color_preview_lbl)

        # Adds the HBox layouts to the VBox layout
        color_vb.addLayout(label_hb)
        color_vb.addLayout(color_hb)

        return color_vb
    def build_intensity_layout(self):
        """
        Creates GUI layout for the intensity selection
        :return: Layout created
        """
        # Create Layouts
        intensity_vb = QtWidgets.QVBoxLayout(self)
        label_hb = QtWidgets.QHBoxLayout()
        intensity_hb = QtWidgets.QHBoxLayout()

        # Create intensity and cone angle widgets
        intensity_lbl = QtWidgets.QLabel('Set Intensity')
        cone_lbl = QtWidgets.QLabel('Set Cone Angle')

        #Adds widgets to the Label Hbox
        label_hb.addWidget(intensity_lbl)
        label_hb.addWidget(cone_lbl)

        # Creates line edit for intensity and connects it to affect_light function
        self.intensity_le = QtWidgets.QLineEdit()
        intensity_val = cmds.getAttr(f'{self.spotlight}.intensity')
        self.intensity_le.setText(f'{intensity_val}')
        self.intensity_le.editingFinished.connect(self.intensity_changed)

        # Creates line edit for cone angle and connects it to affect_light function
        self.cone_angle_le = QtWidgets.QLineEdit()
        cone_val = cmds.getAttr(f'{self.spotlight}.coneAngle')
        self.cone_angle_le.setText(f'{cone_val}')
        self.cone_angle_le.editingFinished.connect(self.cone_angle_changed)

        # Adds both line edits to hBox layouts
        intensity_hb.addWidget(self.intensity_le)
        intensity_hb.addWidget(self.cone_angle_le)

        # Adds both layouts to main layout
        intensity_vb.addLayout(label_hb)
        intensity_vb.addLayout(intensity_hb)

        return intensity_vb

    def intensity_changed(self):
        """
        Updates the intensity of the light
        """
        new_in = float(self.intensity_le.text())
        affect_light(self.spotlight, intensity=new_in)

    def cone_angle_changed(self):
        """
        Updates the cone angle of the light
        """
        new_ca = float(self.cone_angle_le.text())
        affect_light(self.spotlight, cone_angle=new_ca)

    def open_color_picker(self):
        """
        Opens the color picker GUI for user to select a color
        """
        # If the light has a color, adjusts the rgb values to match it
        if self.r is None or self.g is None or self.b is None:
            maya_color = cmds.getAttr(f'{self.spotlight}.color')
            self.r, self.g, self.b = maya_color[0]

        # Adjusts the Maya 0-1 float color to 0-255 ints
        og_color = QColor(int(self.r * 255), int(self.g * 255), int(self.b * 255))

        # Creates the pop up allowing user to select a color
        user_color = QColorDialog.getColor(initial=og_color, parent = self,
                                           title = 'Select Color')

        if user_color.isValid():
            # Collects the Maya 0-1 color float values
            self.r = user_color.redF()
            self.g = user_color.greenF()
            self.b = user_color.blueF()

            # Creates the int values for the color preview label
            r_int = user_color.red()
            g_int = user_color.green()
            b_int = user_color.blue()

            # Changes the preview label color to match current color
            self.color_preview_lbl.setStyleSheet(
            f"background-color: rgb({r_int}, {g_int}, {b_int});")

        # Change color to users selection
        affect_light(self.spotlight, colors=(self.r, self.g, self.b))


class LighterGUI(QtWidgets.QDialog):
    """
    This class creates the light GUI
    """
    def __init__(self):
        """
        Finds the spotlight in the scene and displays the GUI interface
        """
        QtWidgets.QDialog.__init__(self, parent=get_maya_window())
        self.light_node = None
        self.light_lst = None
        self.light_color_lbl = None
        self.cone_angle_le = None
        self.intensity_le = None
        self.translation_le = None
        self.rotation_le = None
        self.attr_frm = None

        self.lights_dict = None
        self.spotlight_layouts = []

        self.main_hb = QtWidgets.QHBoxLayout(self)

    def init_gui(self):
        """
        Finds the spotlight in the scene and displays the GUI interface
            """
        # Patch to prevent multiple guis from being made, fix later
        if self.spotlight_layouts:
            self.show()
            self.raise_()
            return

        sel = cmds.ls(type='spotLight')

        if sel:
            lights_layout = QtWidgets.QGridLayout()

            i = 0
            for light in sel:
                spotlight_layout = SpotLightLayout(light)
                spotlight_layout.build_layout()
                spotlight_layout.setFixedWidth(235)

                self.spotlight_layouts.append(spotlight_layout)

                lights_layout.addWidget(spotlight_layout, i // 3, i % 3)
                i += 1

            self.main_hb.addLayout(lights_layout)


            self.main_hb.addLayout(self.build_xml_layout())


            self.setWindowTitle('Light GUI')
            self.show()
        else:
            cmds.warning('No spotlight in scene')

    def build_xml_layout(self):
        """
        This method build the layout for the xml dictionary and returns it
        :return: Layout
        """
        #Make main layout
        xml_vb = QtWidgets.QVBoxLayout(self)

        #Make light list
        self.light_lst = QtWidgets.QListWidget()
        self.light_lst.itemClicked.connect(self.list_view_item_clicked)

        #Make Layout for Attributes
        self.attr_frm = QtWidgets.QFormLayout()

        #Add Line edits
        self.light_color_lbl = QtWidgets.QLabel()
        self.light_color_lbl.setFixedSize(100, 25)
        self.cone_angle_le = QtWidgets.QLineEdit()
        self.intensity_le = QtWidgets.QLineEdit()
        self.translation_le = QtWidgets.QLineEdit()
        self.rotation_le = QtWidgets.QLineEdit()

        #Add to form layout
        self.attr_frm.addRow('Color', self.light_color_lbl)
        self.attr_frm.addRow('Cone Angle', self.cone_angle_le)
        self.attr_frm.addRow('Intensity', self.intensity_le)
        self.attr_frm.addRow('Translation', self.translation_le)
        self.attr_frm.addRow('Rotation', self.rotation_le)

        #Add Read XML button
        xml_btn = QtWidgets.QPushButton('Read XML')
        xml_btn.clicked.connect(self.read_xml_clicked)

        #Add Apply and Cancel Button Widgets
        options_hb = QtWidgets.QHBoxLayout()
        apply_btn = QtWidgets.QPushButton('Apply')
        apply_btn.clicked.connect(self.apply_clicked)
        cancel_btn = QtWidgets.QPushButton('Cancel')
        cancel_btn.clicked.connect(self.close)
        options_hb.addWidget(apply_btn)
        options_hb.addWidget(cancel_btn)

        #Add stuff to main layout
        xml_vb.addWidget(self.light_lst)
        xml_vb.addLayout(self.attr_frm)
        xml_vb.addWidget(xml_btn)
        xml_vb.addLayout(options_hb)

        return xml_vb

    def read_xml_clicked(self):
        """
        This method reads the xml dictionary and makes one in python
        :return: True
        """
        #Get file Path
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(caption='Open File',
                                                             dir='C:/Users',
                                                             filter='XML Files (*.xml)')
        if not file_path:
            return None

        #Apply file path to read xml
        self.lights_dict = read_light_xml(file_path)

        #Add items to list widgets
        for maya_lights in self.lights_dict:
            for attr in self.lights_dict[maya_lights]:
                self.light_lst.addItem(attr)
        return True

    def apply_clicked(self):
        """
        This method applies the xml light settings to the lights in the scene
        """
        selected = self.light_lst.selectedItems()
        if not self.lights_dict:
            self.display_message('No Settings', 'You must load some '
                                                'settings first')
            return None

        checked_layout = []
        for layout in self.spotlight_layouts:
            if layout.light_cb.isChecked():
                checked_layout.append(layout)

        if not checked_layout:
            self.display_message('Settings Not Applied',
                                 'Nothing was selected to apply the settings to')
            return None

        #get settings for clicked item
        setting_name = selected[0].text()
        for maya_lights in self.lights_dict:
            settings = self.lights_dict[maya_lights][setting_name]

        #convert to floats
        color = list(map(float, settings['color'].split(',')))
        cone_angle = float(settings['cone_angle'])
        intensity = float(settings['intensity'])
        translation = list(map(float, settings['translation'].split(',')))
        rotation = list(map(float, settings['rotation'].split(',')))

        #apply settings to checked layouts
        for layout in self.spotlight_layouts:
            if layout.light_cb.isChecked():
                #update light
                transform = cmds.listRelatives(layout.spotlight, parent=True)[0]
                affect_light(layout.spotlight, colors=color, intensity=intensity,
                             cone_angle=cone_angle)
                apply_transformations(transform, translation,rotation)

                #updates gui to match new settings
                layout.r, layout.g, layout.b = color
                layout.color_preview_lbl.setStyleSheet(
                    f"background-color: rgb({int(color[0]*255)},"
                    f"{int(color[1] * 255)}, {int(color[2] * 255)});")
                layout.intensity_le.setText(f"{intensity}")
                layout.cone_angle_le.setText(f"{cone_angle}")

        self.display_message('Settings Applied', 'Your selected settings '
                                                 'have been applied')
        return True

    def list_view_item_clicked(self):
        """
        This method changes the values of the line edits
        :return: True
        """
        #Grab selected item
        selected_item = self.light_lst.selectedItems()
        line_edit_lst = [self.light_color_lbl, self.cone_angle_le, self.intensity_le,
                         self.translation_le, self.rotation_le]

        #Sort dictionary into line edits
        counter= 0
        for maya_lights in self.lights_dict:
            for attr in self.lights_dict[maya_lights][selected_item[0].text()]:
                if counter == 0:
                    color_txt = self.lights_dict[maya_lights][selected_item[0].text()][
                        attr]
                    color_lst = color_txt.split(',')
                    float_list = [float(x) for x in color_lst]

                    self.light_color_lbl.setStyleSheet(
                        f"background-color: rgb({int(float_list[0]*255)},"
                        f" {int(float_list[1]*255)}, "
                        f"{int(float_list[2]*255)}"");")
                    counter += 1
                    continue
                line_edit_lst[counter].setText(self.lights_dict[maya_lights]
                                               [selected_item[0].text()][attr])
                counter += 1
            counter = 0
        return True

    @classmethod
    def display_message(cls, title = None, message=None):
        """
        Creates a pop-up dialog box to inform the user about the selection

        :param title: Title of message box
        :type: str

        :param message: Message displayed in the box
        :type: str
        """
        # Create message box and display it to the user
        message_box = QtWidgets.QMessageBox()
        message_box.setWindowTitle(title)
        message_box.setText(message)
        message_box.exec_()







