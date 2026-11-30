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
import maya.cmds as cmds

# Imports That You Wrote

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#

def affect_light(spotlight = None, colors = None, intensity = None,
                 cone_angle = None):
    """
    This function checks the variables passed in and then passes them to future function if
    variables are relevant

    :param spotlight: The name of the spotlight node being passed in
    :type spotlight: str
    :param colors: The values of the color attribute for the spotlight node
    :type colors: list
    :param intensity: The intensity value of the spotlight node
    :type intensity: float
    :param cone_angle: The cone angle value of the spotlight node
    :type cone_angle: float
    :return: True
    """

    #checks to verify that the name of a spotlight node was passed in
    if not spotlight:
        cmds.warning('you must provide a name.')
        return None

    # checks to verify that the spotlight object exists in the scene
    if not cmds.objExists(spotlight):
        cmds.warning('Spotlight does not exist in scene.')
        return None

    # checks to verify that color values were passed in, then passes them to update_light_color
    if colors is not None:
        update_light_color(spotlight, colors)

    # checks to verify that an intensity value was passed in, then passes it to update_light_intensity
    if intensity is not None:
        update_light_intensity(spotlight, intensity)

    # checks to verify that a cone angle value was passed in, then passes it to update_light_cone_angle
    if cone_angle is not None:
        update_light_cone_angle(spotlight, cone_angle)

    return True

def update_light_color(spotlight= None, colors = None):
    """
    This function checks the variables passed in, then uses the values of the variables to
    edit a spotlight node's rgb values.
    :param spotlight: The name of the spotlight node being passed in
    :type spotlight: str
    :param colors: The values of the color attributes for the spotlight node
    :type colors: list
    :return: True
    """

    #checks to verify the function was passed the spotlight value from affect_light
    if not spotlight:
        cmds.warning('The function is missing the spotlight argument.')
        return None

    #checks to verify the function was passed the color value from affect_light
    if not colors:
        cmds.warning('The function is missing the colors argument.')
        return None

    #gets the value from the color argument and uses an index to update the RGB values of the spotlight
    cmds.setAttr(f"{spotlight}.colorR", colors[0])
    cmds.setAttr(f"{spotlight}.colorG", colors[1])
    cmds.setAttr(f"{spotlight}.colorB", colors[2])
    return True

def update_light_intensity(spotlight = None, intensity = None):
    """
    This function checks the variables passed in, then uses the values of the variables to
    edit a spotlight node's intensity value.
    :param spotlight: The name of the spotlight node being passed in
    :type spotlight: str
    :param intensity: The intensity value of the spotlight node
    :type intensity: float
    :return:
    """

    #checks to verify the function was passed the spotlight value from affect_light
    if not spotlight:
        cmds.warning('The function is missing the spotlight argument.')
        return None

    #checks to verify the function was passed the intensity value from affect_light
    if not intensity:
        cmds.warning('The function is missing the intensity argument.')
        return None

    #changes the spotlight's intensity value based on the values passed in.
    cmds.setAttr(f"{spotlight}.intensity", intensity)
    return True

def update_light_cone_angle(spotlight, cone_angle = None):
    """
    This function checks the variables passed in, then uses the values of the variables to
    edit a spotlight node's cone angle value.
    :param spotlight: The name of the spotlight node being passed in
    :type spotlight: str
    :param cone_angle: The cone angle value of the spotlight node
    :type cone_angle: float
    :return: True
    """

    #checks to verify the function was passed the spotlight value from affect_light
    if not spotlight:
        cmds.warning('The function is missing the spotlight argument.')
        return None

    #check to verify the function was passed the cone_angle value from affect_light
    if not cone_angle:
        cmds.warning('The function is missing the cone angle argument.')
        return None

    #changes the spotlight's cone angle based on the values passed in.
    cmds.setAttr(f"{spotlight}.coneAngle", cone_angle)
    return True

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- CLASSES --#

