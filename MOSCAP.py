# $autorun
# $show-in-menu
import pya
import math 

class RoundCap(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(RoundCap, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(12, 0))
    self.param("l3", self.TypeLayer, "Channel Etch Layer", default = pya.LayerInfo(13, 0))
    self.param("l4", self.TypeLayer, "Channel Layer", default = pya.LayerInfo(14, 0))
    self.param("l5", self.TypeLayer, "Pad Window", default = pya.LayerInfo(16, 0))
    self.param("l6", self.TypeLayer, "Pad Window", default = pya.LayerInfo(16, 0))
    self.param("radius", self.TypeDouble, "Circle Radius", default = 50)
    self.param("channel", self.TypeDouble, "Include Channel?", default = 1)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "Round MOSCap"
  
  def produce_impl(self):
    basicLib = pya.Library.library_by_name("Basic")
    cirPath = basicLib.layout().pcell_declaration("CIRCLE")
    
    # Define gate region
    params = {"layer":self.l1, "npoints":128, "actual_radius":self.radius+5}
    pcell = self.layout.add_pcell_variant(basicLib, cirPath.id(), params)
    self.cell.insert(pya.CellInstArray(pcell, pya.DTrans(pya.DVector(0, 0))))
    
    padCenter = self.radius+5 + 10+50
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-50,padCenter-50, 50, padCenter+50))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-45,padCenter-45, 45, padCenter+45))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-self.radius/4,self.radius-self.radius/4, self.radius/4, padCenter-50))
    
    # Define contacts/pads
    params = {"layer":self.l2, "npoints":128, "actual_radius":self.radius}
    pcell = self.layout.add_pcell_variant(basicLib, cirPath.id(), params)
    self.cell.insert(pya.CellInstArray(pcell, pya.DTrans(pya.DVector(0, 0))))
    
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-50,-padCenter-50, 50, -padCenter+50))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-45,-padCenter-45, 45, -padCenter+45))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.radius/4,-padCenter+50, self.radius/4, -self.radius+self.radius/4))
    
    # Define channel region
    if self.channel > 0: 
      params = {"layer":self.l4, "npoints":128, "actual_radius":self.radius+2.5}
      pcell = self.layout.add_pcell_variant(basicLib, cirPath.id(), params)
      self.cell.insert(pya.CellInstArray(pcell, pya.DTrans(pya.DVector(0, 0))))

class DonutCap(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(DonutCap, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(12, 0))
    self.param("l3", self.TypeLayer, "Channel Etch Layer", default = pya.LayerInfo(13, 0))
    self.param("l4", self.TypeLayer, "Channel Layer", default = pya.LayerInfo(14, 0))
    self.param("l6", self.TypeLayer, "Pad Window", default = pya.LayerInfo(16, 0))
    self.param("rOuter", self.TypeDouble, "Contact Outer Radius", default = 50)
    self.param("rWidth", self.TypeDouble, "Contact Width", default = 5)
    self.param("gapWidth", self.TypeDouble, "Gap Width", default = 5)
    self.param("nRings", self.TypeDouble, "Number of Rings", default = 2)
    self.param("channel", self.TypeDouble, "Include Channel?", default = 1)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "Donut MOSCap"
  
  def produce_impl(self):
    rInner = self.rOuter - self.rWidth
    basicLib = pya.Library.library_by_name("Basic")
    cirPath = basicLib.layout().pcell_declaration("CIRCLE")
    donutPath = basicLib.layout().pcell_declaration("DONUT")
    leadwidth = math.sqrt(self.rWidth*self.rWidth+2*self.rWidth*rInner)
    
    # Define gate region
    params = {"layer":self.l1, "npoints":128, "actual_radius":rInner+self.rWidth+5}
    pcell = self.layout.add_pcell_variant(basicLib, cirPath.id(), params)
    self.cell.insert(pya.CellInstArray(pcell, pya.DTrans(pya.DVector(0, 0))))
    
    padCenter = rInner+self.rWidth+5 + 10+50
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-50,padCenter-50, 50, padCenter+50))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-45,padCenter-45, 45, padCenter+45))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-leadwidth,self.rOuter, leadwidth, padCenter-50))
    
    # Define contacts/pads
    for i in range(0, int(self.nRings)):
      params = {"layer":self.l2, "npoints":128, "actual_radius1":self.rOuter-i*(self.rWidth+self.gapWidth)-self.rWidth, "actual_radius2":self.rOuter-i*(self.rWidth+self.gapWidth)}
      pcell = self.layout.add_pcell_variant(basicLib, donutPath.id(), params)
      self.cell.insert(pya.CellInstArray(pcell, pya.DTrans(pya.DVector(0, 0))))
    
    innercircle = self.rOuter-(self.nRings-1)*(self.rWidth+self.gapWidth)-self.rWidth
    shortwidth = math.sqrt(self.rWidth*self.rWidth+2*self.rWidth*innercircle)/4
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-shortwidth,-rInner, shortwidth, -innercircle))
    
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-50,-padCenter-50, 50, -padCenter+50))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-45,-padCenter-45, 45, -padCenter+45))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-leadwidth,-padCenter+50, leadwidth, -rInner))
    
    # Define channel region
    if self.channel > 0:
      params = {"layer":self.l4, "npoints":128, "actual_radius":rInner+self.rWidth/2}
      pcell = self.layout.add_pcell_variant(basicLib, cirPath.id(), params)
      self.cell.insert(pya.CellInstArray(pcell, pya.DTrans(pya.DVector(0, 0))))
  
class FingerCap(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(FingerCap, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(12, 0))
    self.param("l3", self.TypeLayer, "Channel Etch Layer", default = pya.LayerInfo(13, 0))
    self.param("l4", self.TypeLayer, "Channel Layer", default = pya.LayerInfo(14, 0))
    self.param("l6", self.TypeLayer, "Pad 1 Window", default = pya.LayerInfo(16, 0))
    self.param("l7", self.TypeLayer, "Pad 2 Window", default = pya.LayerInfo(17, 0))
    self.param("lineWidth", self.TypeDouble, "Contact Width", default = 5)
    self.param("lineLength", self.TypeDouble, "Contact Length", default = 100)
    self.param("gapWidth", self.TypeDouble, "Gap Width", default = 5)
    self.param("nLines", self.TypeDouble, "Number of Lines", default = 2)
    self.param("channel", self.TypeDouble, "Include Channel?", default = 1)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "Finger MOSCap"
  
  def produce_impl(self):
    maxwidth = (self.gapWidth+self.lineWidth)*(self.nLines-1)
    topY = maxwidth/2
    
    # Define gate region
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-self.lineLength/2-5,topY-maxwidth-self.lineWidth, self.lineLength/2+10, topY+self.lineWidth))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(self.lineLength/2+10,-50, self.lineLength/2+110, 50))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(self.lineLength/2+15,-45, self.lineLength/2+105, 45))
        
    # Define contacts/pads
    for i in range(0, int(self.nLines)):
      ycenter = topY-i*(self.gapWidth+self.lineWidth)
      self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.lineLength/2-10,ycenter-self.lineWidth/2, self.lineLength/2, ycenter+self.lineWidth/2))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.lineLength/2-10,-50, -self.lineLength/2-110, 50))    
    self.cell.shapes(self.l7_layer).insert(pya.DBox(-self.lineLength/2-15,-45, -self.lineLength/2-105, 45))
    
    # Define channel region
    if self.channel > 0:
      self.cell.shapes(self.l4_layer).insert(pya.DBox(-self.lineLength/2,topY-maxwidth, self.lineLength/2, topY))
 
class CrossFingerCap(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(CrossFingerCap, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(12, 0))
    self.param("l3", self.TypeLayer, "Channel Etch Layer", default = pya.LayerInfo(13, 0))
    self.param("l4", self.TypeLayer, "Channel Layer", default = pya.LayerInfo(14, 0))
    self.param("l6", self.TypeLayer, "Pad 1 Window", default = pya.LayerInfo(16, 0))
    self.param("l7", self.TypeLayer, "Pad 2 Window", default = pya.LayerInfo(17, 0))
    self.param("lineWidth", self.TypeDouble, "Contact Width", default = 5)
    self.param("lineLength", self.TypeDouble, "Contact Length", default = 100)
    self.param("gapWidth", self.TypeDouble, "Gap Width", default = 5)
    self.param("nLines", self.TypeDouble, "Number of Lines", default = 2)
    self.param("topWidth", self.TypeDouble, "Top Contact Width", default = 100)
    self.param("channel", self.TypeDouble, "Include Channel?", default = 1)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "Cross Finger MOSCap(W=%.12g,H=%.12g)" % (self.lineLength, self.lineWidth)
  
  def produce_impl(self):
    maxwidth = (self.gapWidth+self.lineWidth)*(self.nLines-1)
    topY = maxwidth/2
    
    # Define gate region 
    totalWidth = self.nLines*(self.lineWidth+self.gapWidth)+10
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-self.topWidth/2,-totalWidth/2,self.topWidth/2, totalWidth/2))
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-50,totalWidth/2, 50, totalWidth/2+100))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-45, totalWidth/2+5, 45, totalWidth/2+95))
    
    # Define contacts/pads
    for i in range(0, int(self.nLines)):
      ycenter = topY-i*(self.gapWidth+self.lineWidth)
      self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.lineLength/2-5,ycenter-self.lineWidth/2, self.lineLength/2+5, ycenter+self.lineWidth/2))
    self.cell.shapes(self.l2_layer).insert(pya.DBox(-self.lineLength/2-5,-50, -self.lineLength/2-110, 50))    
    self.cell.shapes(self.l7_layer).insert(pya.DBox(-self.lineLength/2-10,-45, -self.lineLength/2-105, 45))
    
    # Define channel region
    if self.channel > 0:
      self.cell.shapes(self.l4_layer).insert(pya.DBox(-self.lineLength/2,topY-maxwidth, self.lineLength/2, topY))

class CrossCap(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(CrossCap, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(12, 0))
    self.param("l6", self.TypeLayer, "Pad Window", default = pya.LayerInfo(16, 0))
    self.param("lineWidth", self.TypeDouble, "Contact Width", default = 5)
    self.param("lineLength", self.TypeDouble, "Contact Length", default = 100)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "Cross MOSCap"
  
  def produce_impl(self):
    maxwidth = self.lineWidth
    topY = maxwidth/2
    
    # Define gate region
    finger = pya.DBox(-self.lineLength/2-5,-topY, self.lineLength/2+10, topY)
    pad = pya.DBox(self.lineLength/2+10,-37.5, self.lineLength/2+95, 37.5)

    self.cell.shapes(self.l1_layer).insert(finger)
    self.cell.shapes(self.l1_layer).insert(pad)
    self.cell.shapes(self.l6_layer).insert(pya.DBox(self.lineLength/2+12.5,-35, self.lineLength/2+92.5, 35))
        
    # Define contacts/pads
    rotate90 = pya.DTrans(1,False, 0,0)
    self.cell.shapes(self.l2_layer).insert(rotate90*finger)
    self.cell.shapes(self.l2_layer).insert(rotate90*pad)

class TopCap(pya.PCellDeclarationHelper):

  def __init__(self):

    # Important: initialize the super class
    super(TopCap, self).__init__()

    # declare the parameters
    self.param("l1", self.TypeLayer, "Gate Layer", default = pya.LayerInfo(11, 0))
    self.param("l2", self.TypeLayer, "Contact Layer", default = pya.LayerInfo(12, 0))
    self.param("l6", self.TypeLayer, "Pad Window", default = pya.LayerInfo(16, 0))
    self.param("lineWidth", self.TypeDouble, "Contact Width", default = 200)
    self.param("lineLength", self.TypeDouble, "Contact Length", default = 100)

  def display_text_impl(self):
    # Provide a descriptive text for the cell
    return "Top MOSCap"
  
  def produce_impl(self):
    maxwidth = self.lineWidth
    topY = maxwidth/2
    
    # Define gate region
    self.cell.shapes(self.l1_layer).insert(pya.DBox(-self.lineWidth/2, -self.lineLength/2, self.lineWidth/2, self.lineLength/2))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-self.lineWidth/2+5, -self.lineLength/2+5, -5, self.lineLength/2-5))
        
    # Define contacts/pads
    self.cell.shapes(self.l2_layer).insert(pya.DBox(5, -self.lineLength/2+5, self.lineWidth/2-5, self.lineLength/2-5))
    self.cell.shapes(self.l6_layer).insert(pya.DBox(-self.lineWidth/2+5, -self.lineLength/2+5, -5, self.lineLength/2-5))
    
    
class MOSCAPs(pya.Library):

  def __init__(self):
  
    # TODO: change the description
    self.description = "MOSCap Structures"
    
    # register the PCell declarations
    # TODO: change the names
    self.layout().register_pcell("Round MOSCap", RoundCap())
    self.layout().register_pcell("Donut MOSCap", DonutCap())
    self.layout().register_pcell("Finger MOSCap", FingerCap())
    self.layout().register_pcell("Cross Finger MOSCap", CrossFingerCap())
    self.layout().register_pcell("Cross MOSCap", CrossCap())
    self.layout().register_pcell("Top Contact MOSCap", TopCap())
    # TODO: register more PCell declarations
    
    # register our library with the name "PCellLib"
    # TODO: change the library name
    self.register("MOSCap Library")
    
# instantiate and register the library
# TODO: change the library name
MOSCAPs()

