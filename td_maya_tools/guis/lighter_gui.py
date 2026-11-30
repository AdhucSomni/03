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

# Imports That You Wrote
from td_maya_tools.lighter import affect_light
from td_maya_tools.guis.maya_gui_utils import get_maya_window, HLine

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#


#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- CLASSES --#

class SpotLightLayout(QtWidgets.QGridLayout):
    """
    This class makes a layout for editing a spotlight.
    """

    def __init__(self, shape_node=None):
        """
        :param shape_node: The shape node of a spotlight
        :type shape_node: str
        """
        QtWidgets.QGridLayout.__init__(self)
        self.sl_shape = shape_node
        self.light_color = None
        self.intensity_sect = None
        self.cone_angle_sect = None

    def build_layout(self):
        """
        This method builds the layout for the color and intensity sections.

        :return: True
        """
        # Make sure that a light exists.
        if not cmds.objExists(self.sl_shape):
            cmds.warning('No spotlight exists in the scene.')
            return None

        # Get the transform node from the shape node.
        parents = cmds.listRelatives(self.sl_shape, parent=True)
        trans_node = parents[0]
        name_lbl = QtWidgets.QLabel(trans_node)
        self.addWidget(name_lbl, 0, 0)

        # Add the color and intensity layouts.
        self.addLayout(self.build_color_layout(), 1, 0)
        self.addLayout(self.build_intensity_layout(), 2, 0)
        return True

    def build_color_layout(self):
        """
        This method builds the color section layout.

        :return: The color layout
        :rtype: QtWidgets.QGridLayout
        """
        color_layout = QtWidgets.QGridLayout()

        # Add a Hline.
        horz_line = HLine()
        horz_line.make_line()
        color_layout.addWidget(horz_line, 0, 0, 1, 2)

        # Add a label
        color_lbl = QtWidgets.QLabel('Set light color:')
        color_layout.addWidget(color_lbl, 1, 0, 1, 2)

        # Add a button that opens the color picker.
        color_btn = QtWidgets.QPushButton('Pick Color Here')
        color_btn.clicked.connect(self.open_color_picker)
        color_layout.addWidget(color_btn, 2, 0)

        # A widget using a swatch that shows the light's current color.
        red, green, blue = cmds.getAttr(f'{self.sl_shape}.color')[0]
        swatch_color = QtGui.QColor.fromRgbF(red, green, blue)
        self.light_color = QtWidgets.QLabel()
        self.light_color.setFixedSize(60, 30)
        self.light_color.setStyleSheet(f'background-color {swatch_color.name()}')
        color_layout.addWidget(self.light_color, 2, 1)

        return color_layout

    def build_intensity_layout(self):
        """
        This method builds the intensity and cone angle section.

        :return: The intensity layout
        :rtype: QtWidgets.QGridLayout
        """
        intensity_layout = QtWidgets.QGridLayout()

        # Add a Hline.
        line = HLine()
        line.make_line()
        intensity_layout.addWidget(line, 0, 0, 1, 2)

        # Add section labels
        intensity_lbl = QtWidgets.QLabel('Intensity:')
        cone_angle_lbl = QtWidgets.QLabel('Cone Angle:')
        intensity_layout.addWidget(intensity_lbl, 1, 0)
        intensity_layout.addWidget(cone_angle_lbl, 2, 0)

        # Add the intensity section.
        self.intensity_sect = QtWidgets.QDoubleSpinBox()
        self.intensity_sect.setRange(0, 1000)
        self.intensity_sect.setValue(cmds.getAttr(f'{self.sl_shape}.intensity'))
        self.intensity_sect.valueChanged.connect(self.intensity_changed)
        intensity_layout.addWidget(self.intensity_sect, 1, 1)

        # Add the cone angle section.
        self.cone_angle_sect = QtWidgets.QDoubleSpinBox()
        self.cone_angle_sect.setRange(0, 180)
        self.cone_angle_sect.setValue(cmds.getAttr(f'{self.sl_shape}.coneAngle'))
        self.cone_angle_sect.valueChanged.connect(self.cone_angle_changed)
        intensity_layout.addWidget(self.cone_angle_sect, 2, 1)

        return intensity_layout

    def intensity_changed(self, value):
        """
        This method updates a light's intensity.

        :param value: The updated intensity value
        :type value: float
        """
        affect_light(spotlight=self.sl_shape, intensity=value)

    def cone_angle_changed(self, value):
        """
        This method updates a light's cone angle.

        :param value: The updated cone angle value
        :type value: float
        """
        affect_light(spotlight=self.sl_shape, cone_angle=value)

    def open_color_picker(self):
        """
        This method opens a color menu, then updates the light's color.
        """
        # Open the color menu
        new_color = QtWidgets.QColorDialog.getColor()

        # Add a user cancel if no color is chosen that leaves the color unchanged
        if new_color.isValid():
            # gets RGB values
            red = new_color.redF()
            green = new_color.greenF()
            blue = new_color.blueF()

            #updates light's color value
            affect_light(spotlight=self.sl_shape, colors=[red, green, blue])
            self.light_color.setStyleSheet(f'background-color: {new_color.name()}')


class LighterGUI(QtWidgets.QDialog):
    """
    This class makes a GUI for editing a spotlight.
    """

    def __init__(self):
        QtWidgets.QDialog.__init__(self, parent=get_maya_window())
        self.spotlight_layout = None

    def init_gui(self):
        """
        This method finds a spotlight and shows the GUI.
        """
        # Find the spotlight shapes in a scene
        spotlight = cmds.ls(type='spotLight')

        # Make the main layout.
        main_vb = QtWidgets.QVBoxLayout(self)

        # Make the layout for the  spotlight and add it.
        self.spotlight_layout = SpotLightLayout(spotlight[0])
        self.spotlight_layout.build_layout()
        main_vb.addLayout(self.spotlight_layout)

        # Add some stuff for the window.
        self.setGeometry(300, 300, 300, 250)
        self.setWindowTitle('Spotlight Editor')
        self.show()