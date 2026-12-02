import math
from ndgcode import NextDraw

nd = NextDraw()
nd.interactive()
nd.options.units = 2          # mm
nd.connect()

n = 120
for i, s in enumerate([20, 40, 60, 80, 100]):
    nd.options.speed_pendown = s
    nd.update()
    cx = 10 + i * 50
    nd.draw_path([[cx + 20*math.cos(2*math.pi*k/n), 100 + 20*math.sin(2*math.pi*k/n)]
                  for k in range(n + 1)])

nd.disconnect()