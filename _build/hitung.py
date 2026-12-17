import geopandas as gpd, numpy as np, json, libpysal, esda, mapclassify as mc, spreg
g = gpd.read_file("data/jatim_2025.shp")
print(g.crs, g.shape); print(g.head(3)[["KODE","KABKOTA","MISKIN","IPM"]])
w = libpysal.weights.Queen.from_dataframe(g, use_index=False)
print("islands", w.islands, "mean nb", w.mean_neighbors, "min", w.min_neighbors, "max", w.max_neighbors)
w.transform = "r"
H = {}
y = g.MISKIN.values; x = g.IPM.values
for v in ["MISKIN","IPM"]:
    z = g[v].values
    np.random.seed(2026); m = esda.Moran(z, w, permutations=999)
    H["moran_"+v] = dict(I=m.I, EI=m.EI, z_sim=m.z_sim, p_sim=m.p_sim, mean_sim=m.EI_sim, sd_sim=m.seI_sim, z_norm=m.z_norm, p_norm=m.p_norm)
    lm = esda.Moran_Local(z, w, permutations=999, seed=2026)
    sig = lm.p_sim < 0.05
    lab = np.where(~sig, "ns", np.select([lm.q==1,lm.q==2,lm.q==3,lm.q==4],["HH","LH","LL","HL"],"ns"))
    H["lisa_"+v] = dict(lab=lab.tolist(), p=lm.p_sim.tolist(), Ii=lm.Is.tolist())
    zs = (z-z.mean())/z.std()
    H["lagz_"+v] = (w.sparse @ zs).tolist(); H["z_"+v] = zs.tolist()
    H["q5_"+v] = dict(bins=mc.Quantiles(z,k=5).bins.tolist(), yb=mc.Quantiles(z,k=5).yb.tolist())
    nb = mc.NaturalBreaks(z,k=5, initial=50) if False else mc.FisherJenks(z,k=5)
    H["nb_"+v] = dict(bins=nb.bins.tolist(), yb=nb.yb.tolist())
    bx = mc.BoxPlot(z, hinge=1.5)
    H["box_"+v] = dict(bins=bx.bins.tolist(), yb=bx.yb.tolist())
    print(v, H["moran_"+v])
ols = spreg.OLS(y.reshape(-1,1), x.reshape(-1,1), w=w, spat_diag=True, moran=True, name_y="MISKIN", name_x=["IPM"], name_w="jatim_q")
print(ols.summary)
lag = spreg.ML_Lag(y.reshape(-1,1), x.reshape(-1,1), w=w, name_y="MISKIN", name_x=["IPM"], name_w="jatim_q")
err = spreg.ML_Error(y.reshape(-1,1), x.reshape(-1,1), w=w, name_y="MISKIN", name_x=["IPM"], name_w="jatim_q")
print(lag.summary); print(err.summary)
H["ols"] = dict(b=ols.betas.flatten().tolist(), se=ols.std_err.tolist(), t=[a[0] for a in ols.t_stat], p=[a[1] for a in ols.t_stat], r2=ols.r2, ar2=ols.ar2, F=ols.f_stat[0], Fp=ols.f_stat[1], ll=ols.logll, aic=ols.aic, sc=ols.schwarz, jb=list(ols.jarque_bera.values()), bp=list(ols.breusch_pagan.values()), koenker=list(ols.koenker_bassett.values()), white=list(ols.white.values()) if hasattr(ols,'white') and ols.white else None, mi=list(ols.moran_res), lme=list(ols.lm_error), lml=list(ols.lm_lag), rlme=list(ols.rlm_error), rlml=list(ols.rlm_lag), sarma=list(ols.lm_sarma), cn=ols.mulColli, sig2=ols.sig2ML if hasattr(ols,'sig2ML') else None, n=ols.n)
H["lag"] = dict(b=lag.betas.flatten().tolist(), se=lag.std_err.tolist(), z=[a[0] for a in lag.z_stat], p=[a[1] for a in lag.z_stat], pr2=lag.pr2, ll=lag.logll, aic=lag.aic, sc=lag.schwarz)
H["err"] = dict(b=err.betas.flatten().tolist(), se=err.std_err.tolist(), z=[a[0] for a in err.z_stat], p=[a[1] for a in err.z_stat], pr2=err.pr2, ll=err.logll, aic=err.aic, sc=err.schwarz)
d = g[["KODE","KABKOTA","MISKIN","IPM"]].copy()
H["data"] = d.to_dict("records")
H["nbr"] = {int(k): v for k,v in w.neighbors.items()}
H["card"] = [len(w.neighbors[i]) for i in range(len(g))]
json.dump(H, open("hasil.json","w"), default=float, indent=0)
