"""Draw SVG schematics with MathText-typeset labels for the Modeling chapter."""

from html import escape
from io import StringIO
from math import cos, sin, pi
import os
from pathlib import Path
import re
import tempfile
import xml.etree.ElementTree as ET

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "aa312-matplotlib"))

from matplotlib import rc_context
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")


INK = "#1e3a5f"
BLUE = "#1d4ed8"
ORANGE = "#9a3412"


class Drawing:
    def __init__(self, width, height, title, description):
        self.math_count = 0
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            '<defs>',
        ]
        for name, color in [("ink", INK), ("force", BLUE), ("motion", ORANGE)]:
            self.parts.append(
                f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" '
                f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0 0 L10 5 L0 10Z" fill="{color}"/></marker>'
            )
        self.parts += ['</defs>', f'<rect width="{width}" height="{height}" rx="12" fill="#f8fafc"/>']

    def path(self, d, color=INK, width=2.5, fill="none", extra=""):
        self.parts.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" '
                          f'fill="{fill}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')

    def line(self, x1, y1, x2, y2, **kwargs):
        self.path(f'M{x1} {y1} L{x2} {y2}', **kwargs)

    def arrow(self, x1, y1, x2, y2, kind="force", both=False):
        extra = f'marker-end="url(#{kind})"'
        if both:
            extra += f' marker-start="url(#{kind})"'
        self.line(x1, y1, x2, y2, color={"ink": INK, "force": BLUE, "motion": ORANGE}[kind], extra=extra)

    def rect(self, x, y, w, h, fill="#dbeafe"):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" '
                          f'fill="{fill}" stroke="{INK}" stroke-width="2.5"/>')

    def circle(self, x, y, r, fill="none"):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>')

    def text(self, x, y, value, size=23, anchor="middle", color=INK, math=False):
        if math or "$" in value:
            expression = self.math_expression(value) if math else value
            self.math_label(x, y, f"${expression}$" if math else expression,
                            size, anchor, color)
            return
        self.parts.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" '
                          f'font-size="{size}" text-anchor="{anchor}" '
                          f'fill="{color}">{escape(value)}</text>')

    @staticmethod
    def math_expression(value):
        """Normalize older label strings to mathematical subscripts and symbols."""
        subscripts = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
        value = re.sub(r"([A-Za-z])([₀-₉]+)",
                       lambda match: match[1] + "_{" + match[2].translate(subscripts) + "}",
                       value)
        value = re.sub(r"_(spring|eq)\b", r"_{\\mathrm{\1}}", value)
        for symbol, tex in {"θ": r"\theta ", "τ": r"\tau ", "ℓ": r"\ell ",
                            "Δ": r"\Delta ", "ż": r"\dot{z}", "ẏ": r"\dot{y}",
                            "−": "-", "³": "^3"}.items():
            value = value.replace(symbol, tex)
        return value

    def math_label(self, x, baseline, expression, size, anchor, color):
        """Embed vector math glyphs, preserving the caller's baseline and alignment."""
        image = StringIO()
        with rc_context({"mathtext.fontset": "cm", "svg.fonttype": "path",
                         "svg.hashsalt": "aa312-modeling", "savefig.transparent": True}):
            depth = math_to_image(expression, image,
                                  prop=FontProperties(size=size, family="DejaVu Sans",
                                                      math_fontfamily="cm"),
                                  dpi=72, format="svg", color=color)
        root = ET.fromstring(image.getvalue())
        _, _, width, height = map(float, root.attrib["viewBox"].split())
        offset = {"start": 0, "middle": width/2, "end": width}[anchor]
        root.attrib.update(x=str(x-offset), y=str(baseline-height+depth),
                           width=str(width), height=str(height),
                           overflow="visible", **{"data-math": expression})
        self.math_count += 1
        prefix = f"label-{self.math_count}-"
        for parent in root.iter():
            for child in list(parent):
                if child.tag in (f"{{{SVG}}}metadata", f"{{{SVG}}}style"):
                    parent.remove(child)
        for node in root.iter():
            if "id" in node.attrib:
                node.attrib["id"] = prefix + node.attrib["id"]
            for key, value in list(node.attrib.items()):
                if key.endswith("href") and value.startswith("#"):
                    node.attrib[key] = "#" + prefix + value[1:]
                elif "url(#" in value:
                    node.attrib[key] = value.replace("url(#", "url(#" + prefix)
        self.parts.append(ET.tostring(root, encoding="unicode"))

    def ground(self, x1, x2, y):
        self.line(x1, y, x2, y)
        for x in range(int(x1) + 8, int(x2), 16):
            self.line(x, y, x - 9, y + 11, width=1.3)

    def wall(self, x, y1, y2):
        self.line(x, y1, x, y2)
        for y in range(int(y1)+8, int(y2), 16):
            self.line(x, y, x-10, y+9, width=1.3)

    def spring(self, x1, y1, x2, y2, amplitude=10):
        dx, dy = x2-x1, y2-y1
        length = (dx*dx+dy*dy)**0.5
        nx, ny = -dy/length, dx/length
        points = [(x1,y1)]
        for f, offset in [(0.15,0)]+[(0.2+i*0.075, amplitude*(-1)**i) for i in range(9)]+[(0.85,0),(1,0)]:
            points.append((x1+f*dx+offset*nx,y1+f*dy+offset*ny))
        self.path("M"+" L".join(f'{x:.2f} {y:.2f}' for x,y in points))

    def damper(self, x, y1, y2):
        top = y1 + (y2-y1)*0.35
        bottom = y1 + (y2-y1)*0.7
        piston = top + (bottom-top)*0.55
        self.path(f'M{x} {y1} V{top} M{x-18} {bottom} V{top} H{x+18} V{bottom} '
                  f'M{x-15} {piston} H{x+15} M{x} {piston} V{y2}')

    def horizontal_damper(self, x1, x2, y):
        length = x2-x1
        body_left = x1+0.30*length
        body_right = x1+0.67*length
        piston = x1+0.55*length
        self.path(f'M{x1} {y} H{body_left} '
                  f'M{body_right} {y-20} H{body_left} V{y+20} H{body_right} '
                  f'M{piston} {y-17} V{y+17} M{piston} {y} H{x2}')

    def save(self, name):
        output = Path(__file__).resolve().parents[1] / "figs" / name
        output.write_text("\n".join(self.parts)+"\n</svg>\n")


def viscous_damping():
    d = Drawing(1100, 680, "Viscous dampers oppose relative velocity",
                "Top: a damper connects a fixed support to a mass moving right; the damping force points left and power delivered to the mass is nonpositive. Bottom: a damper connects two masses moving right, with mass 2 moving faster. Equal and opposite damping forces act right on mass 1 and left on mass 2. The forces depend on the velocity difference and vanish when the velocities are equal.")
    d.text(550, 38, "Viscous damping opposes relative velocity", size=25)
    d.wall(65, 135, 275)
    d.horizontal_damper(65, 360, 210)
    d.rect(360, 160, 100, 100)
    d.text(410, 221, "m", math=True, size=30)
    d.text(220, 174, "b", math=True, size=28)
    d.arrow(410, 120, 530, 120, kind="motion")
    d.text(470, 99, r"\dot{x}>0", math=True, color=ORANGE, size=26)
    d.arrow(360, 245, 260, 245)
    d.text(255, 295, "Fixed support", size=19)
    d.text(805, 112, r"Fixed end: relative velocity is $\dot{x}$", size=21)
    d.text(805, 169, r"F_{\mathrm{damper}}=-b\dot{x}",
           math=True, color=BLUE, size=29)
    d.text(805, 225, r"P=F_{\mathrm{damper}}\dot{x}=-b\dot{x}^{2}\leq0",
           math=True, size=24)
    d.text(805, 279, "The force reverses when velocity reverses.", size=18)

    d.line(55, 320, 1045, 320, color="#cbd5e1", width=1)
    d.text(550, 356, "Damper between two moving masses", size=24)
    d.rect(145, 420, 115, 95)
    d.rect(835, 420, 115, 95)
    d.text(202.5, 479, "m_1", math=True, size=30)
    d.text(892.5, 479, "m_2", math=True, size=30)
    d.horizontal_damper(260, 835, 460)
    d.text(550, 430, "b", math=True, size=28)
    d.arrow(190, 395, 295, 395, kind="motion")
    d.arrow(880, 395, 1050, 395, kind="motion")
    d.text(242, 376, r"\dot{x}_1", math=True, color=ORANGE, size=26)
    d.text(965, 376, r"\dot{x}_2", math=True, color=ORANGE, size=26)
    d.arrow(260, 495, 380, 495)
    d.arrow(835, 495, 715, 495)
    d.text(375, 557, r"F_1=+b(\dot{x}_2-\dot{x}_1)",
           math=True, color=BLUE, size=26)
    d.text(775, 557, r"F_2=-b(\dot{x}_2-\dot{x}_1)",
           math=True, color=BLUE, size=26)
    d.text(550, 613, r"Shown: $\dot{x}_2>\dot{x}_1>0$; the forces oppose relative motion.", size=21)
    d.text(550, 653, "Equal velocities give zero force, regardless of relative displacement.", size=19)
    d.save("modeling-viscous-damping.svg")


def spring_on_rotating_arm():
    d = Drawing(1200, 610, "A translational spring produces a restoring moment",
                "Left: a rigid arm of length R pivots about a fixed point. A spring of stiffness k connects its tip to a fixed anchor below. The spring is unstretched when the arm is horizontal. A small positive counterclockwise angle raises the tip and extends the spring by approximately R theta. Right: the first-order force diagram uses the reference horizontal arm, a downward restoring force, and moment arm R to obtain a clockwise torque approximately minus k R squared theta.")
    d.text(310, 38, "Spring attached to a rotating arm", size=25)
    d.text(880, 38, "First-order moment balance", size=25)

    px, py, length, theta = 170, 260, 300, 0.28
    tx, ty = px+length*cos(theta), py-length*sin(theta)
    d.line(px, py, px+length, py, color="#94a3b8", width=1.5,
           extra='stroke-dasharray="6 5"')
    d.line(px, py, tx, ty, width=6)
    d.circle(px, py, 6, fill=INK)
    d.path(f'M{px} {py+7} L{px-16} {py+30} H{px+16} Z')
    d.ground(px-32, px+32, py+33)
    d.text(px-30, py-13, "O", math=True, size=25)
    d.text(310, 190, "R", math=True, size=29)
    d.spring(tx, ty, px+length, 450, amplitude=12)
    d.ground(px+length-48, px+length+48, 450)
    d.text(425, 355, "k", math=True, size=29)
    d.path(f'M{px+86} {py} A86 86 0 0 0 {px+86*cos(theta):.2f} {py-86*sin(theta):.2f}',
           color=ORANGE, extra='marker-end="url(#motion)"')
    d.text(280, 240, r"\theta", math=True, color=ORANGE, size=29)
    d.line(tx+10, ty, 555, ty, color="#94a3b8", width=1.5,
           extra='stroke-dasharray="5 5"')
    d.line(px+length+10, py, 555, py, color="#94a3b8", width=1.5,
           extra='stroke-dasharray="5 5"')
    d.arrow(540, py, 540, ty, kind="motion")
    d.text(568, 228, "x", math=True, color=ORANGE, size=28)
    d.text(325, 500, r"Spring unstretched at $\theta=0$", size=19)
    d.text(325, 539, r"For small angles: $x\approx R\theta$", size=24)

    qx, qy = 720, 260
    d.line(qx, qy, qx+300, qy, width=6)
    d.circle(qx, qy, 6, fill=INK)
    d.path(f'M{qx} {qy+7} L{qx-16} {qy+30} H{qx+16} Z')
    d.ground(qx-32, qx+32, qy+33)
    d.text(qx-30, qy-13, "O", math=True, size=25)
    d.line(qx, qy+15, qx, 365, color="#94a3b8", width=1.5)
    d.arrow(qx, 365, qx+300, 365, kind="ink", both=True)
    d.text(870, 397, "R", math=True, size=29)
    d.arrow(qx+300, qy, qx+300, 365)
    d.text(1045, 325, r"F_{\mathrm{spring}}\approx-kx", anchor="start",
           color=BLUE, math=True, size=25)
    d.path(f'M{qx} {qy-80} A80 80 0 0 1 {qx+80} {qy}', color=BLUE,
           extra='marker-end="url(#force)"')
    d.text(775, 133, "Clockwise restoring moment", size=18, color=BLUE)
    d.text(880, 435, r"M_{\mathrm{spring}}\approx R(-kx)",
           color=BLUE, math=True, size=28)
    d.text(880, 482, r"\approx-kR^2\theta", color=BLUE, math=True, size=30)
    d.text(600, 586, r"One $R$ converts angle to extension; the other $R$ is the force's moment arm.", size=21)
    d.save("modeling-spring-rotating-arm.svg")


def spring_between_masses():
    d = Drawing(1050, 485, "A spring between two moving masses",
                "Masses m1 and m2 are connected by a single spring of stiffness k. Their displacements x1 and x2 are measured to the right from separate equilibrium references. The depicted case has x2 greater than x1, so the spring's extension increases by x2 minus x1. It pulls mass 1 to the right and mass 2 to the left with equal force magnitudes.")
    d.text(525, 38, "One spring between two moving masses", size=25)
    for ref, current, label in [(180, 240, "x₁"), (610, 730, "x₂")]:
        d.line(ref, 160, ref, 370, color="#94a3b8", width=1.5,
               extra='stroke-dasharray="6 5"')
        d.line(current, 160, current, 205, color="#94a3b8", width=1.5)
        d.arrow(ref, 135, current, 135, kind="motion")
        d.text((ref+current)/2, 112, label, color=ORANGE, math=True, size=28)
        d.text(ref, 394, f"{label} = 0", size=20, math=True)
    d.rect(240, 215, 110, 95)
    d.rect(730, 215, 110, 95)
    d.text(295, 273, "m₁", math=True, size=30)
    d.text(785, 273, "m₂", math=True, size=30)
    d.spring(350, 255, 730, 255, amplitude=12)
    d.text(540, 218, "k", math=True, size=28)
    d.arrow(350, 290, 460, 290)
    d.arrow(730, 290, 620, 290)
    d.text(415, 350, "F₁ = +k(x₂−x₁)", color=BLUE, math=True, size=25)
    d.text(710, 350, "F₂ = −k(x₂−x₁)", color=BLUE, math=True, size=25)
    d.arrow(900, 100, 995, 100, kind="motion")
    d.text(947, 80, "+x", color=ORANGE, math=True, size=24)
    d.text(525, 435, r"Change in spring extension: $\Delta=x_2-x_1$", size=25)
    d.text(525, 468, r"For $x_2>x_1$, the spring pulls the masses toward each other.", size=19)
    d.save("modeling-spring-two-masses.svg")


def spring_types():
    d = Drawing(1100, 440, "Linear and torsional restoring springs",
                "Left: a linear spring connects a fixed wall to a body displaced to the right of its equilibrium position; its restoring force points left. Right: a torsional spring connects a fixed support to a rotating body; positive angle is counterclockwise and the restoring torque is clockwise.")
    d.text(275, 38, "Linear spring", size=25)
    d.text(825, 38, "Torsional spring", size=25)

    d.wall(60, 180, 325)
    d.spring(60, 245, 370, 245)
    d.rect(370, 200, 90, 95)
    d.text(415, 253, "Body", size=20)
    d.text(210, 215, "k", math=True, size=28)
    d.line(290, 150, 290, 307, color="#94a3b8", width=1.5,
           extra='stroke-dasharray="6 5"')
    d.line(370, 150, 370, 192, color="#94a3b8", width=1.5)
    d.arrow(290, 130, 370, 130, kind="motion")
    d.text(330, 105, "x > 0", color=ORANGE, math=True, size=25)
    d.text(290, 332, "x = 0", size=20, math=True)
    d.arrow(370, 280, 265, 280)
    d.text(275, 365, "F_spring = −kx", color=BLUE, math=True, size=25)
    d.text(275, 407, "A positive extension gives a restoring force to the left.", size=17)

    cx, cy = 825, 240
    d.circle(cx, cy, 62, fill="#dbeafe")
    d.wall(690, 185, 295)
    d.line(690, cy, cx-32, cy, color="#15803d")
    coil = []
    for j in range(180):
        angle = pi + 4*pi*j/179
        radius = 9 + 23*j/179
        coil.append((cx+radius*cos(angle), cy+radius*sin(angle)))
    d.path("M" + " L".join(f'{x:.2f} {y:.2f}' for x, y in coil),
           color="#15803d", width=2.5)
    d.line(cx-9, cy, cx, cy, color="#15803d")
    d.line(cx, cy, cx+155, cy, color="#94a3b8", width=1.5,
           extra='stroke-dasharray="6 5"')
    d.line(cx, cy, cx+115*cos(pi/3), cy-115*sin(pi/3), width=4)
    d.circle(cx, cy, 4, fill=INK)
    d.path(f'M{cx+135} {cy} A135 135 0 0 0 {cx+135*cos(pi/3):.2f} {cy-135*sin(pi/3):.2f}',
           color=ORANGE, extra='marker-end="url(#motion)"')
    d.text(985, 165, "θ > 0", color=ORANGE, math=True, size=25)
    d.text(1025, 248, "θ = 0", size=20, math=True)
    d.path(f'M{cx+85*cos(pi/3):.2f} {cy-85*sin(pi/3):.2f} A85 85 0 0 1 {cx+85} {cy}',
           color=BLUE, extra='marker-end="url(#force)"')
    d.text(748, 217, "k_θ", color="#15803d", math=True, size=27)
    d.text(690, 320, "Fixed end", size=17)
    d.text(825, 320, "Rotating body", size=17)
    d.text(825, 365, "M_spring = −k_θ θ", color=BLUE, math=True, size=25)
    d.text(825, 407, "A positive rotation gives a clockwise restoring torque.", size=17)
    d.save("modeling-linear-torsional-springs.svg")


def pendulum():
    d = Drawing(900, 390, "Pendulum with a torsional spring",
                "A pendulum of length ell pivots at a fixed point, with angular displacement theta measured counterclockwise from downward vertical. A torsional spring and an applied torque act at the pivot. Gravity acts downward at the mass.")
    px, py, length, theta = 390, 95, 210, 0.42
    bx, by = px+length*sin(theta), py+length*cos(theta)
    d.ground(320,460,65)
    d.line(px,65,px,py)
    d.line(px,py,px,330,color="#94a3b8",width=1.5,extra='stroke-dasharray="6 5"')
    # A torsional spring is represented by a small spiral about the pivot.
    pts=[]
    for j in range(180):
        angle=j/179*4*pi
        r=6+18*j/179
        pts.append((px+r*cos(angle),py+r*sin(angle)))
    d.path("M"+" L".join(f'{x:.2f} {y:.2f}' for x,y in pts),color="#15803d",width=2)
    d.line(px,py,bx,by,width=4)
    d.circle(bx,by,24,fill="#dbeafe")
    d.circle(px,py,4,fill=INK)
    d.text(bx,by+7,"m",math=True)
    d.arrow(bx,by+25,bx,by+85)
    d.text(bx+25,by+65,"mg",anchor="start",color=BLUE,math=True)
    d.text(450,190,"ℓ",math=True,size=30)
    d.path(f'M{px} {py+75} A75 75 0 0 0 {px+75*sin(theta):.2f} {py+75*cos(theta):.2f}',color=ORANGE)
    d.text(409,205,"θ",color=ORANGE,math=True,size=28)
    d.path(f'M{px+55} {py} A55 55 0 0 0 {px} {py-55}',color=BLUE,
           extra='marker-end="url(#force)"')
    d.text(495,68,"τ(t)",color=BLUE,math=True)
    d.text(270,110,r"k_\theta",color="#15803d",math=True)
    d.text(235,140,"Torsional spring",size=18)
    d.text(700,165,"$I$: inertia about pivot",size=20)
    d.text(700,202,r"$\theta=0$: hanging equilibrium",size=18)
    d.text(700,239,"Positive torque is counterclockwise",size=17)
    d.save("modeling-pendulum.svg")


def beam():
    d=Drawing(1000,370,"An elastic beam as an equivalent spring",
              "A cantilever beam of length L carries a tip mass m and bends downward under a tip force. The same static tip stiffness is represented by a vertical mass and spring with k equivalent equal to 3 E I b divided by L cubed.")
    d.text(235,38,"Elastic cantilever",size=24)
    d.wall(60,75,210)
    d.line(60,120,390,120,color="#94a3b8",extra='stroke-dasharray="6 5"')
    d.path('M60 120 C170 120 300 140 390 175',width=9,color="#0e7490")
    d.rect(360,160,60,45)
    d.text(390,190,"m",math=True)
    d.arrow(390,205,390,275)
    d.text(420,255,"F",color=BLUE,math=True)
    d.arrow(455,120,455,175,kind="motion")
    d.text(475,155,"x",color=ORANGE,math=True)
    d.arrow(65,85,385,85,kind="ink",both=True)
    d.text(225,75,"L",math=True)
    d.text(230,315,"Flexural rigidity: $EI_b$",size=21)
    d.arrow(520,170,605,170,kind="ink")
    d.text(560,145,"Equivalent",size=18)
    d.text(800,38,"Lumped spring model",size=24)
    d.ground(720,880,75)
    d.spring(800,75,800,210)
    d.rect(750,210,100,55)
    d.text(800,247,"m",math=True)
    d.arrow(800,265,800,315)
    d.text(825,305,"F",color=BLUE,math=True)
    d.line(865,170,960,170,color="#94a3b8",width=1.5,extra='stroke-dasharray="5 5"')
    d.line(865,210,960,210,color="#94a3b8",width=1.5,extra='stroke-dasharray="5 5"')
    d.arrow(915,170,915,210,kind="motion")
    d.text(938,199,"x",color=ORANGE,math=True)
    d.text(710,157,"k_eq",math=True)
    d.text(675,342,r"k_{\mathrm{eq}}=\frac{3EI_b}{L^3}",size=23,math=True)
    d.save("modeling-equivalent-beam.svg")


def elastic_members():
    d = Drawing(1100, 1350, "Static stiffnesses of elastic members",
                "Five configurations in table order: an axially loaded bar fixed at one end; a cantilever with a transverse tip force; a simply supported beam with a midspan force; a beam fixed at both ends with a midspan force; and a fixed-guided beam with a transverse force at the guided end. Blue arrows show applied forces, orange single-headed arrows show displacement at the load, and dashed gray lines show undeformed positions. Deflections are exaggerated.")
    d.text(550, 38, "Elastic members: supports, loading, and displacement", size=25)
    d.text(550, 73, "Dashed gray: undeformed position. Deflections exaggerated.", size=19)
    gray = "#94a3b8"

    def reference(x1, y1, x2, y2):
        d.line(x1, y1, x2, y2, color=gray, width=1.5,
               extra='stroke-dasharray="6 5"')

    def right_wall(x, y):
        d.line(x, y-30, x, y+45)
        for offset in range(-24, 44, 16):
            d.line(x, y+offset, x+10, y+offset+9, width=1.3)

    def simple_support(x, y, roller=False):
        d.path(f'M{x} {y} L{x-18} {y+25} H{x+18} Z', fill="#e2e8f0")
        if roller:
            d.circle(x-10, y+31, 5, fill="#f8fafc")
            d.circle(x+10, y+31, 5, fill="#f8fafc")
        d.ground(x-30, x+30, y+(39 if roller else 28))

    configurations = [
        ("(a) Axially loaded bar — one end fixed", r"\frac{EA}{L}", "Axial rigidity: $EA$"),
        ("(b) Cantilever — transverse tip force", r"\frac{3EI_b}{L^3}", "Free end can rotate"),
        ("(c) Simply supported — midspan force", r"\frac{48EI_b}{L^3}", "Pin and roller allow end rotation"),
        ("(d) Both ends fixed — midspan force", r"\frac{192EI_b}{L^3}", "Both end slopes are zero"),
        ("(e) Fixed–guided — transverse end force", r"\frac{12EI_b}{L^3}", "Guided end translates; no rotation"),
    ]
    for i, (title, stiffness, note) in enumerate(configurations):
        top = 115+240*i
        y = top+45
        left, right, delta = 100, 610, 65
        d.text(55, top, title, anchor="start", size=23)
        d.text(875, y+53, r"k_{\mathrm{eq}}=\frac{F}{x}="+stiffness,
               math=True, size=30)
        d.text(875, y+105, note, size=18)

        if i == 0:
            # The undeformed length ends before the displaced, loaded face.
            original_end = right-delta
            d.wall(left, y-35, y+40)
            d.rect(left, y-11, right-left, 22, fill="#dbeafe")
            reference(original_end, y-24, original_end, y+35)
            d.arrow(right, y, right+90, y)
            d.text(right+65, y+30, "F", math=True, color=BLUE, size=26)
            d.arrow(original_end, y-30, right, y-30, kind="motion")
            d.text((original_end+right)/2, y-42, "x", math=True, color=ORANGE, size=26)
            length_end = original_end
        else:
            reference(left, y, right+90, y)
            if i in (1, 3, 4):
                d.wall(left, y-30, y+45)
            if i == 2:
                simple_support(left, y)
                simple_support(right, y, roller=True)
            if i == 3:
                right_wall(right, y)

            points = []
            for j in range(81):
                s = j/80
                if i == 1:
                    shape = s*s*(3-s)/2
                elif i == 2:
                    t = min(s, 1-s)
                    shape = t*(3-4*t*t)
                elif i == 3:
                    t = min(s, 1-s)
                    shape = 12*t*t-16*t*t*t
                else:
                    shape = 3*s*s-2*s*s*s
                points.append((left+(right-left)*s, y+delta*shape))
            d.path("M"+" L".join(f"{px:.2f} {py:.2f}" for px, py in points), width=6)

            load_x = (left+right)/2 if i in (2, 3) else right
            displacement_x = load_x+85
            if i == 4:
                # A rigid carriage runs between vertical rails, keeping the end slope zero.
                for rail in (right+8, right+66):
                    d.line(rail, y-18, rail, y+124, width=3)
                d.rect(right, y+delta-21, 42, 42, fill="#dbeafe")
                for cy in (y+delta-12, y+delta+12):
                    d.circle(right+50, cy, 7, fill="#f8fafc")
                displacement_x = right+105
            force_start = y+delta+(24 if i == 4 else 3)
            d.arrow(load_x, force_start, load_x, force_start+54)
            d.text(load_x-24, force_start+43, "F", math=True, color=BLUE, size=26)
            reference(load_x+8, y+delta, displacement_x+9, y+delta)
            reference(displacement_x-12, y, displacement_x+9, y)
            d.arrow(displacement_x, y, displacement_x, y+delta, kind="motion")
            d.text(displacement_x+23, y+delta/2+8, "x", math=True, color=ORANGE, size=26)
            length_end = right

        for end in (left, length_end):
            d.line(end, y+137, end, y+165, color=gray, width=1)
        d.arrow(left, y+153, length_end, y+153, kind="ink", both=True)
        length_label_x = left+(length_end-left)*(0.25 if i in (2, 3) else 0.5)
        d.text(length_label_x, y+141, "L", math=True, size=25)
        if i < 4:
            d.line(55, top+215, 1045, top+215, color="#cbd5e1", width=1)
    d.text(550, 1324, r"$x$ is measured at the applied force; $L$ is the undeformed member length.", size=21)
    d.save("modeling-elastic-member-stiffnesses.svg")


def beam_and_spring():
    d = Drawing(1200, 700, "A beam and spring supporting a mass",
                "Left: a fixed cantilever of length L and flexural rigidity E I b supports a mass m through a spring k2 attached at its tip. Right: the beam is replaced by stiffness k1, in series with k2. An optional spring k3, drawn dashed green in both panels, connects the beam-tip junction to a fixed support and acts in parallel with k1. Orange arrows show downward beam-tip displacement xb and mass displacement x from static equilibrium. The extension of k2 is x minus xb, and an applied force u acts downward on the mass.")
    d.text(300, 40, "Beam and spring", size=26)
    d.text(910, 40, "Equivalent spring network", size=26)
    gray = "#94a3b8"
    green = "#15803d"

    def reference(x1, x2, y):
        d.line(x1, y, x2, y, color=gray, width=1.5,
               extra='stroke-dasharray="6 5"')

    def ceiling(x1, x2, y):
        d.line(x1, y, x2, y)
        for x in range(x1+8, x2, 16):
            d.line(x, y, x-9, y-11, width=1.3)

    def optional_spring(x, y1, y2):
        d.parts.append('<g stroke-dasharray="6 5">')
        start = len(d.parts)
        d.spring(x, y1, x, y2)
        d.parts[start] = d.parts[start].replace(f'stroke="{INK}"', f'stroke="{green}"')
        d.parts.append('</g>')
        d.text(x+28, (y1+y2)/2, "k_3", anchor="start", color=green, math=True, size=28)
        d.text(x+28, (y1+y2)/2+25, "optional", anchor="start", color=green, size=17)

    d.wall(65, 160, 270)
    d.path('M65 200 C185 200 305 201 420 205', color=gray, width=2,
           extra='stroke-dasharray="6 5"')
    d.path('M65 200 C185 200 305 217 420 245', width=7)
    d.text(225, 285, r"EI_b,\ L", math=True, size=28)
    ceiling(365, 475, 95)
    optional_spring(420, 95, 245)
    d.circle(420, 245, 4, fill=INK)
    d.spring(420, 245, 420, 435, amplitude=12)
    d.text(454, 327, "k_2", anchor="start", math=True, size=29)
    d.rect(365, 435, 110, 70)
    d.text(420, 479, "m", math=True, size=31)
    reference(420, 550, 205)
    reference(420, 518, 245)
    d.arrow(510, 205, 510, 245, kind="motion")
    d.text(537, 235, "x_b", math=True, color=ORANGE, size=27)
    reference(365, 570, 355)
    reference(480, 570, 435)
    d.arrow(550, 355, 550, 435, kind="motion")
    d.text(577, 407, "x", math=True, color=ORANGE, size=29)
    d.arrow(420, 505, 420, 565)
    d.text(450, 553, "u(t)", math=True, color=BLUE, size=28)

    d.line(635, 80, 635, 580, color="#cbd5e1", width=1)
    ceiling(795, 1085, 95)
    d.spring(835, 95, 835, 245, amplitude=12)
    d.text(800, 172, "k_1", anchor="end", math=True, size=29)
    optional_spring(1015, 95, 245)
    d.line(820, 245, 1030, 245, width=4)
    d.circle(925, 245, 4, fill=INK)
    d.spring(925, 245, 925, 435, amplitude=12)
    d.text(960, 327, "k_2", anchor="start", math=True, size=29)
    d.rect(870, 435, 110, 70)
    d.text(925, 479, "m", math=True, size=31)
    reference(1040, 1150, 205)
    reference(1040, 1150, 245)
    d.arrow(1120, 205, 1120, 245, kind="motion")
    d.text(1150, 235, "x_b", math=True, color=ORANGE, size=27)
    reference(870, 1140, 355)
    reference(985, 1140, 435)
    d.arrow(1120, 355, 1120, 435, kind="motion")
    d.text(1150, 407, "x", math=True, color=ORANGE, size=29)
    d.arrow(925, 505, 925, 565)
    d.text(955, 553, "u(t)", math=True, color=BLUE, size=28)
    d.text(850, 610, r"k_1=\frac{3EI_b}{L^3}", math=True, size=29)
    d.text(300, 610, r"Extension of $k_2$: $x-x_b$", size=24)
    d.text(600, 652, "Dashed gray: static equilibrium. Orange: positive downward displacement.", size=21)
    d.text(600, 681, "Dashed green: additional spring used in the second part of the example.", size=19, color=green)
    d.save("modeling-beam-spring-mass.svg")


def two_beams_and_springs():
    d = Drawing(1200, 940, "Two cantilever beams and three springs supporting a mass",
                "Left: spring k1 hangs from the ceiling to the tip of cantilever beam 1, spring k2 connects that tip to the tip of cantilever beam 2 below, and spring k3 connects the second tip to mass m. Both beams are clamped to a fixed wall at their left ends. Right: beam 1 is replaced by stiffness kb1 connecting the first junction to ground, and beam 2 by stiffness kb2 connecting the second junction to ground. Orange arrows indicate downward displacements x1, x2, and x from static equilibrium; a blue arrow indicates the applied mass force u.")
    d.text(300, 40, "Two beams and three springs", size=25)
    d.text(930, 40, "Equivalent spring network", size=25)
    gray = "#94a3b8"

    def ceiling(x1, x2, y):
        d.line(x1, y, x2, y)
        for x in range(x1+8, x2, 16):
            d.line(x, y, x-9, y-11, width=1.3)

    def displacement(x, start, end, label, guide_start):
        for y in (start, end):
            d.line(guide_start, y, x+12, y, color=gray, width=1.5,
                   extra='stroke-dasharray="6 5"')
        d.arrow(x, start, x, end, kind="motion")
        d.text(x+23, (start+end)/2+10, label, anchor="start",
               math=True, size=28, color=ORANGE)

    ceiling(365, 475, 95)
    d.spring(420, 95, 420, 245, amplitude=12)
    d.text(455, 168, "k_1", anchor="start", math=True, size=29)
    for i, root_y, tip_y in [(1, 200, 245), (2, 420, 485)]:
        d.wall(65, root_y-35, root_y+65)
        d.path(f'M65 {root_y} C185 {root_y} 305 {root_y+1} 420 {root_y+5}',
               color=gray, width=2, extra='stroke-dasharray="6 5"')
        # A cubic with zero clamp slope represents the exaggerated static shape.
        delta = tip_y-root_y
        d.path(f'M65 {root_y} C185 {root_y} 305 {root_y+delta/2} 420 {tip_y}', width=7)
        d.circle(420, tip_y, 4, fill=INK)
        d.text(240, tip_y+48, rf"E_{i}I_{{b,{i}}},\ L_{i}", math=True, size=27)
        d.text(210, tip_y+80, f"Beam {i}", size=20)
        displacement(530, root_y+5, tip_y, f"x_{i}", 425)
    d.spring(420, 245, 420, 485, amplitude=12)
    d.text(455, 360, "k_2", anchor="start", math=True, size=29)
    d.spring(420, 485, 420, 675, amplitude=12)
    d.text(455, 590, "k_3", anchor="start", math=True, size=29)
    d.rect(365, 675, 110, 70)
    d.text(420, 719, "m", math=True, size=31)
    displacement(550, 575, 675, "x", 480)
    d.arrow(420, 745, 420, 805)
    d.text(450, 790, "u(t)", math=True, color=BLUE, size=28)

    d.line(640, 80, 640, 815, color="#cbd5e1", width=1)
    ceiling(715, 1120, 95)
    for x, label in [(760, "k_1"), (915, "k_{b,1}")]:
        d.spring(x, 95, x, 245, amplitude=12)
        d.text(x-30, 168, label, anchor="end", math=True, size=28)
    d.line(745, 245, 930, 245, width=4)
    d.circle(840, 245, 4, fill=INK)
    d.spring(840, 245, 840, 485, amplitude=12)
    d.text(875, 360, "k_2", anchor="start", math=True, size=29)
    d.spring(1070, 95, 1070, 485, amplitude=12)
    d.text(1100, 340, "k_{b,2}", anchor="start", math=True, size=28)
    d.line(825, 485, 1085, 485, width=4)
    d.circle(840, 485, 4, fill=INK)
    d.spring(840, 485, 840, 675, amplitude=12)
    d.text(875, 590, "k_3", anchor="start", math=True, size=29)
    d.rect(785, 675, 110, 70)
    d.text(840, 719, "m", math=True, size=31)
    displacement(1140, 205, 245, "x_1", 1090)
    displacement(1140, 425, 485, "x_2", 1090)
    displacement(1140, 575, 675, "x", 900)
    d.arrow(840, 745, 840, 805)
    d.text(870, 790, "u(t)", math=True, color=BLUE, size=28)
    d.text(900, 855, r"k_{b,i}=\frac{3E_iI_{b,i}}{L_i^3},\quad i=1,2", math=True, size=29)
    d.text(300, 853, "Both beams are fixed at their left ends.", size=20)
    d.text(600, 902, "Dashed gray: static equilibrium. Orange: positive downward displacement.", size=21)
    d.text(600, 930, "Beam inertia is neglected; the beam-tip junctions are massless.", size=20)
    d.save("modeling-two-beams-springs-mass.svg")


def networks():
    d=Drawing(1050,500,"Series, parallel, and mixed spring networks",
              "Three massless spring networks connect a fixed support to an applied force: k1 and k2 in parallel; k1 and k2 in series; and k1 and k3 in parallel followed by k2 in series. Rigid massless junctions are shown as horizontal bars.")
    for x,title in [(175,"Parallel"),(525,"Series"),(875,"Mixed")]:
        d.text(x,35,title,size=25)
        d.ground(x-105,x+105,70)
    for x,k in [(120,"k₁"),(230,"k₂")]:
        d.spring(x,70,x,300)
        d.text(x-23,180,k,anchor="end",math=True)
    d.line(105,300,245,300,width=4)
    d.arrow(175,300,175,375)
    d.text(200,363,"F",color=BLUE,math=True)
    d.text(175,430,r"k_{\mathrm{eq}}=k_1+k_2",math=True,size=24)
    d.spring(525,70,525,185)
    d.circle(525,185,4,fill=INK)
    d.spring(525,185,525,300)
    d.text(490,135,"k₁",math=True)
    d.text(490,250,"k₂",math=True)
    d.arrow(525,300,525,375)
    d.text(550,363,"F",color=BLUE,math=True)
    d.text(525,430,r"\frac{1}{k_{\mathrm{eq}}}=\frac{1}{k_1}+\frac{1}{k_2}",math=True,size=23)
    for x,k in [(825,"k₁"),(925,"k₃")]:
        d.spring(x,70,x,185)
        d.text(x-22,135,k,anchor="end",math=True)
    d.line(810,185,940,185,width=4)
    d.spring(875,185,875,300)
    d.text(838,250,"k₂",math=True)
    d.arrow(875,300,875,375)
    d.text(900,363,"F",color=BLUE,math=True)
    d.text(875,426,r"\frac{1}{k_{\mathrm{eq}}}=\frac{1}{k_1+k_3}+\frac{1}{k_2}",math=True,size=20)
    d.text(525,478,"Only massless junctions may be eliminated by these static combinations.",size=19)
    d.save("modeling-spring-networks.svg")


def flywheel():
    d=Drawing(1100,610,"Coupled flywheel and translating mass",
              "A fixed-axis flywheel of radius R and inertia I carries a no-slip cable. The cable's left end connects through a spring k to ground; its right end connects through a spring k to a translating mass m. Positive rotation is counterclockwise, and mass displacement x and force u are downward. Separate incremental-force diagrams show the two restoring torques and the mass forces.")
    d.text(250,38,"Mechanical model",size=25)
    d.text(790,38,"Incremental forces",size=25)
    cx,cy,R=235,170,85
    d.circle(cx,cy,R,fill="#e0f2fe")
    d.circle(cx,cy,5,fill=INK)
    d.text(cx-23,cy+30,"I",math=True,size=28)
    d.text(cx+12,cy+56,"Fixed axle",size=16)
    d.arrow(cx,cy,cx+60,cy-60,kind="ink")
    d.text(cx+16,cy-38,"R",math=True)
    d.path(f'M{cx+110} {cy} A110 110 0 0 0 {cx-30} {cy-106}',color=ORANGE,
           extra='marker-end="url(#motion)"')
    d.text(cx+100,cy-90,"θ",color=ORANGE,math=True,size=28)
    for x in (150,320):
        d.line(x,170,x,270)
        d.spring(x,270,x,370)
    d.line(150,370,150,430)
    d.ground(100,200,430)
    d.line(320,370,320,420)
    d.rect(270,420,100,60)
    d.text(320,460,"m",math=True,size=28)
    d.text(120,330,"k",math=True)
    d.text(350,330,"k",math=True)
    d.arrow(320,480,320,550)
    d.text(345,532,"u(t)",color=BLUE,math=True)
    d.arrow(420,430,420,520,kind="motion")
    d.text(445,483,"x",color=ORANGE,math=True)
    d.text(250,590,r"Cable motion at the rim: $R\theta$",size=21)

    d.circle(755,180,65)
    d.circle(755,180,4,fill=INK)
    d.text(755,220,"I",math=True,size=27)
    d.arrow(690,180,690,90)
    d.text(672,122,"kRθ",anchor="end",color=BLUE,math=True)
    d.arrow(820,180,820,285)
    d.text(845,245,"k(x+Rθ)",anchor="start",color=BLUE,math=True)
    d.rect(710,405,90,60)
    d.text(755,444,"m",math=True,size=27)
    d.arrow(755,405,755,325)
    d.text(785,350,"k(x+Rθ)",anchor="start",color=BLUE,math=True)
    d.arrow(755,465,755,540)
    d.text(785,520,"u(t)",anchor="start",color=BLUE,math=True)
    d.text(805,590,"Gravity and preload removed at equilibrium",size=18)
    d.save("modeling-flywheel-mass.svg")


def quarter_car():
    d=Drawing(1100,630,"Quarter-car suspension model and free-body diagrams",
              "A chassis mass m moves vertically with displacement y and a wheel mass mw moves with displacement z. A suspension spring k and damper b connect the masses in parallel. Tire stiffness kw connects the wheel to the road, whose displacement u is prescribed. Upward is positive. Incremental free-body diagrams show suspension force Fs upward on the chassis and downward on the wheel, and tire force Ft upward on the wheel.")
    d.text(250,37,"Quarter-car model",size=25)
    d.text(790,37,"Incremental force diagrams",size=25)
    d.rect(150,90,200,75)
    d.text(250,138,"m",math=True,size=29)
    d.spring(200,165,200,310)
    d.damper(300,165,310)
    d.text(170,242,"k",math=True)
    d.text(338,242,"b",math=True)
    d.rect(190,310,120,65,fill="#dcfce7")
    d.text(250,352,"m_w",math=True,size=27)
    d.spring(250,375,250,490)
    d.text(210,439,"k_w",math=True)
    d.ground(140,355,490)
    for x,y,label in [(400,165,"y"),(400,375,"z"),(400,490,"u(t)")]:
        d.arrow(x,y,x,y-65,kind="motion")
        d.text(x+22,y-25,label,anchor="start",color=ORANGE,math=True)
    d.text(250,548,"Prescribed road displacement",size=20)
    d.text(250,578,"All coordinates measured from equilibrium",size=17)

    d.rect(695,150,140,65)
    d.text(765,192,"m",math=True,size=29)
    d.arrow(765,150,765,75)
    d.text(800,112,"F_s",anchor="start",color=BLUE,math=True)
    d.rect(705,365,120,65,fill="#dcfce7")
    d.text(765,408,"m_w",math=True,size=27)
    d.arrow(735,430,735,510)
    d.text(710,490,"F_s",anchor="end",color=BLUE,math=True)
    d.arrow(795,365,795,285)
    d.text(825,315,"F_t",anchor="start",color=BLUE,math=True)
    d.text(785,565,"F_s = k(z−y) + b(ż−ẏ)",size=24,math=True)
    d.text(785,601,"F_t = k_w(u−z)",size=24,math=True)
    d.save("modeling-quarter-car.svg")


if __name__ == "__main__":
    viscous_damping()
    spring_on_rotating_arm()
    spring_between_masses()
    spring_types()
    pendulum()
    beam()
    elastic_members()
    beam_and_spring()
    two_beams_and_springs()
    networks()
    flywheel()
    quarter_car()
    print("Generated twelve Modeling chapter schematics.")
