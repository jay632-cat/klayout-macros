# $autorun
# $show-in-menu

# Enter your Python code here

import pya
import math

"""
Generates a VFET for a global back-gate structure
"""
    
class VFET(pya.PCellDeclarationHelper):
  def __init__(self):

    # Important: initialize the super class
    super(VFET, self).__init__()

    # declare the parameters
    self.param("l0", self.TypeLayer, "DRIE Layer", default = pya.LayerInfo(1, 0))
    self.param("l90", self.TypeLayer, "DRIE Layer", default = pya.LayerInfo(91, 0))
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Etch Layer", default = pya.LayerInfo(12, 0))
    self.param("l3", self.TypeLayer, "Device Isolation Layer", default = pya.LayerInfo(12, 0))
    self.param("trenchh", self.TypeDouble, "Trench Height (um)", default = 2)
    self.param("trenchw", self.TypeDouble, "Trench Width (um)", default = 110)
    self.param("devw", self.TypeDouble, "Device Width (um)", default = 100)
    self.param("padd", self.TypeDouble, "Trench-to-Pad Distance (um)", default = 5)
    self.param("isow", self.TypeDouble, "Isolation Etch Width (um)", default = 25)
    self.param("gateiso", self.TypeDouble, "Add Gate Pad/Isolation Trench?", default = 1)
    self.param("contactiso", self.TypeDouble, "Add Contact Isolation Trench?", default = 1)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "VFET(Trench=%.12g,DevW=%.12g,GateIso=%.12g,ContactIso=%.12g)" % (self.trenchh, self.devw, self.gateiso, self.contactiso)
  
  def produce_impl(self):
    self.cell.shapes(self.l0_layer).insert(pya.DBox(-self.trenchw/2, -self.trenchh/2, self.trenchw/2, self.trenchh/2))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.trenchw/2, self.trenchh/2+self.padd, self.trenchw/2, self.trenchh/2+self.padd+100))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.trenchw/2, -self.trenchh/2-self.padd-100, self.trenchw/2, -self.trenchh/2-self.padd))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.devw/2, -self.trenchh/2-self.padd, self.devw/2, self.trenchh/2+self.padd))
    
    if self.contactiso:
      self.cell.shapes(self.l90_layer).insert(pya.DBox(-self.trenchw/2-5, self.trenchh/2+self.padd, self.trenchw/2+5, self.trenchh/2+self.padd+105))
      self.cell.shapes(self.l90_layer).insert(pya.DBox(-self.trenchw/2-5, -self.trenchh/2-self.padd-105, self.trenchw/2+5, -self.trenchh/2-self.padd))

    if self.gateiso:
      self.cell.shapes(self.l1_layer).insert(pya.DBox(-self.trenchw/2-110, -50, -self.trenchw/2-10, 50))
      pts = []
      pts.append(pya.DPoint(110, 150))
      pts.append(pya.DPoint(110, -150))
      pts.append(pya.DPoint(-200, -150))
      pts.append(pya.DPoint(-200, 150))
      pts.append(pya.DPoint(120, 150))
      self.cell.shapes(self.l90_layer).insert(pya.DPath(pts, 20))

class VFET2(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(VFET2, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(1, 0))
    self.param("l2", self.TypeLayer, "Contact Pad Layer", default = pya.LayerInfo(2, 0))
    self.param("l3", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(3, 0))
    self.param("l4", self.TypeLayer, "Channel Etch Layer", default = pya.LayerInfo(4, 0))
    self.param("l5", self.TypeLayer, "Channel Layer", default = pya.LayerInfo(5, 0))
    self.param("l6", self.TypeLayer, "Pad Etch Layer", default = pya.LayerInfo(6, 0))
    self.param("gatepadsz", self.TypeDouble, "Gate Pad Size", default = 150)
    self.param("Lch", self.TypeDouble, "Planar Distance Between Contacts", default = 1)
    self.param("Lc", self.TypeDouble, "Contact Length", default = 3)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "VFET2, Lch = %.12g um" % (self.Lch)
  
  def produce_impl(self):
    boxedge = 100
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-boxedge, -boxedge, boxedge, boxedge))
    # Alignment marks
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-150,-150, -130, -130))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(130,130,150,150))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-150,130,-130,150))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(130,-150,150,-130))
    # Gate pad
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-self.gatepadsz/2, -self.gatepadsz/2, self.gatepadsz/2, self.gatepadsz/2))
    # Device structure
    # Channel
    channel = pya.DBox(boxedge-5, -1, boxedge+5, 1)
    self.cell.shapes(self.l5_layer).insert(channel)
    etchregion = pya.DBox(boxedge-10, -5-85-5, boxedge+15, 75)
    etchregion2 = pya.DBox(boxedge+15, -5-85-5, boxedge+90, 75)
    etchregion = pya.DPolygon(etchregion)
    etchregion.insert_hole(channel)
    self.cell.shapes(self.l4_layer).insert(etchregion)
    self.cell.shapes(self.l4_layer).insert(etchregion2)
    # Contacts
    bias = 0.1
    incontact = pya.DBox(boxedge-4, -10, boxedge-self.Lch/2, 10)
    self.cell.shapes(self.l3_layer).insert(incontact)
    outcontact = pya.DBox(boxedge+self.Lch/2, -5, boxedge+10,5)
    self.cell.shapes(self.l3_layer).insert(outcontact)
    # Pads/leads
    outpad = pya.DBox(boxedge+7,-5, boxedge+82,70)
    self.cell.shapes(self.l2_layer).insert(outpad)
    pts = []
    pts.append(pya.DPoint(boxedge-self.Lch/2, -7))
    pts.append(pya.DPoint(boxedge-4, -7))
    pts.append(pya.DPoint(boxedge-4, -10))
    pts.append(pya.DPoint(boxedge-4+20*math.cos(math.radians(45)), -10-20*math.sin(math.radians(45))))
    pts.append(pya.DPoint(boxedge-4+20*math.cos(math.radians(45)), -10-20*math.sin(math.radians(45))+5))
    inpadlead = pya.DPolygon(pts)
    # inpadlead2 = pya.DBox(boxedge+7,-5, boxedge+82,70)
    self.cell.shapes(self.l2_layer).insert(inpadlead)
    inpad = pya.DBox(boxedge+7,-5-85, boxedge+82,70-85)
    self.cell.shapes(self.l2_layer).insert(inpad)
    
    # Rotate device to other sidewalls
    rotate90 = pya.DTrans(1,False, 0,0) # Rotate 90deg CCW about origin, do not mirror, displacement 0,0
    self.cell.shapes(self.l5_layer).insert(rotate90*channel)
    self.cell.shapes(self.l4_layer).insert(rotate90*etchregion)
    self.cell.shapes(self.l4_layer).insert(rotate90*etchregion2)
    self.cell.shapes(self.l3_layer).insert(rotate90*incontact)
    self.cell.shapes(self.l3_layer).insert(rotate90*outcontact)
    self.cell.shapes(self.l2_layer).insert(rotate90*outpad)
    self.cell.shapes(self.l2_layer).insert(rotate90*inpadlead)
    self.cell.shapes(self.l2_layer).insert(rotate90*inpad)
    # Rotate -90deg
    rotate90 = pya.DTrans(-1,False, 0,0) # Rotate 90deg CCW about origin, do not mirror, displacement 0,0
    self.cell.shapes(self.l5_layer).insert(rotate90*channel)
    self.cell.shapes(self.l4_layer).insert(rotate90*etchregion)
    self.cell.shapes(self.l4_layer).insert(rotate90*etchregion2)
    self.cell.shapes(self.l3_layer).insert(rotate90*incontact)
    self.cell.shapes(self.l3_layer).insert(rotate90*outcontact)
    self.cell.shapes(self.l2_layer).insert(rotate90*outpad)
    self.cell.shapes(self.l2_layer).insert(rotate90*inpadlead)
    self.cell.shapes(self.l2_layer).insert(rotate90*inpad)
    # Rotate 180 deg
    rotate90 = pya.DTrans(2,False, 0,0) # Rotate 90deg CCW about origin, do not mirror, displacement 0,0
    self.cell.shapes(self.l5_layer).insert(rotate90*channel)
    self.cell.shapes(self.l4_layer).insert(rotate90*etchregion)
    self.cell.shapes(self.l4_layer).insert(rotate90*etchregion2)
    self.cell.shapes(self.l3_layer).insert(rotate90*incontact)
    self.cell.shapes(self.l3_layer).insert(rotate90*outcontact)
    self.cell.shapes(self.l2_layer).insert(rotate90*outpad)
    self.cell.shapes(self.l2_layer).insert(rotate90*inpadlead)
    self.cell.shapes(self.l2_layer).insert(rotate90*inpad)

class VFET3(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(VFET3, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(1, 0))
    self.param("l2", self.TypeLayer, "Contact Pad Layer", default = pya.LayerInfo(2, 0))
    self.param("l3", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(3, 0))
    self.param("l4", self.TypeLayer, "Channel Etch Layer", default = pya.LayerInfo(4, 0))
    self.param("l5", self.TypeLayer, "Channel Layer", default = pya.LayerInfo(5, 0))
    self.param("l6", self.TypeLayer, "Gate Pad 1 Etch Layer", default = pya.LayerInfo(6, 0))
    self.param("l7", self.TypeLayer, "Contact Pad Etch Layer", default = pya.LayerInfo(7, 0))
    self.param("l8", self.TypeLayer, "Gate Pad 2 Etch Layer", default = pya.LayerInfo(8, 0))
    self.param("l9", self.TypeLayer, "Gate Pad 3 Etch Layer", default = pya.LayerInfo(9, 0))
    self.param("l10", self.TypeLayer, "Gate Pad 4 Etch Layer", default = pya.LayerInfo(10, 0))
    self.param("l11", self.TypeLayer, "Gate Pad 5 Etch Layer", default = pya.LayerInfo(11, 0))
    self.param("l101", self.TypeLayer, "Top Gate Layer", default = pya.LayerInfo(101, 0))
    self.param("l102", self.TypeLayer, "Top Gate Pad Layer", default = pya.LayerInfo(102, 0))
    self.param("gatepadsz", self.TypeDouble, "Gate Pad Size", default = 150)
    self.param("Lch", self.TypeDouble, "Planar Distance Between Contacts", default = 1)
    self.param("Lc", self.TypeDouble, "Contact Length", default = 3)
    self.param("bias", self.TypeDouble, "Contact Bias (nm)", default = 0)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "VFET3, Lch = %.12g um" % (self.Lch)
  
  def produce_impl(self):
    boxedge = 150
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-boxedge, -boxedge, boxedge, boxedge))
    # Alignment marks
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-210,-210, -190, -190))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(190,190,210,210))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-210,190,-190,210))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(190,-210,210,-190))
    # Gate pad
    gatepad = pya.DBox(-self.gatepadsz/2, -self.gatepadsz/2, self.gatepadsz/2, self.gatepadsz/2)
    self.cell.shapes(self.l6_layer).insert(gatepad)
    self.cell.shapes(self.l102_layer).insert(gatepad)
    self.cell.shapes(self.l8_layer).insert(pya.DTrans(0,False,boxedge-self.gatepadsz/2-5, boxedge-self.gatepadsz/2-5)*gatepad)
    self.cell.shapes(self.l102_layer).insert(pya.DTrans(0,False,boxedge-self.gatepadsz/2-5, boxedge-self.gatepadsz/2-5)*gatepad)
    self.cell.shapes(self.l9_layer).insert(pya.DTrans(0,False,boxedge-self.gatepadsz/2-5, -boxedge+self.gatepadsz/2+5)*gatepad)
    self.cell.shapes(self.l102_layer).insert(pya.DTrans(0,False,boxedge-self.gatepadsz/2-5, -boxedge+self.gatepadsz/2+5)*gatepad)
    self.cell.shapes(self.l10_layer).insert(pya.DTrans(0,False,-boxedge+self.gatepadsz/2+5, boxedge-self.gatepadsz/2-5)*gatepad)
    self.cell.shapes(self.l102_layer).insert(pya.DTrans(0,False,-boxedge+self.gatepadsz/2+5, boxedge-self.gatepadsz/2-5)*gatepad)
    self.cell.shapes(self.l11_layer).insert(pya.DTrans(0,False,-boxedge+self.gatepadsz/2+5, -boxedge+self.gatepadsz/2+5)*gatepad)
    self.cell.shapes(self.l102_layer).insert(pya.DTrans(0,False,-boxedge+self.gatepadsz/2+5, -boxedge+self.gatepadsz/2+5)*gatepad)

    # Device structure
    # Channel
    channel = pya.DBox(boxedge-5, -1, boxedge+5, 1)
    self.cell.shapes(self.l5_layer).insert(channel)
    pts=[]
    pts.append(pya.DPoint(boxedge-90, -45))
    pts.append(pya.DPoint(boxedge-90, 45))
    pts.append(pya.DPoint(boxedge+4, 45))
    pts.append(pya.DPoint(boxedge+4, 80))
    pts.append(pya.DPoint(boxedge+90, 80))
    pts.append(pya.DPoint(boxedge+90, -95))
    pts.append(pya.DPoint(boxedge+4, -95))
    pts.append(pya.DPoint(boxedge+4, -45))
    etchregion = pya.DPolygon(pts)
    etchregion.insert_hole(channel)
    self.cell.shapes(self.l4_layer).insert(etchregion)
    
    # Contacts
    # incontact = pya.DBox(boxedge-4, -10, boxedge-self.Lch/2, 10)
    incontact = pya.DBox(boxedge-10, -5, boxedge-self.Lch/2-self.bias,5)
    self.cell.shapes(self.l3_layer).insert(incontact)
    outcontact = pya.DBox(boxedge+self.Lch/2-self.bias, -5, boxedge+10,5)
    self.cell.shapes(self.l3_layer).insert(outcontact)
    # Pads/leads
    outpad = pya.DBox(boxedge+7,-10, boxedge+87,75)
    self.cell.shapes(self.l2_layer).insert(outpad)
    outpadetch = pya.DBox(boxedge+12,-5, boxedge+82,70)
    self.cell.shapes(self.l7_layer).insert(outpadetch)
    inpad = pya.DBox(boxedge-87,-42.5, boxedge-7,42.5)
    self.cell.shapes(self.l2_layer).insert(inpad)
    inpadetch = pya.DBox(boxedge-82,-37.5, boxedge-12,37.5)
    self.cell.shapes(self.l7_layer).insert(inpadetch)
    # Top gate
    pts = []
    pts.append(pya.DPoint(boxedge, 10))
    pts.append(pya.DPoint(boxedge,-10))
    pts.append(pya.DPoint(boxedge+10, -20))
    topgate = pya.DPath(pts, 5)
    self.cell.shapes(self.l101_layer).insert(topgate)
    pts2 = pts
    pts2[0] = pya.DPoint(boxedge, 8)
    topgateline = pya.DPath(pts2, 3)
    self.cell.shapes(self.l102_layer).insert(topgateline)
    topgatepad = pya.DBox(boxedge+7,-90, boxedge+87,-15)
    self.cell.shapes(self.l101_layer).insert(topgatepad)
    self.cell.shapes(self.l102_layer).insert(topgatepad)
    
    # Rotate device to other sidewalls
    self.rotate_4x(channel, self.l5_layer)
    self.rotate_4x(etchregion, self.l4_layer)
    self.rotate_4x(incontact, self.l3_layer)
    self.rotate_4x(outcontact, self.l3_layer)
    self.rotate_4x(outpad, self.l2_layer)
    self.rotate_4x(inpad, self.l2_layer)
    self.rotate_4x(outpadetch, self.l7_layer)
    self.rotate_4x(inpadetch, self.l7_layer)
    self.rotate_4x(topgate, self.l101_layer)
    self.rotate_4x(topgatepad, self.l101_layer)
    self.rotate_4x(topgatepad, self.l102_layer)
    self.rotate_4x(topgateline, self.l102_layer)
  
  def rotate_4x(self,obj, layer):
    rotate90 = pya.DTrans(2,False, 0,0)
    self.cell.shapes(layer).insert(rotate90*obj)
    rotate90 = pya.DTrans(1,False, 0,0)
    self.cell.shapes(layer).insert(rotate90*obj)
    rotate90 = pya.DTrans(-1,False, 0,0)
    self.cell.shapes(layer).insert(rotate90*obj)
    
class VFETLib(pya.Library):
  """
  The library where we will put the PCell into 
  """

  def __init__(self):

    # Set the description
    self.description = "Vertical FET Structure Library"

    # Create the PCell declarations
    self.layout().register_pcell("VFET", VFET())
    self.layout().register_pcell("VFET2", VFET2())
    self.layout().register_pcell("VFET3", VFET3())

    # Register us
    self.register("VFETLib")


# Instantiate and register the library
VFETLib()