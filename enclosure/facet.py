"""Ion S3 / Facet A3 RC3. All lengths in mm. PCB top z=0, antenna at left.
Manufacturing model contains the two polymer parts only. Run with CadQuery 2.8.
"""
from dataclasses import dataclass
import math
import cadquery as cq

@dataclass(frozen=True)
class ModelParameters:
    board_width:float=65.
    board_height:float=60.
    pcb:float=1.6
    body_clearance:float=.55
    antenna_extension:float=6.9
    wall:float=1.8
    floor:float=1.8
    roof:float=1.6
    base_z:float=-7.6
    lid_z:float=6.8
    seam:float=-1.6
    post_radius:float=2.15
    bolt_diameter:float=2.45
    nut_flats:float=4.4
    nut_depth:float=2.0
    edge_break:float=.4
    build_size:float=100.

holes=((7.8,6.6),(57.2,6.6),(57.2,53.4),(7.8,53.4))
def feature_manifest(p):
    return dict(mounts=holes,display_and_touch=(21.35,6.88,56.9,37.08),
                edge_access=(11.2,51.15),microphone=(54.6,32.55),
                piezo=(31.55,45.36),column_spacing=49.4,row_spacing=46.8)
def box(x,y,X,Y,z,Z,r=0):
    a=cq.Workplane('XY',origin=((x+X)/2,-(y+Y)/2,z)).box(X-x,Y-y,Z-z,centered=(True,True,False))
    return (a.edges('|Z').fillet(r) if r else a).val()
def disk(x,y,r,z,Z):return cq.Solid.makeCylinder(r,Z-z,(x,-y,z))
def taper(x,y,r,R,z,Z):return cq.Solid.makeCone(r,R,Z-z,(x,-y,z))
def hull(p,g,z,Z):
    # Offset the faceted edge. Give the antenna its own insulated bay.
    d=9+g*(1-math.sqrt(2)); w=p.board_width;h=p.board_height
    left=-g-p.antenna_extension
    pts=[(d,-g),(w-d,-g),(w+g,d),(w+g,h-d),(w-d,h+g),(d,h+g),(-g,h-d),(-g,48+g*.4142),(left,41.1+g*.4142),(left,18.9-g*.4142),(-g,12-g*.4142),(-g,d)]
    return cq.Workplane('XY',origin=(0,0,z)).polyline([(x,-y) for x,y in pts]).close().extrude(Z-z).edges('|Z').fillet(2.25).val()
def build_model(p=ModelParameters()):
    z=p.base_z;t=p.lid_z;seam=p.seam;g=p.body_clearance;w=p.wall;a=z+p.floor;b=t-p.roof
    A=hull(p,g+w,z,seam);B=hull(p,g+w,seam,t)
    A=cq.Workplane(obj=A).faces('<Z').edges().chamfer(p.edge_break).val().cut(hull(p,g,a,1))
    B=cq.Workplane(obj=B).faces('>Z').edges().chamfer(p.edge_break).val().cut(hull(p,g,-3,b))
    # Open the side to the seam. No suspended bridge over the connectors.
    A=A.cut(box(64,11.2,71,51.15,-2.8,2))
    B=B.cut(box(64,11.2,71,51.15,-4,b+.02))
    # A shallow scallop on the slider side gives a nail access to the actuator.
    B=B.cut(box(61.0,23.85,72,33.65,0,11,2))
    for x,y in holes:
        low=taper(x,y,3.55,p.post_radius,a-.1,a+1.6).fuse(disk(x,y,p.post_radius,a+1.59,-p.pcb))
        high=disk(x,y,2.45,0,b+.1)
        A=A.fuse(low);B=B.fuse(high)
        pilot=disk(x,y,p.bolt_diameter/2,z-1,t+1)
        pocket=cq.Workplane('XY',origin=(x,-y,z-.5)).polygon(6,p.nut_flats*2/math.sqrt(3)).extrude(p.nut_depth+.5).val()
        A=A.cut(pocket).cut(pilot)
        B=B.cut(pilot).cut(taper(x,y,p.bolt_diameter/2,p.bolt_diameter/2+.35,t-.35,t))
    # Combined key and connector openings. Two long socket slots expose both socket rows.
    holes2=[(9.94,1.12,55.06,5.24,.86),(9.94,53.5,55.06,58.88,1.12),
            (11.05,4.0,19.75,13.4,1.3),(1.85,9.72,19.65,20.7,3.1),
            (1.85,39.3,19.65,50.0,3.1),(9.72,47.2,19.65,52.06,1.3),
            (21.35,6.88,56.9,37.08,2.7),(41.05,38.30,53.55,49.55,1.05)]
    for x,y,X,Y,r in holes2:B=B.cut(box(x,y,X,Y,2,t+1,r))
    # USB overmould relief. The main window also clears the top microphone port.
    B=B.cut(box(62.8,11.2,70,25,0,b+.45))
    for j,length in enumerate([6,10,12,10,6]):
        x=31.55+(j-2)*2.42
        B=B.cut(box(x-.68,45.36-length/2,x+.68,45.36+length/2,2,t+1,.665))
    # Coulomb C+ vent in the radio bay. All details have open cores.
    x,y=6.55,30
    arc=disk(x,y,7.15,2,t+1).cut(disk(x,y,4.55,1,t+2))
    wedge=cq.Workplane('XY',origin=(0,0,1)).polyline([(x,-y),(x+9,-y+12),(x+9,-y-12)]).close().extrude(t+2).val()
    B=B.cut(arc.cut(wedge))
    B=B.cut(box(x+2,y-.98,x+8.0,y+.98,2,t+1)).cut(box(x+4.02,y-3,x+5.98,y+3,2,t+1))
    # Seven cooling slots on the underside, sheltered by the board.
    for j in range(7):
        x=23.5+3*j;length=16-2*abs(j-3)
        A=A.cut(box(x-.8,30-length/2,x+.8,30+length/2,z-1,a+1,.78))
    parts={'tray':A.clean(),'face':B.clean()}
    assembly=cq.Assembly(name='Ion-S3-Facet')
    for k,v in parts.items():
        assert v.isValid() and len(v.Solids())==1 and v.Volume()>0
        assembly.add(v,name=k,color=cq.Color('#15151C' if k=='tray' else '#FF492D'))
    return parts,assembly
from pathlib import Path
import json
def measurements(parts,p):
    out={'units':{'length':'mm','volume':'mm^3'},'design_parameter':vars(p),'derived_parameter':feature_manifest(p),'geometry':{}}
    for name,v in parts.items():
        b=v.BoundingBox()
        out['geometry'][name]=dict(size=[round(z,3) for z in (b.xlen,b.ylen,b.zlen)],volume=round(v.Volume(),2),solid_count=len(v.Solids()))
        assert b.xlen<p.build_size and b.ylen<p.build_size and v.isValid() and all(s.wrapped.Closed()for s in v.Shells())
    assert parts['tray'].intersect(parts['face']).Volume()<1e-6
    return out
if __name__=='__main__':
    out=Path('build');out.mkdir(exist_ok=True)
    p=ModelParameters();parts,assembly=build_model(p)
    m=measurements(parts,p)
    for k,v in parts.items():
        f=v.translate((0,0,-p.base_z)) if k=='tray' else v.rotate((0,0,0),(1,0,0),180).translate((0,0,p.lid_z))
        q=f.BoundingBox()
        f=f.translate((-q.xmin,-q.ymin,0))
        path=out/(k+'.step')
        f.exportStep(str(path))
        export=cq.importers.importStep(str(path)).val()
        assert export.isValid() and len(export.Solids())==1 and abs(export.Volume()-v.Volume())<.01 and abs(export.BoundingBox().zmin)<1e-5
    assembly.export(str(out/'assembly.step'))
    (out/'dimensions.json').write_text(json.dumps(m,indent=2)+'\n')
    print(m['geometry'])
