#!/usr/bin/env python
#SETMODE 777

#----------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------ HEADER --#

"""
:author:
    Lazarus Avila-Fisher

:synopsis:
    This module makes a GUI used to change the color, intensity,
        and cone angle values of a spotlight.

:description:
    This modules contains two classes to change values of a spotlight in maya through a GUI.


    SpotLightLayout contains six methods to construct a gui layout, edit its layout, and change the
        intensity, color, and cone angle values of a spotlight:

        def build_layout(): locates a spotlight in a maya scene and uses build_color_layout
            and build_intensity_layout to customize the GUI.

        def build_color_layout(): inherits from maya_gui_utils to format the color section of
            the gui, while also adding buttons and widgets to edit and display the light's color

        def build_intensity_layout(): inherits from maya_gui_utils to format the intensity section
            of the gui, while also adding buttons and widgets to edit and display the
                light's intensity.

        def intensity_changed(): inherits from lighter.py and def affect_light(): to add
            functionality to the guis intensity section.

        def cone_angle_changed(): inherits from lighter.py and def affect_light(): to add
            functionality to the guis cone angle section.

        def color_picker(): opens a color swatch for the user to select light colors.

    LighterGUI contains the def init_gui(): method to display the GUI to the user.

:applications:
    This module requires Maya to run the script.
"""

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- IMPORTS --#

# Default Python Imports
import maya.cmds as cmds
from PySide6 import QtWidgets, QtGui
from PySide6.QtWidgets import QColorDialog
from PySide6.QtGui import QColor
#Delete later
from importlib import reload
# Imports That You Wrote
from td_maya_tools.guis.lighter import affect_light
from td_maya_tools.guis.maya_gui_utils import get_maya_window
from td_maya_tools.guis import light_gui
from td_maya_tools.guis import maya_gui_utils
reload(maya_gui_utils)
from td_maya_tools.guis.maya_gui_utils import HLine

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#


#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- CLASSES --#

class SpotLightLayout(QtWidgets.QDialog):
    """
    This class creates the layout for the spotlight adjustment GUI
    """

    def __init__(self, shape_node=None):
        QtWidgets.QDialog.__init__(self, parent=get_maya_window())
        self.main_vb = QtWidgets.QVBoxLayout(self)
        self.spotlight = shape_node
        self.intensity_le = None
        self.cone_angle_le = None
        self.color_preview_lbl = None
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

            #Makes lines to seperate layouts
            lbl_line = HLine()
            lbl_line.make_line()
            color_line = HLine()
            color_line.make_line()

            # Adds Widgets to main Layout
            self.main_vb.addWidget(light_lbl)
            self.main_vb.addWidget(lbl_line)
            self.main_vb.addLayout(self.build_color_layout())
            self.main_vb.addWidget(color_line)
            self.main_vb.addLayout(self.build_intensity_layout())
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
    This class creates
    """

    def __init__(self):
        """
        Finds the spotlight in the scene and displays the GUI interface
        """
        QtWidgets.QDialog.__init__(self, parent=get_maya_window())
        self.light_node = None
        self.main_vb = QtWidgets.QVBoxLayout(self)

    def init_gui(self):
        """
        Finds the spotlight in the scene and displays the GUI interface
            """
        sel = cmds.ls(type='spotLight')

        if sel:
            self.light_node = sel[0]
            spotlight_layout = SpotLightLayout(self.light_node)
            spotlight_layout.build_layout()

            self.main_vb.addWidget(spotlight_layout)

            self.setGeometry(300, 300, 250, 150)
            self.setWindowTitle('Light GUI')
            self.show()
        else:
            cmds.warning('No spotlight in scene')



