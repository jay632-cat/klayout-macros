# $show-in-menu

# How to use: klayout -b -r CV_TSMC_LBG_LL_20251111.py
# pyright: reportMissingImports=false
import pya
import math


########## Build cell active region to hold innermost test-site features
def build_testsite_NG(name, NumFingers, Lc, Lch, W, Lext, AAFlag, SBFETFlag):
    active_region = layout.create_cell(name)

    ### Draw S, D, G optical lithography wires on layers 10, SDG via on layer 30.
    GateWireL = dopingRegionLength + Lch + 500

    # Small TG bar
    GateWire = pya.Box(
        -GateWireL / 2,
        GateWireY - GateWireW / 2 - 1e3,
        GateWireL / 2,
        GateWireY + GateWireW / 2 + 1e3,
    )
    # active_region.shapes(layer10).insert(GateWire)
    active_region.shapes(layer41).insert(GateWire)
    GatePad = pya.Box(
        GatePadX - GatePadW / 2,
        GatePadY - GatePadW / 2 - 15e3,
        GatePadX + GatePadW / 2,
        GatePadY + GatePadW / 2 - 15e3,
    )
    active_region.shapes(layer10).insert(GatePad)

    # Connection Bar
    # GateWire2 = pya.Box(-5000, GateWireY + GateWireW / 2, 5000, GatePadY - GatePadW / 2)
    # active_region.shapes(layer10).insert(GateWire2)

    GatePadVia = pya.Box(
        GatePadX - GatePadW / 2 + ViaMargin,
        GatePadY - GatePadW / 2 + ViaMargin - 15e3,
        GatePadX + GatePadW / 2 - ViaMargin,
        GatePadY + GatePadW / 2 - ViaMargin - 15e3,
    )
    active_region.shapes(layer30).insert(GatePadVia)
    active_region.shapes(layer60).insert(GatePadVia)

    # Small Bar Via
    # GateWireVia = pya.Box(
    #     -GateWireL / 2 + 1.5e3,
    #     GateWireY - GateWireW / 2 + 0.5e3,
    #     GateWireL / 2 - 1.5e3,
    #     GateWireY + GateWireW / 2 - 0.5e3,
    # )
    # active_region.shapes(layer30).insert(GateWireVia)
    # active_region.shapes(layer60).insert(GateWireVia)

    # W = 40e3
    Area = (NumFingers + 1) * W * Lch / 1e6

    gen = pya.TextGenerator.default_generator()
    gen.align = 0
    gen.valign = 0

    text_Lch = gen.text(f"Lch_{int(Lch)}", 6e-5)
    text_Lc = gen.text(f"Lc_{int(Lc)}", 6e-5)
    text_Area = gen.text(f"Area_{int(Area)}", 6e-5)

    active_region.shapes(layer10).insert(text_Lch, pya.Trans(-130000, 80000))
    active_region.shapes(layer10).insert(text_Lc, pya.Trans(-130000, 65000))
    active_region.shapes(layer10).insert(text_Area, pya.Trans(-130000, 50000))

    DrainWire = pya.Box(
        -DrainWireL / 2,
        DrainWireY - DrainWireW / 2,
        DrainWireL / 2,
        DrainWireY + DrainWireW / 2,
    )
    active_region.shapes(layer10).insert(DrainWire)
    DrainWire2 = pya.Box(
        -DrainWireL / 2,
        DrainWireY + DrainWireW / 2,
        -DrainWireL / 2 + DrainWireW,
        DrainPadY - DrainPadW / 2,
    )
    active_region.shapes(layer10).insert(DrainWire2)
    DrainPad = pya.Box(
        DrainPadX - DrainPadW / 2,
        DrainPadY - DrainPadW / 2,
        DrainPadX + DrainPadW / 2,
        DrainPadY + DrainPadW / 2,
    )
    active_region.shapes(layer10).insert(DrainPad)
    DrainPadVia = pya.Box(
        DrainPadX - DrainPadW / 2 + ViaMargin,
        DrainPadY - DrainPadW / 2 + ViaMargin,
        DrainPadX + DrainPadW / 2 - ViaMargin,
        DrainPadY + DrainPadW / 2 - ViaMargin,
    )
    active_region.shapes(layer30).insert(DrainPadVia)
    active_region.shapes(layer60).insert(DrainPadVia)

    SourceWire = pya.Box(
        -SourceWireL / 2,
        SourceWireY - SourceWireW / 2,
        SourcePadX + SourcePadW / 2,
        SourceWireY + SourceWireW / 2,
    )
    active_region.shapes(layer10).insert(SourceWire)
    SourceWire2 = pya.Box(
        SourcePadX + SourcePadW / 2 - SourceWireW,
        SourceWireY + SourceWireW / 2,
        SourcePadX + SourcePadW / 2,
        SourcePadY - SourcePadW / 2,
    )
    active_region.shapes(layer10).insert(SourceWire2)
    SourcePad = pya.Box(
        SourcePadX - SourcePadW / 2,
        SourcePadY - SourcePadW / 2,
        SourcePadX + SourcePadW / 2,
        SourcePadY + SourcePadW / 2,
    )
    active_region.shapes(layer10).insert(SourcePad)
    SourcePadVia = pya.Box(
        SourcePadX - SourcePadW / 2 + ViaMargin,
        SourcePadY - SourcePadW / 2 + ViaMargin,
        SourcePadX + SourcePadW / 2 - ViaMargin,
        SourcePadY + SourcePadW / 2 - ViaMargin,
    )
    active_region.shapes(layer30).insert(SourcePadVia)
    active_region.shapes(layer60).insert(SourcePadVia)

    ### Draw array of boxes for EBL contacts on layer 21
    for i in range(NumFingers + 1):
        # Draw contact within active region
        contactBox = pya.Box(
            -(NumFingers + 1) * (Lc + Lch) / 2 + i * (Lc + Lch) + Lch / 2,
            -activeRegionWidth / 2 - 1e2,
            -(NumFingers + 1) * (Lc + Lch) / 2 + i * (Lc + Lch) + Lch / 2 + Lc,
            activeRegionWidth / 2 + 1e2,
        )
        active_region.shapes(layer21).insert(contactBox)

        variableExt = (
            -3000
            + abs(i - NumFingers / 2) * (1100 + Lch)
            - NumFingers / 2 * (1100 + Lch)
        )  ### This is supposed to add a longer extension in middle than edge, to prevent wires crossing.

        # Draw transition wire as polygon, going from bottom of wire to correct x position with 5um of travel in Y. Width expands from Lc to ContactRoutingWireW
        if (
            i % 2 == 1
        ):  # If i is odd, e.g. 1/3/5/7... Its a Source wire, and terminates above source wire.

            x0 = -(NumFingers + 1) * (Lc + Lch) / 2 + i * (Lc + Lch) + Lch / 2
            y0 = -activeRegionWidth / 2 + variableExt
            if x0 > 0:
                y0 = -activeRegionWidth / 2 + variableExt - 500

            x1 = x0
            y1 = -activeRegionWidth / 2

            x2 = x1 + Lc
            y2 = y1

            x3 = -(NumFingers + 1) * (Lc + Lch) / 2 + i * (Lc + Lch) + Lch / 2 + Lc
            y3 = -activeRegionWidth / 2 + variableExt
            if x3 < 0:
                y3 = -activeRegionWidth / 2 + variableExt - 500

            x4 = -(NumFingers + 1) / 2 * (ViaPitch) / 2 + i / 2 * (ViaPitch) + Lch / 2
            y4 = -activeRegionWidth / 2 - 5000 + variableExt

            x5 = x4
            y5 = SourceWireY - SourceWireW / 2

            x6 = x5 - ContactRoutingWireW
            y6 = y5

            x7 = x4 - ContactRoutingWireW
            y7 = y4
            if x7 < 0:
                y7 = y4 + ContactRoutingWireW
            if x7 > 0:
                y7 = y4 - ContactRoutingWireW

            polygon = pya.Polygon(
                [
                    pya.Point(x0, y0),
                    pya.Point(x1, y1),
                    pya.Point(x2, y2),
                    pya.Point(x3, y3),
                    pya.Point(x4, y4),
                    pya.Point(x5, y5),
                    pya.Point(x6, y6),
                    pya.Point(x7, y7),
                ]
            )
            active_region.shapes(layer21).insert(polygon)

            # Draw extension wire
            # Draw via etch
            ContactVia = pya.Box(
                x4 - ViaW / 2 - ContactRoutingWireW / 2,
                SourceWireY - ViaW / 2,
                x4 + ViaW / 2 - ContactRoutingWireW / 2,
                SourceWireY + ViaW / 2,
            )
            active_region.shapes(layer30).insert(ContactVia)
            active_region.shapes(layer21).insert(ContactVia)

        if (
            i % 2 == 0
        ):  # If i is even, e.g. 2/4/6/8... Its a drain wire and terminates above drain wire.

            x0 = -(NumFingers + 1) * (Lc + Lch) / 2 + i * (Lc + Lch) + Lch / 2
            y0 = -activeRegionWidth / 2 + variableExt
            if x0 > 0:
                y0 = -activeRegionWidth / 2 + variableExt - 500

            x1 = x0
            y1 = -activeRegionWidth / 2

            x2 = x1 + Lc
            y2 = y1

            x3 = -(NumFingers + 1) * (Lc + Lch) / 2 + i * (Lc + Lch) + Lch / 2 + Lc
            y3 = -activeRegionWidth / 2 + variableExt
            if x3 < 0:
                y3 = -activeRegionWidth / 2 + variableExt - 500

            x4 = -(NumFingers + 1) / 2 * (ViaPitch) / 2 + i / 2 * (ViaPitch) + Lch / 2
            y4 = -activeRegionWidth / 2 - 5000 + variableExt

            x5 = x4
            y5 = DrainWireY - SourceWireW / 2

            x6 = x5 - ContactRoutingWireW
            y6 = y5

            x7 = x4 - ContactRoutingWireW
            y7 = y4
            if x7 < 0:
                y7 = y4 + ContactRoutingWireW
            if x7 > 0:
                y7 = y4 - ContactRoutingWireW

            polygon = pya.Polygon(
                [
                    pya.Point(x0, y0),
                    pya.Point(x1, y1),
                    pya.Point(x2, y2),
                    pya.Point(x3, y3),
                    pya.Point(x4, y4),
                    pya.Point(x5, y5),
                    pya.Point(x6, y6),
                    pya.Point(x7, y7),
                ]
            )
            active_region.shapes(layer21).insert(polygon)

            # Draw contact via etch on layer 30
            ContactVia = pya.Box(
                x4 - ViaW / 2 - ContactRoutingWireW / 2,
                DrainWireY - ViaW / 2,
                x4 + ViaW / 2 - ContactRoutingWireW / 2,
                DrainWireY + ViaW / 2,
            )
            active_region.shapes(layer30).insert(ContactVia)
            active_region.shapes(layer21).insert(ContactVia)

    ### Draw Active Etch Box. [-x,-y, +x, +y]
    if AAFlag:
        activeRegion = pya.Box(
            -activeRegionLength / 2 - Lch / 2 - Lc / 2,
            -activeRegionWidth / 2 - 100,
            activeRegionLength / 2 + Lch / 2 + Lc / 2,
            activeRegionWidth / 2 - 100,
        )
        # etchRegion_fine = pya.Box(-activeRegionLength/2 - Lch/2 - Lc/2 - 1500, -activeRegionWidth/2-100 - 1500, activeRegionLength/2+Lch/2+Lc/2 + 1500, activeRegionWidth/2-100 + 1500)
        # etchRegion_fine_sub = pya.Box(-activeRegionLength/2 - Lch/2 - Lc/2 - 1000, -activeRegionWidth/2-100 - 1000, activeRegionLength/2+Lch/2+Lc/2 + 1000, activeRegionWidth/2-100 + 1000)
        etchRegion_Coarse = pya.Box(
            -activeRegionLength / 2 - Lch / 2 - Lc / 2 - 4500,
            -activeRegionWidth / 2 - 100 - 4500,
            activeRegionLength / 2 + Lch / 2 + Lc / 2 + 4500,
            activeRegionWidth / 2 - 100 + 4500,
        )
        etchRegion_Coarse_sub = pya.Box(
            -activeRegionLength / 2 - Lch / 2 - Lc / 2 - 4000,
            -activeRegionWidth / 2 - 100 - 4000,
            activeRegionLength / 2 + Lch / 2 + Lc / 2 + 4000,
            activeRegionWidth / 2 - 100 + 4000,
        )
        etchRegion_Device = pya.Box(-135e3, -75e3, 135e3, 100e3)

        # activeEtchRegion_fine = pya.Region(etchRegion_fine) - pya.Region(activeRegion)
        activeEtchRegion_coarse = pya.Region(etchRegion_Coarse) - pya.Region(
            activeRegion
        )
        activeEtchRegion_device = pya.Region(etchRegion_Device) - pya.Region(
            activeRegion  # if seperate to 51 & 52: etchRegion_Coarse_sub
        )
        # active_region.shapes(layer53).insert(activeEtchRegion_fine)
        # active_region.shapes(layer51).insert(activeEtchRegion_coarse)
        active_region.shapes(layer52).insert(activeEtchRegion_device)

    if not AAFlag:
        etchRegion = pya.Box(-135e3, -75e3, 135e3, 100e3)
        active_region.shapes(layer50).insert(etchRegion)

    ### Draw array of boxes for EBL finger gates on layer 42
    if not SBFETFlag:
        for i in range(NumFingers):
            gateBox = pya.Box(
                -(NumFingers) * (Lc + Lch) / 2 + (i + 0.5) * (Lc + Lch) - Lg / 2 + Lext,
                -activeRegionWidth / 2,
                -(NumFingers) * (Lc + Lch) / 2 + (i + 0.5) * (Lc + Lch) + Lg / 2 - Lext,
                activeRegionWidth / 2 + GateWireExtension,
            )
            active_region.shapes(layer42).insert(gateBox)

    return active_region


def build_testsite(name, NumFingers, Lc, Lch, W, AAFlag, SBFETFlag):
    active_region = layout.create_cell(name)

    TestSiteInstance_TG = pya.CellInstArray(
        build_testsite_NG(
            name + "TG", NumFingers, Lc, Lch, W, Lext, AAFlag, SBFETFlag
        ).cell_index(),
        pya.Trans(0, 0),
    )
    text_TG = pya.TextGenerator.default_generator().text(f"TG", 6e-5)
    active_region.shapes(layer10).insert(text_TG, pya.Trans(60000, 50000))

    ### Draw gates on layer 42
    if SBFETFlag:
        TGateSBFET = pya.Box(
            -dopingRegionLength / 2 - Lch / 2,
            -dopingRegionWidth / 2,
            dopingRegionLength / 2 + Lch / 2,
            GateWireY + GateWireW / 2 - 2.5e3,
        )
        active_region.shapes(layer42).insert(TGateSBFET)

    TestSiteInstance_BG = pya.CellInstArray(
        build_testsite_NG(
            name + "BG", NumFingers, Lc, Lch, W, Lext, AAFlag, SBFETFlag
        ).cell_index(),
        pya.Trans(270e3, 0),
    )
    text_BG = pya.TextGenerator.default_generator().text(f"BG", 6e-5)
    active_region.shapes(layer10).insert(text_BG, pya.Trans(330000, 50000))

    ### Draw gates on layer 10
    if SBFETFlag:
        BGateSBFET = pya.Box(
            -dopingRegionLength / 2 - Lch / 2 + 270e3,
            -dopingRegionWidth / 2,
            dopingRegionLength / 2 + Lch / 2 + 270e3,
            GateWireY + GateWireW / 2,
        )
        active_region.shapes(layer10).insert(BGateSBFET)

    TestSiteInstance_DG = pya.CellInstArray(
        build_testsite_NG(
            name + "DG", NumFingers, Lc, Lch, W, Lext, AAFlag, SBFETFlag
        ).cell_index(),
        pya.Trans(540e3, 0),
    )
    text_DG = pya.TextGenerator.default_generator().text(f"DG", 6e-5)
    active_region.shapes(layer10).insert(text_DG, pya.Trans(600000, 50000))

    ### Draw gates on layer 42 &amp; 10
    if SBFETFlag:
        DGateSBFET = pya.Box(
            -dopingRegionLength / 2 - Lch / 2 + 270e3 * 2,
            -dopingRegionWidth / 2,
            dopingRegionLength / 2 + Lch / 2 + 270e3 * 2,
            GateWireY + GateWireW / 2 - 2.5e3,
        )
        active_region.shapes(layer42).insert(DGateSBFET)
        active_region.shapes(layer10).insert(DGateSBFET)

    active_region.insert(TestSiteInstance_TG)
    active_region.insert(TestSiteInstance_BG)
    active_region.insert(TestSiteInstance_DG)
    return active_region


############### BEGIN CHIP ###############################


# def draw_chip_features(DieSize,TestSitePitch,ArraySize,GlobalMarkPositions,GlobalMarkSize,NumberHeight):
def draw_chip_features(Chip_Inputs):
    DieSize = Chip_Inputs["DieSize"]
    TestSitePitch = Chip_Inputs["TestSitePitch"]
    ArraySize = Chip_Inputs["ArraySize"]
    GlobalMarkPositions = Chip_Inputs["GlobalMarkPositions"]
    GlobalMarkSize = Chip_Inputs["GlobalMarkSize"]
    NumberHeight = Chip_Inputs["NumberHeight"]
    GlobalMarkSquareSize = Chip_Inputs["GlobalMarkSquareSize"]
    GlobalMarkSquarePositions = Chip_Inputs["GlobalMarkSquarePositions"]

    # Draw die boundary
    BndryPoints = [
        pya.DPoint(-DieSize[0] / 2, -DieSize[1] / 2),
        pya.DPoint(-DieSize[0] / 2, DieSize[1] / 2),
        pya.DPoint(DieSize[0] / 2, DieSize[1] / 2),
        pya.DPoint(DieSize[0] / 2, -DieSize[1] / 2),
        pya.DPoint(-DieSize[0] / 2, -DieSize[1] / 2),
    ]
    Bndry = pya.DPath(BndryPoints, 10)
    chip.shapes(layer1).insert(Bndry)

    # Draw global alignment marks
    for GlobalMarkPosition in GlobalMarkPositions:
        x, y = GlobalMarkPosition
        xyarray = [[x, y], [-1 * x, y], [-1 * x, -1 * y], [x, -1 * y]]
        for xy in xyarray:

            box = pya.DBox(
                xy[0] - GlobalMarkSize[0] / 2,
                xy[1] - GlobalMarkSize[1],
                xy[0] + GlobalMarkSize[0] / 2,
                xy[1] + GlobalMarkSize[1],
            )
            chip.shapes(layer2).insert(box)
            box = pya.DBox(
                xy[0] - GlobalMarkSize[1],
                xy[1] - GlobalMarkSize[0] / 2,
                xy[0] + GlobalMarkSize[1],
                xy[1] + GlobalMarkSize[0] / 2,
            )
            chip.shapes(layer2).insert(box)

    for GlobalMarkSquarePosition in GlobalMarkSquarePositions:
        x, y = GlobalMarkSquarePosition
        xyarray = [[x, y], [-1 * x, y], [-1 * x, -1 * y], [x, -1 * y]]
        for xy in xyarray:

            box = pya.DBox(
                xy[0] - GlobalMarkSquareSize[0],
                xy[1] - GlobalMarkSquareSize[1],
                xy[0] + GlobalMarkSquareSize[0],
                xy[1] + GlobalMarkSquareSize[1],
            )
            chip.shapes(layer2).insert(box)

    # Draw guiding features in corners.
    x, y = GlobalMarkPositions[0]
    DieEdgeLeft = -1 * DieSize[0] / 2
    DieEdgeRight = DieSize[0] / 2
    for i in range(36):
        # Top Right
        GuidePoints = [
            pya.DPoint(x, y + 75 + 40 * i),
            pya.DPoint(DieEdgeRight, y + 75 + 40 * i),
        ]
        GuideLine = pya.DPath(GuidePoints, 5)
        chip.shapes(layer1).insert(GuideLine)
        # Top Left
        GuidePoints = [
            pya.DPoint(-1 * x, y + 75 + 40 * i),
            pya.DPoint(DieEdgeLeft, y + 75 + 40 * i),
        ]
        GuideLine = pya.DPath(GuidePoints, 5)
        chip.shapes(layer1).insert(GuideLine)
        # Bottom Right
        GuidePoints = [
            pya.DPoint(x, -1 * (y + 75 + 40 * i)),
            pya.DPoint(DieEdgeRight, -1 * (y + 75 + 40 * i)),
        ]
        GuideLine = pya.DPath(GuidePoints, 5)
        chip.shapes(layer1).insert(GuideLine)

        GuidePoints = [
            pya.DPoint(-1 * x, -1 * (y + 75 + 40 * i)),
            pya.DPoint(DieEdgeLeft, -1 * (y + 75 + 40 * i)),
        ]
        GuideLine = pya.DPath(GuidePoints, 5)
        chip.shapes(layer1).insert(GuideLine)

    # Draw Guiding features 1.5mm from chip edge and 4mm from top/bottom to guide loading
    box = create_centered_box(DieSize[0] / 2 - 1.5e3, 0, 10, DieSize[0] - 8e3)
    chip.shapes(layer1).insert(box)
    box = create_centered_box(-1 * (DieSize[0] / 2 - 1.5e3), 0, 10, DieSize[0] - 8e3)
    chip.shapes(layer1).insert(box)
    GuidePoints = [
        pya.DPoint(-1 * (DieSize[0] / 2 - 1.5e3), 0),
        pya.DPoint(-1 * (DieSize[0] / 2 - 1.5e3 - 300), 300),
    ]
    GuideLine = pya.DPath(GuidePoints, 10)
    chip.shapes(layer1).insert(GuideLine)
    GuidePoints = [
        pya.DPoint(-1 * (DieSize[0] / 2 - 1.5e3), 0),
        pya.DPoint(-1 * (DieSize[0] / 2 - 1.5e3 - 300), -300),
    ]
    GuideLine = pya.DPath(GuidePoints, 10)
    chip.shapes(layer1).insert(GuideLine)
    GuidePoints = [
        pya.DPoint(-1 * (DieSize[0] / 2 - 1.5e3), 0),
        pya.DPoint(-1 * (DieSize[0] / 2 - 1.5e3 - 300), 0),
    ]
    GuideLine = pya.DPath(GuidePoints, 10)
    chip.shapes(layer1).insert(GuideLine)
    GuidePoints = [
        pya.DPoint((DieSize[0] / 2 - 1.5e3), 0),
        pya.DPoint((DieSize[0] / 2 - 1.5e3 - 300), 300),
    ]
    GuideLine = pya.DPath(GuidePoints, 10)
    chip.shapes(layer1).insert(GuideLine)
    GuidePoints = [
        pya.DPoint((DieSize[0] / 2 - 1.5e3), 0),
        pya.DPoint((DieSize[0] / 2 - 1.5e3 - 300), -300),
    ]
    GuideLine = pya.DPath(GuidePoints, 10)
    chip.shapes(layer1).insert(GuideLine)
    GuidePoints = [
        pya.DPoint((DieSize[0] / 2 - 1.5e3), 0),
        pya.DPoint((DieSize[0] / 2 - 1.5e3 - 300), 0),
    ]
    GuideLine = pya.DPath(GuidePoints, 10)
    chip.shapes(layer1).insert(GuideLine)

    # Draw corner boxes. 400x400um in top left, top right, and bottom left.
    box = create_centered_box(
        DieSize[0] / 2 - 1.5e3, DieSize[1] / 2 - 1.5e3 - 150, 400, 400
    )  # Top right
    chip.shapes(layer1).insert(box)
    box = create_centered_box(
        -1 * (DieSize[0] / 2 - 1.5e3), DieSize[1] / 2 - 1.5e3 - 150, 400, 400
    )  # Top left
    chip.shapes(layer1).insert(box)
    box = create_centered_box(
        DieSize[0] / 2 - 1.5e3, -1 * (DieSize[1] / 2 - 1.5e3 - 150), 400, 400
    )  # Bot right
    chip.shapes(layer1).insert(box)
    box = create_centered_box(
        -1 * (DieSize[0] / 2 - 1.5e3) + 100,
        -1 * (DieSize[1] / 2 - 1.5e3 - 150) + 100,
        200,
        200,
    )  # Bottom left #1
    chip.shapes(layer1).insert(box)
    box = create_centered_box(
        -1 * (DieSize[0] / 2 - 1.5e3) - 100,
        -1 * (DieSize[1] / 2 - 1.5e3 - 150) - 100,
        200,
        200,
    )  # Bottom left #1
    chip.shapes(layer1).insert(box)

    return


def create_centered_box(center_x, center_y, width, height):
    return pya.DBox(
        center_x - width / 2,
        center_y - height / 2,
        center_x + width / 2,
        center_y + height / 2,
    )


################ END FUNTIONS  ############################
################ BEGIN DEFINING VARIABLES #######################


W = 40e3  # Device Maximum Width

ViaPitch = 8000
ViaW = 3000
ViaMargin = 5000

AlignmentSquareW = 25000
AlignmentSquareX = 100000
AlignmentSquareY = 100000

offset = -7500

DrainWireY = -60000 + offset
DrainWireW = 6000
DrainWireL = 260000
DrainWireExt = DrainWireY + DrainWireW / 2 - W / 2  # Added to wire on bottom end
DrainPadW = 70000
DrainPadX = -1 * DrainWireL / 2 + DrainPadW / 2
DrainPadY = 17500 + offset  # DrainWireY-DrainWireW/2+DrainPadW/2

SourceWireY = -51500 + offset
SourceWireW = 6000
SourceWireL = 240000
SourceWireExtension = (
    SourceWireY + SourceWireW / 2 - W / 2
)  # Added to wire on bottom end
SourcePadW = 70000
SourcePadX = DrainWireL / 2 - SourcePadW / 2
SourcePadY = 17500 + offset  # SourceWireY - SourceWireW/2 + SourcePadW/2

GateWireY = 33000
GateWireW = 5000
GateWireL = 50000
GateWireExtension = GateWireY + GateWireW / 2 - W / 2  # Added to wire on top end
GatePadW = 70000
GatePadX = 0
GatePadY = 83000 + offset


# Save filename

################################
### Create a new layout
layout = pya.Layout()
layout.dbu = 0.001  # Units = nm, unless otherwise noted.

################################

################################
##Layer Definition
layer1 = layout.layer(1, 0)  # Die Boundary, Guide Structures
layer2 = layout.layer(2, 0)  # Optical Global Marks
layer3 = layout.layer(3, 0)  # Optical Local EBPG Marks
layer4 = layout.layer(4, 0)  # Optical Litho Col/Row Labels

layer5 = layout.layer(5, 0)  # Gate Pads and wires
layer10 = layout.layer(10, 0)  # Contact Pads and wires

# EBL Exposure Contact
layer20 = layout.layer(20, 0)  # SD Fine
layer21 = layout.layer(21, 0)  # SD Coarse for CV
layer22 = layout.layer(22, 0)  # Channel info
layer23 = layout.layer(23, 0)  #
layer24 = layout.layer(24, 0)  #
layer29 = layout.layer(29, 0)  #

# EBL Exposure Act Etch
layer30 = layout.layer(30, 0)  # Active Region
layer31 = layout.layer(31, 0)  # Extended Active Region, possibly for dopant deposition

# EBL Doping
layer40 = layout.layer(40, 0)  # EBL top-gate for NRs
layer41 = layout.layer(41, 0)  # EBL top-gate connection
layer42 = layout.layer(42, 0)  # EBL top-gate for CV MOSCAP

# Optical via etch
layer50 = layout.layer(50, 0)  # Via etch Fine NRs
layer51 = layout.layer(51, 0)  # Via etch middle size
layer52 = layout.layer(52, 0)  # via etch Whole Device
layer53 = layout.layer(53, 0)  # via etch Fine CV
layer54 = layout.layer(54, 0)  # via etch Channel info

# Top Gate EBL or Optical
layer60 = layout.layer(60, 0)  # EBL top-gate via
layer61 = layout.layer(61, 0)  #
layer62 = layout.layer(62, 0)  #
layer63 = layout.layer(63, 0)  #

# Spare layer IDs for process customiszation
layer70 = layout.layer(70, 0)  # Spare
layer71 = layout.layer(71, 0)  # Spare
layer72 = layout.layer(72, 0)  # Spare
layer73 = layout.layer(73, 0)  # Spare
layer74 = layout.layer(74, 0)  # Spare
layer75 = layout.layer(75, 0)  # Spare


#################################################################
### Arrays
#################################################################
AAFlagArray = [0, 1]  # Create CV MOSCAP (1) & open circuit test structure (0)
LcArray = [400]  # nm
LgArray = [2e2, 3e2, 5e2, 1e3]  # nm
LextArray = [0]  # nm
AreaArray = [200, 500, 800, 1100]  # um^2


### Input Settings to setup the testsite builder function
TestSiteCounter = 0
TestSite = []
TestSiteNames = []


SBFETFlag = 0  # 0: finger TG, 1 huge TG Pad
for AAFlag in AAFlagArray:
    for Lg in LgArray:
        for Lext in LextArray:
            for Area in AreaArray:
                Lc = LcArray[0]
                Lch = Lg

                ContactRoutingWireW = 800
                # W = 50000
                NumFingers = int((Area / (Lg / 1000 * W / 1000)))
                ### Calculated parameters
                activeRegionLength = (
                    Lc + Lch
                ) * NumFingers  # Active Region Length is 2um longer than device array
                activeRegionWidth = (
                    W  # Active Region Width is equal to device array width.
                )

                dopingRegionWidth = (
                    W + 4000
                )  # Doping extends 3um up and down from active region
                dopingRegionLength = (
                    activeRegionLength + 4000
                )  # Doping extends 3um left and right from active region

                if AAFlag:
                    name = (
                        "W"
                        + str(W / 1000)
                        + "um_Lch"
                        + str(Lch)
                        + "nm_Lc"
                        + str(Lc)
                        + "nm_"
                        + str(NumFingers)
                        + "gates_Area"
                        + str((NumFingers + 1) * W * Lg / 1e6)
                        + "_Device"
                    )
                else:
                    name = (
                        "W"
                        + str(W / 1000)
                        + "um_Lch"
                        + str(Lch)
                        + "nm_Lc"
                        + str(Lc)
                        + "nm_"
                        + str(NumFingers)
                        + "gates_Area"
                        + str((NumFingers + 1) * W * Lg / 1e6)
                        + "_Open"
                    )

                if (NumFingers + 1) / 2 * (ViaPitch) / 2 > 140000:
                    print(name + " Skip due to too large ")
                    break
                if Area == 300 and Lext == 50:
                    SBFETFlag = 1
                    TestSite.append(
                        build_testsite(
                            name + "_SBFET", NumFingers, Lc, Lch, W, AAFlag, SBFETFlag
                        )
                    )

                    if AAFlag:
                        TestSiteNames.append(name + "_SBFET")
                        print(name + "_SBFET")
                        TestSiteCounter = TestSiteCounter + 1
                    SBFETFlag = 0

                print(name)
                ########## Build the Testsite

                TestSite.append(
                    build_testsite(name, NumFingers, Lc, Lch, W, AAFlag, SBFETFlag)
                )
                if AAFlag:
                    TestSiteNames.append(name)

                    TestSiteCounter = TestSiteCounter + 1
print(
    "There are "
    + str(TestSiteCounter)
    + "Unique TestSites excluding open test structures"
)

####################################################
###### BUILD CHIP
####################################################

### Chip design

DieSize = [15 * 1e3, 15 * 1e3]
EdgeMargin = 2e3
TestSitePitch = [200, 850]

CVChip15mm = {
    "DieSize": DieSize,  # Die size [x,y] in micron
    "EdgeMargin": EdgeMargin,  # Edge exclusion in micron
    "TestSitePitch": TestSitePitch,  # Testsite pitch in micron
    "GlobalMarkSize": [2, 100],  # Mark size in micron
    "GlobalMarkSquareSize": [20, 20],  # Mark size in micron
    "NumberHeight": 30,  # Number height in micron.
    "ArraySize": [
        ((DieSize[0] - 2 * EdgeMargin) / TestSitePitch[0]),
        ((DieSize[1] - 2 * EdgeMargin) / TestSitePitch[1]),
    ],  # Array size calculated
    "GlobalMarkPositions": [
        [DieSize[0] / 2 - 2000, DieSize[1] / 2 - 1500],
        [DieSize[0] / 2 - 2000, DieSize[1] / 2 - 1650],
        [DieSize[0] / 2 - 2000, DieSize[1] / 2 - 1800],
        [0, DieSize[1] / 2 - 1500],
        [0, DieSize[1] / 2 - 1650],
        [0, DieSize[1] / 2 - 1800],
    ],  # Mark position calculated
    "GlobalMarkSquarePositions": [
        [DieSize[0] / 2 - 2500, DieSize[1] / 2 - 1500],
        [DieSize[0] / 2 - 2500, DieSize[1] / 2 - 1650],
        [DieSize[0] / 2 - 2500, DieSize[1] / 2 - 1800],
    ],  # Mark position calculated
}

chip = layout.create_cell("CVChip")
Chip_Inputs = CVChip15mm
draw_chip_features(CVChip15mm)

### Assign positions.
dx = (
    -1 * Chip_Inputs["ArraySize"][0] * Chip_Inputs["TestSitePitch"][0] * 1e3 / 2
    + Chip_Inputs["TestSitePitch"][0] * 1e3 / 2
)  ### Center position of bottom left testsite
dy = (
    -1 * Chip_Inputs["ArraySize"][1] * Chip_Inputs["TestSitePitch"][1] * 1e3 / 2
)  # - Chip_Inputs["TestSitePitch"][1]*1E3/2  ### Center position of bottom left testsite
trans = pya.Trans(pya.Vector(dx, dy))


TextSize = 30000  # Col/Row labels will be 30 um large

# Create testsite # label array
for row in range(1, int(Chip_Inputs["ArraySize"][0])):
    for col in range(1, int(Chip_Inputs["ArraySize"][1])):
        x = int(dx + (col) * Chip_Inputs["TestSitePitch"][1] * 1000)
        y = int(dy + (row - 0.5) * Chip_Inputs["TestSitePitch"][0] * 1000)
        xCol = x + 60000  # Offset -100um in X
        yCol = y + 75000  # Offset 70 um in Y
        xRow = x + 330000  # Offset +100um in X
        yRow = y + 75000  # Offset 70 um in Y

        # textRow = pya.Text(str(row),xRow,yRow)
        # textCol = pya.Text(str(col),xCol,yCol)
        # textRow.size = Chip_Inputs["NumberHeight"] * 1000
        # textCol.size = Chip_Inputs["NumberHeight"] * 1000

        # chip.shapes(0).insert(textRow)
        # chip.shapes(0).insert(textCol)

        textRow = pya.TextGenerator.default_generator().text(f"R_{int(row)}", 0.000043)
        textCol = pya.TextGenerator.default_generator().text(f"C_{int(col)}", 0.000043)
        transRow = pya.Trans(xRow, yRow)
        transCol = pya.Trans(xCol, yCol)

        chip.shapes(layer4).insert(textRow, transRow)
        chip.shapes(layer4).insert(textCol, transCol)

        trans = pya.Trans(x, y)

        index = col - 1

        if 0 <= index < len(TestSite):
            TestSiteInstance = pya.CellInstArray(TestSite[index].cell_index(), trans)
        else:
            print(
                f"Index {index} is out of range for TestSite (length {len(TestSite)})"
            )

        chip.insert(TestSiteInstance)


##########
# Save the layout to a GDS filename
layout.write("C:\\Users\\Jerry\\OneDrive\\Grad School\\Winter 2026\\20251111_Lc400nm.gds")
