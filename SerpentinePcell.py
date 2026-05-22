# $autorun
# $show-in-menu

# Enter your Python code here

import pya
import math

"""
This Code implements a sharp serpentine PCell 

It will generate a path starting from 0,0 and produce a Snek this
way:

    +->+  +->    ^ 
    ^  |  ^      |
    |  |  |      |
    |  |  |      | s
    |  |  |      |
    |  |  |      |
    |  V  |      |
 +->+  +->+      V

    <-> u

The parameters are:
- l: the layer to use
- w: the width of the path
- n: the number of vertical paths
- u: see drawing above
- s: see drawing above

NOTE: using negative angles makes the Snek turn the other way

"""

class SharpSnek(pya.PCellDeclarationHelper):
  """
  The PCell declaration for the Snek
  """

  def __init__(self):

    # Important: initialize the super class
    super(SharpSnek, self).__init__()

    # declare the parameters
    self.param("l", self.TypeLayer, "Layer", default = pya.LayerInfo(1, 0))
    self.param("n", self.TypeInt, "Number of points per full turn", default = 5)
    self.param("w", self.TypeDouble, "The width", default = 1.0)
    self.param("u", self.TypeDouble, "One turn's pitch", default = 2.0)
    self.param("s", self.TypeDouble, "The turn's length", default = 10.0)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "SharpSnek(L=%s,S=%.12g,U=%.12g)" % (str(self.l), self.s, self.u)

  def produce_impl(self):

    # This is the main part of the implementation: create the layout

    # compute the Snek: generate a list of spine points for the path and then 
    # create the path

    pts = []

    x = 0.0
    y = 0.0

    for i in range(0, self.n):
      pts.append(pya.DPoint(x, y))
      x += self.u
      pts.append(pya.DPoint(x, y))
      if (i % 2) == 0:
        y += self.s
      else:
        y -= self.s
      pts.append(pya.DPoint(x, y))

    # One last point to move to the end location
    x += self.u
    pts.append(pya.DPoint(x, y))

    # create the shape
    self.cell.shapes(self.l_layer).insert(pya.DPath(pts, self.w))

"""
This Code implements a wavy serpentine PCell 
The parameters are:
- l: the layer to use
- w: the width of the path
- n: the number of vertical paths
- u: see drawing above
- s: see drawing above
"""

class WavySnek(pya.PCellDeclarationHelper):
  """
  The PCell declaration for the Snek
  """

  def __init__(self):

    # Important: initialize the super class
    super(WavySnek, self).__init__()

    # declare the parameters
    self.param("l", self.TypeLayer, "Layer", default = pya.LayerInfo(1, 0))
    self.param("n", self.TypeInt, "Number of points per full turn", default = 10)
    self.param("w", self.TypeDouble, "Width", default = 1.0)
    self.param("r", self.TypeDouble, "Arc radius", default = 2.0)
    self.param("theta", self.TypeDouble, "Arc angle (degrees)", default = 180)
    self.param("d", self.TypeDouble, "Distance between arcs", default = 10.0)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "WavySnek(L=%s,R=%.12g,Th=%.12g,D=%.12g)" % (str(self.l), self.r, self.theta, self.d)

  def get_angle(self, ax, ay, bx, by, cx, cy):
    ang = math.degrees(math.atan2(ay-by, ax-bx) - math.atan2(cy-by, cx-bx))
    print("Input angle: {}, Output angle: {}".format(self.theta, ang))
    return ang + 360 if ang < 0 else ang

  def produce_impl(self):
    print("WavySnek(L={},R={},Th={},D={})" .format(str(self.l), self.r, self.theta, self.d))
    pts = []
    x = 0.0
    y = 0.0
    pts.append(pya.DPoint(x, y)) 
    for i in range(0, self.n): # i = turn number
    
      # Check if segment number is even/odd to determine up/down
      ##### Create segment pointing down
      if (i % 2) == 0:
        # Construct arc from initial point x,y
        # 1. Identify center of arc and angle reference to horizontal
        rx = x + self.r*math.sin(math.radians(180-self.theta/2)) # Identify center of circle
        if self.theta > 180:
          ry = y + math.sqrt(self.r**2 - (rx-x)**2)
        else:
          ry = y - math.sqrt(self.r**2 - (rx-x)**2)
        
        # 2. Construct arc - Find initial angle
        print("Center point = {},{}" .format(rx, ry))
        angleinput = self.get_angle(x, y, rx, ry, rx+1, ry)
        print("Horizontal angle = {}" .format(angleinput))
        angleinput = int(angleinput)
        angletheta = int(self.theta)
        # 2. Construct arc - Sweep from starting angle to final angle
        for angle in range(angleinput, angleinput - angletheta - 1, -1):
          x = rx + self.r * math.cos(math.radians(angle))
          y = ry + self.r * math.sin(math.radians(angle))
          # print("Angle: {}, X: {}, Y: {}".format(angle, x, y))
          pts.append(pya.DPoint(x,y))
          
        # 3. Calculate approx slope of tangent and place next point
        if self.theta >= 177 and self.theta <= 183:
          y = y - self.d
        else:
          xdiff = x - (rx + self.r * math.cos(math.radians(angleinput - angletheta+5)))
          ydiff = y - (ry + self.r * math.sin(math.radians(angleinput - angletheta+5)))
          hypotenuse = math.sqrt(xdiff**2+ydiff**2)
          scalefactor = self.d/hypotenuse
          x = x + scalefactor * xdiff
          y = y + scalefactor * ydiff
        pts.append(pya.DPoint(x,y))
        
      ##### Create segment going up
      else:
        rx = x + self.r*math.sin(math.radians(180-self.theta/2)) # Identify center of circle
        if self.theta > 180:
          ry = y - math.sqrt(self.r**2 - (rx-x)**2)
        else:
          ry = y + math.sqrt(self.r**2 - (rx-x)**2)
        
        # 2. Construct arc - Find initial angle
        print("Center point = {},{}" .format(rx, ry))
        angleinput = self.get_angle(x, y, rx, ry, rx+1, ry)
        print("Horizontal angle = {}" .format(angleinput))
        angleinput = int(angleinput)
        angletheta = int(self.theta)
        # 2. Construct arc - Sweep from starting angle to final angle
        for angle in range(angleinput+1, angleinput + angletheta + 1, 1):
          x = rx + self.r * math.cos(math.radians(angle))
          y = ry + self.r * math.sin(math.radians(angle))
          # print("Angle: {}, X: {}, Y: {}".format(angle, x, y))
          pts.append(pya.DPoint(x,y))
          
        # 3. Calculate approx slope of tangent and place next point
        if self.theta >= 177 and self.theta <= 183:
          y = y + self.d
        else:
          xdiff = x - (rx + self.r * math.cos(math.radians(angleinput + angletheta+5)))
          ydiff = y - (ry + self.r * math.sin(math.radians(angleinput + angletheta+5)))
          hypotenuse = math.sqrt(xdiff**2+ydiff**2)
          scalefactor = -self.d/hypotenuse
          x = x + scalefactor * xdiff
          y = y + scalefactor * ydiff
        pts.append(pya.DPoint(x,y))

    # create the shape
    self.cell.shapes(self.l_layer).insert(pya.DPath(pts, self.w))

class SnekLib(pya.Library):
  """
  The library where we will put the PCell into 
  """

  def __init__(self):

    # Set the description
    self.description = "Serpentine PCell Library"

    # Create the PCell declarations
    self.layout().register_pcell("SharpSnek", SharpSnek())
    self.layout().register_pcell("WavySnek", WavySnek())

    # Register us with the name "SnekLib".
    self.register("SnekLib")


# Instantiate and register the library
SnekLib()