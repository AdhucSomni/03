#!/usr/bin/env python
#SETMODE 777

#----------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------ HEADER --#

"""
:author:
    Audrey Fuex and Ayden Maher
    ajm230018
    axf230029

:synopsis:
    Displays layout for lighter_gui.py.

:description:
    This module will grab the layout information from lighter_gui.py and give it the
    spotliight node information and displays the window.

:applications:
    Maya

:see_also:
    None
"""

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- IMPORTS --#

# Default Python Imports
import maya.cmds as cmds
from PySide6 import QtWidgets, QtGui
# Imports That You Wrote
from td_maya_tools.guis.lighter import affect_light
from td_maya_tools.guis.maya_gui_utils import get_maya_window
import td_maya_tools.guis.lighter_gui as lg

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- CLASSES --#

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
            spotlight_layout = lg.SpotLightLayout(self.light_node)
            spotlight_layout.build_layout()

            self.main_vb.addWidget(spotlight_layout)

            self.setGeometry(300, 300, 250, 150)
            self.setWindowTitle('Light GUI')
            self.show()
        else:
            cmds.warning('No spotlight in scene')


