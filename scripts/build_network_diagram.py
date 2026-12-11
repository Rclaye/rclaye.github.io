"""Build the Clixx multi-AZ network diagram in AWS reference-architecture style.

Icons come from the official AWS Architecture Icons package (Icon-package_07312026), embedded inline
so the diagram is one self-contained SVG. Layout reflects CLIXX_ECS_PIPELINE/instances/*.tf.
Usage: python3 build_network_diagram.py <icon_package_dir> <out.svg>
"""
import re, sys, pathlib

PKG = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
ICONS = {
    "cloud": "Architecture-Group-Icons_07312026/AWS-Cloud_32.svg",
    "region": "Architecture-Group-Icons_07312026/Region_32.svg",
    "vpc": "Architecture-Group-Icons_07312026/Virtual-private-cloud-VPC_32.svg",
    "pub": "Architecture-Group-Icons_07312026/Public-subnet_32.svg",
    "priv": "Architecture-Group-Icons_07312026/Private-subnet_32.svg",
    "asg": "Architecture-Group-Icons_07312026/Auto-Scaling-group_32.svg",
    "users": "Resource-Icons_07312026/Res_General-Icons/Res_48_Light/Res_Users_48_Light.svg",
    "r53": "Architecture-Service-Icons_07312026/Arch_Networking-Content-Delivery/48/Arch_Amazon-Route-53_48.svg",
    "igw": "Resource-Icons_07312026/Res_Networking-Content-Delivery/Res_Amazon-VPC_Internet-Gateway_48.svg",
    "nat": "Resource-Icons_07312026/Res_Networking-Content-Delivery/Res_Amazon-VPC_NAT-Gateway_48.svg",
    "nlb": "Resource-Icons_07312026/Res_Networking-Content-Delivery/Res_Elastic-Load-Balancing_Network-Load-Balancer_48.svg",
    "router": "Resource-Icons_07312026/Res_Networking-Content-Delivery/Res_Amazon-VPC_Router_48.svg",
    "eip": "Resource-Icons_07312026/Res_Compute/Res_Amazon-EC2_Elastic-IP-Address_48.svg",
    "ec2": "Resource-Icons_07312026/Res_Compute/Res_Amazon-EC2_Instance_48.svg",
    "task": "Resource-Icons_07312026/Res_Containers/Res_Amazon-Elastic-Container-Service_Task_48.svg",
    "rds": "Architecture-Service-Icons_07312026/Arch_Databases/48/Arch_Amazon-RDS_48.svg",
}
INK, MUTED = "#232F3E", "#5F6B7A"
C = {"cloud": "#242F3E", "region": "#00A4A6", "vpc": "#8C4FFF", "pub": "#7AA116", "priv": "#00A4A6",
     "asg": "#ED7100", "az": "#00A4A6", "flow": "#232F3E", "out": "#7AA116", "admin": "#D45B07"}

def load(path):
    t = (PKG / path).read_text()
    vb = re.search(r'viewBox="([^"]+)"', t).group(1)
    inner = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    inner = re.sub(r'\s(id|xml:space)="[^"]*"', "", inner)
    return vb, inner.strip()
SYM = {k: load(v) for k, v in ICONS.items()}

parts = []
def add(s): parts.append(s)
def icon(k, x, y, s=48):
    vb, inner = SYM[k]
    add(f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="{vb}">{inner}</svg>')
HALO = ' stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round" paint-order="stroke"'
def text(x, y, s, size=13, color=INK, weight=400, anchor="middle", halo=True):
    lines = s.split("\n")
    for i, line in enumerate(lines):
        add(f'<text x="{x}" y="{y + i * (size + 3)}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}"{HALO if halo else ""}>{line}</text>')
def node(k, cx, y, label, s=48, sub=None):
    icon(k, cx - s / 2, y, s)
    text(cx, y + s + 16, label, 12.5, INK, 600)
    if sub: text(cx, y + s + 16 + 15 * (label.count("\n") + 1), sub, 11.5, MUTED)
def group(k, x, y, w, h, label, color, dashed=False, fill="none", iconsize=26):
    dash = ' stroke-dasharray="6 5"' if dashed else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="1.6"{dash}/>')
    if k:
        icon(k, x, y, iconsize)
        text(x + iconsize + 8, y + 18, label, 13, color if k not in ("cloud",) else INK, 600, "start")
    else:
        text(x + w / 2, y + 20, label, 13, color, 600)
def arrow(d, color=C["flow"], dashed=False, w=2):
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    mid = {C["flow"]: "a", C["out"]: "g", C["admin"]: "o"}[color]
    add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{dash} marker-end="url(#{mid})"/>')
def badge(n, x, y, color=INK):
    add(f'<circle cx="{x}" cy="{y}" r="11" fill="{color}"/>')
    text(x, y + 4.5, str(n), 12, "#FFFFFF", 700, halo=False)

W, H = 1600, 995
# ---------------------------------------------------------------- groups
group("cloud", 200, 20, 1380, 955, "AWS Cloud", C["cloud"], iconsize=32)
group("region", 340, 70, 1225, 890, "Region · us-east-1", C["region"], dashed=True)
group("vpc", 420, 115, 1130, 830, "Clixx VPC · 4 subnet tiers × 2 Availability Zones", C["vpc"])
AZ = [(565, "Availability Zone A"), (1060, "Availability Zone B")]
AZW = 475
for x, lab in AZ:
    group(None, x, 160, AZW, 770, lab, C["az"], dashed=True)

ROWS = [  # (key, label, y, h)
    ("pub", "Public subnet", 195, 165),
    ("priv", "Private app subnet", 375, 175),
    ("priv", "Private DB subnet", 565, 150),
    ("priv", "Private Oracle subnet", 730, 130),
]
SUB_FILL = {"pub": "#F2F8E9", "priv": "#E6F6F7"}
for i, (k, lab, y, h) in enumerate(ROWS):
    for j, (x, _) in enumerate(AZ):
        group(k, x + 14, y, AZW - 28, h, f'{lab} {"AB"[j]}' if "reserved" not in lab else lab,
              C[k], fill=SUB_FILL[k], iconsize=24)

# ---------------------------------------------------------------- outside the VPC
node("users", 105, 330, "Shoppers", 56)
node("r53", 270, 170, "Route 53", 48, "DNS record")
icon("igw", 1028, 91, 48); text(1084, 112, "Internet gateway", 12.5, INK, 600, "start")

# ---------------------------------------------------------------- public subnets
AX, BX = 565 + AZW / 2, 1060 + AZW / 2
for cx, n in ((AX - 120, "A"), (BX - 120, "B")):
    node("nat", cx, 238, f"NAT gateway {n}", 44, "+ Elastic IP")
    icon("eip", cx + 26, 268, 22)
node("ec2", AX + 125, 238, "Bastion host", 44, "SSH from admin CIDRs")
node("nlb", 1052, 238, "Network Load", 52)
text(1052, 323, "Balancer", 12.5, INK, 600); text(1052, 338, "internet-facing", 11.5, MUTED)

# ---------------------------------------------------------------- private app (ECS on ASG)
group("asg", 600, 412, 920, 128, "ECS capacity provider · Auto Scaling group (1–3 × t3.large)", C["asg"], dashed=True, iconsize=24)
for cx, n in ((AX, "A"), (BX, "B")):
    node("ec2", cx - 60, 448, "ECS container", 40)
    text(cx - 60, 521, "instance", 12.5, INK, 600)
    node("task", cx + 55, 448, "Clixx task", 40, "WordPress")

# ---------------------------------------------------------------- data tiers
node("rds", AX, 598, "RDS MySQL", 48, "primary")
node("rds", BX, 598, "RDS MySQL", 48, "standby (Multi-AZ)")
add(f'<path d="M{AX + 30} 622 L{BX - 30} 622" stroke="{C["region"]}" stroke-width="2" stroke-dasharray="4 4" fill="none"/>')
text((AX + BX) / 2, 614, "synchronous replication", 11.5, MUTED)
node("ec2", AX, 765, "Oracle DB instance", 44)
text(BX, 805, "no instance in AZ B", 12, MUTED)

# ---------------------------------------------------------------- route tables
for cx, n in ((AX, "A"), (BX, "B")):
    icon("router", cx - 150, 878, 34)
    text(cx - 108, 891, f"Private route table {n}", 12.5, INK, 600, "start")
    text(cx - 108, 907, f"0.0.0.0/0 → NAT gateway {n} (same AZ)", 11.5, MUTED, 400, "start")
icon("router", 440, 878, 34); text(482, 891, "Public route table", 12.5, INK, 600, "start")
text(482, 907, "0.0.0.0/0 → IGW", 11.5, MUTED, 400, "start")

# ---------------------------------------------------------------- flows
arrow("M 135 345 C 190 300 210 220 240 200")            # 1 DNS
badge(1, 188, 262)
arrow("M 140 352 C 170 150 190 97 320 97 L 1022 97")            # 2 inbound to IGW
badge(2, 600, 97)
arrow("M 1052 141 L 1052 232")                                   # IGW -> NLB
arrow(f"M 1052 352 L 1052 392 L {AX + 55} 392 L {AX + 55} 444")   # 3 NLB -> tasks
arrow(f"M 1052 392 L {BX + 55} 392 L {BX + 55} 444")
badge(3, 1052, 372)
arrow(f"M {AX + 55} 525 L {AX + 55} 560 L {AX + 28} 560 L {AX + 28} 596")   # 4 task -> RDS
badge(4, AX + 72, 556)
arrow(f"M {AX - 180} 448 L {AX - 180} 262 L {AX - 146} 262", C["out"], dashed=True)   # 5 private -> NAT (same AZ)
arrow(f"M {BX - 180} 448 L {BX - 180} 262 L {BX - 146} 262", C["out"], dashed=True)
arrow(f"M {AX - 96} 250 L {AX - 72} 250 L {AX - 72} 150 L 1030 150 L 1036 140", C["out"], dashed=True)   # NAT -> IGW
arrow(f"M {BX - 96} 250 L {BX - 72} 250 L {BX - 72} 150 L 1074 150 L 1068 140", C["out"], dashed=True)
badge(5, AX - 180, 367, C["out"])
arrow(f"M {AX + 125} 330 L {AX + 125} 404", C["admin"], dashed=True, w=1.8)   # 6 bastion -> private hosts
badge(6, AX + 125, 372, C["admin"])
text(AX + 109, 357, "SSH to private hosts", 11.5, C["admin"], 600, "end")
badge(6, AX + 125, 372, C["admin"])

defs = "".join(
    f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
    for i, c in (("a", C["flow"]), ("g", C["out"]), ("o", C["admin"])))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
       f'aria-labelledby="t d" font-family="\'Amazon Ember\',\'Helvetica Neue\',Arial,sans-serif">'
       '<title id="t">Clixx multi-AZ VPC on AWS</title>'
       '<desc id="d">AWS Cloud, region us-east-1, one VPC across two Availability Zones with six subnet tiers each: '
       'public subnets with NAT gateways, a bastion host and an internet-facing Network Load Balancer; private app '
       'subnets with an ECS Auto Scaling group; private DB subnets with RDS MySQL Multi-AZ; an Oracle instance; '
       'per-AZ private route tables to the NAT gateway in the same AZ.</desc>'
       f'<defs>{defs}</defs><rect width="{W}" height="{H}" fill="#FFFFFF"/>' + "".join(parts) + "</svg>\n")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(svg)
print(OUT, len(svg) // 1024, "KB")
