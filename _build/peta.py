import geopandas as gpd, json, numpy as np
g = gpd.read_file("data/jatim_2025.shp")
g = g.to_crs(32749)
g["geometry"] = g.geometry.simplify(900)
minx, miny, maxx, maxy = g.total_bounds
W = 760; s = W/(maxx-minx); H = (maxy-miny)*s
def path(geom):
    polys = [geom] if geom.geom_type=="Polygon" else list(geom.geoms)
    out=[]
    for p in polys:
        if p.area < 2e6: continue
        c = np.array(p.exterior.coords)
        xs = (c[:,0]-minx)*s; ys = (maxy-c[:,1])*s
        out.append("M"+"L".join(f"{x:.1f},{y:.1f}" for x,y in zip(xs,ys))+"Z")
    return "".join(out)
P = [path(x) for x in g.geometry]
cent = [((pt.x-minx)*s, (maxy-pt.y)*s) for pt in g.geometry.representative_point()]
json.dump({"w":W,"h":round(H,1),"d":P,"c":[[round(a,1),round(b,1)] for a,b in cent]}, open("geom.json","w"))
print(W, H, sum(len(p) for p in P))
