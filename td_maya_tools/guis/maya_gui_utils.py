#!/usr/bin/env python
#SETMODE 777

#----------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------ HEADER --#

"""
:author:
    Audrey Fuex, Ayden Maher and Lazarus Avila-Fisher
    ajm230018
    axf230029
    lxa240031

:synopsis:
    This module changes the color, intensity, and cone angle values of a spotlight.

:description:
    This modules contains the get_maya_window() function and the Hline class.

    def get_maya_window(): creates a pointer to a window and returns it using
        QtWidgets and wrapInstance

    Hline is passed QtWidgets.QFrame and contains the def make_line() method which creates
        a horizontal line by editing framestyle.

:applications:
    This module requires Maya to run the script.

:see_also:
    Any other code that you have written that this module is similar to.
"""

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- IMPORTS --#

# Default Python Imports
from maya import OpenMayaUI
from PySide6 import QtWidgets
from shiboken6 import wrapInstance

# Imports That You Wrote

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#

def get_maya_window():
    """
    This function gets a pointer to the Maya window and returns it.

    :return: A pointer to a Maya window.
    :type: pointer
    """
    pointer = OpenMayaUI.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QtWidgets.QWidget)

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- CLASSES --#

class HLine(QtWidgets.QFrame):
    """
    This class makes a horizontal line for a GUI.
    """

    def make_line(self):
        """
        This method sets the frame style so it shows up as a horizontal line.
        """
        self.setFrameStyle(QtWidgets.QFrame.HLine)
        self.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)

class VLine(QtWidgets.QFrame):
    """
    This class makes a vertical line for a GUI.
    """
    def make_line(self):
        """
        this method sets the frame style so it shows up as a vertical line.
        """
        self.setFrameShape(QtWidgets.QFrame.VLine)
        self.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)