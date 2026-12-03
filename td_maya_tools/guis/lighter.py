#!/usr/bin/env python
#SETMODE 777

#----------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------ HEADER --#

"""
:author:
    Lazarus Avila-Fisher

:synopsis:
    This module changes the color, intensity, and cone angle values of a spotlight.

:description:
    This modules contains four functions to change values of a spotlight in maya.

    effect_light is passed four arguments: A spotlight object name, color values, intensity values,
    and cone angle values. It checks to see if values were passed in then passes the existing values to
    update_light_color, update_light_intensity, and update_light_cone_angle accordingly. If a value was not
    passed in, the function gives a warning to the user.

    update_light_color takes two arguments passed in from effect_light. It first checks to see if it received
    the arguments and gives the user a warning if it is missing any arguments. If all values are present the function
    changes the RGB values of the spotlight using an index and list.

    update_light_intenisty takes two arguments passed in from effect_light. It first checks to see if it received
    the arguments and gives the user a warning if it is missing any arguments. If all values are present the function
    changes the intensity value of the spotlight.

    update_light_cone_angle takes two arguments passed in from effect_light. It first checks to see if it received
    the arguments and gives the user a warning if it is missing any arguments. If all values are present the function
    changes the cone angle value of the spotlight.

:applications:
    This module requires Maya to run the script.

:see_also:
    Any other code that you have written that this module is similar to.
"""

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- IMPORTS --#

# Default Python Imports
import os
import maya.cmds as cmds
from xml.dom import minidom
import xml.etree.ElementTree as et
# Imports That You Wrote

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#

def affect_light(spotlight_node=None, colors=None,
                 intensity=None,cone_angle=None):
    """
    Checks if the spotlight_node is present and then uses other functions to affect the
    spotlight.
    :param spotlight_node: Name of the spotlight node
    :type: str
    :param colors: A list of values to apply to the spotlight color
    :type: lst
    :param intensity: An intensity value
    :type: float
    :param cone_angle: The cone angle in degrees
    :type: float
    """
    # Checks if spotlight_node exists
    if spotlight_node:
        if cmds.objExists(spotlight_node):
            #Checks if other nodes exist
            if colors:
                update_light_color(spotlight_node, colors)
            if intensity:
                update_light_intensity(spotlight_node, intensity)
            if cone_angle:
                update_light_cone_angle(spotlight_node, cone_angle)
            return True
        else:
            cmds.warning('Spotlight does not exist')
            return None
    else:
        cmds.warning('No spotlight node selected')
        return None

def update_light_color(spotlight_node=None, color_values=None):
    """
    Changes the spotlight color.
    :param spotlight_node: Name of the spotlight node
    :type: str
    :param color_values: A list of values to apply to the spotlight color
    :type: list
    """
    #Checks if both nodes exist
    if spotlight_node and color_values:
        cmds.spotLight(spotlight_node, rgb = color_values, edit = True)
        return None
    else:
        cmds.warning('The spotlight node or color value does not exist')
        return None

def update_light_intensity(spotlight_node=None, intensity_value = None):
    """
    Changes the spotlight intensity.
    :param spotlight_node: Name of the spotlight node
    :type: str
    :param intensity_value: An intensity value of a spotlight
    :type: float
    """
    # Checks if both nodes exist
    if spotlight_node and intensity_value:
        cmds.spotLight(spotlight_node, intensity = intensity_value, edit = True)
        return True
    else:
        cmds.warning('The spotlight node or intensity value does not exist')
        return None

def update_light_cone_angle(spotlight_node=None, cone_angle = None):
    """
    Changes the spotlight's cone angle.
    :param spotlight_node: Name of the spotlight node
    :type: str
    :param cone_angle: A cone angle value of a spotlight
    :type: float
    """
    # Checks if both nodes exist
    if spotlight_node and cone_angle:
        cmds.spotLight(spotlight_node, coneAngle = cone_angle, edit = True)
        return True
    else:
        cmds.warning('The spotlight node or the cone angle does not exist')
        return None

def apply_transformations(trans_node=None, translation=None, rotation=None):
    """
    this function translates and rotates transform nodes.

    :param trans_node: Name of the translation node
    :type: str

    :param translation: A list of translation values
    :type: list of floats

    :param: a list of rotation values
    :type: list of floats

    :return: Successful operation
    """

    #check the arguments
    if not all ([trans_node, translation, rotation]):
        cmds.warning('A transform node, translation values, and rotation values are required.')
        return None

    #check that trans_node exists
    if not cmds.objExists(trans_node):
        cmds.warning('Translation Node does not exist')

    #apply translation and rotation, TEST, clean up
    cmds.xform(trans_node, translation=translation, rotation=rotation, relative = True)
    return True

def read_light_xml(file_path=None):
    """
    This function reads the XML file puts the contents into a dictionary.  The dictionary
    passed in is expected to look something like this:
    <lights>
        <maya_lights>
            <someLight01>
                <color value="1.0,0.0,0.0"/>
                <cone_angle value="40.0"/>
                <intensity value="3.0"/>
                <translation value="-2.0,1.0,0.0"/>
                <rotation value="0.0,0.0,0.0"/>
            </someLight01>
        <maya_lights>
    <lights>
    for example:
        dict['maya_lights]['someLight'][color] = '1.0,0.0,0.0'

    :param file_path: The full path on disk to the file.
    :type: str

    :return: A dictionary with the translation information.
    :type: dict
    """
    # Check the arguments.
    if not file_path:
        print('You must supply a file path for the file.')
        return None

    #check file path.
    if not os.path.isfile(file_path):
        cmds.warning('the given path does not point to a valid file.')
        return None

    # Read in the XML data.
    auto_dict = Autovivification()
    xml_fh = et.parse(file_path)
    root = xml_fh.getroot()
    for group_elem in root:
        group_name = group_elem.tag
        for light_elem in group_elem:
            light_name = light_elem.tag
            for attr_elem in light_elem:
                attr_name = attr_elem.tag
                attr_value = attr_elem.attrib.get('value')
                auto_dict[group_name][light_name][attr_name] = attr_value
    return auto_dict

# ----------------------------------------------------------------------------------------#
# ----------------------------------------------------------------------------- CLASSES --#

class Autovivification(dict):
    """
    This is a Python implementation of PERL's autovivification technique.
    """
    def __getitem__(self, item):
        try:
            return dict.__getitem__(self, item)
        except KeyError:
                value = self[item] = type(self)()
                return value