import xarray as xr
ds = xr.open_dataset("/home/lm3/projects/ClimaX/dataset/2025datathon/2023-1/9277b7ff91748f0827fc7b65ac3cb532.nc")

print(ds)               # 看整体信息
print(ds.t2m.shape)     # (8760, 32, 64)
print(ds.t2m.units)     # 'K'
import pdb;pdb.set_trace()
# 取第一帧 (2011-01-01 00:00 UTC) 并画图
ds.t2m.isel(time=0).plot()
