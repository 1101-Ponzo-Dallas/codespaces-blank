import numpy as np, math, matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.animation import FFMpegWriter
from scipy.interpolate import splprep, splev

def make_flythrough(latlon, elev_m, mp4_path):
    lat0, lon0 = latlon[0]
    m_per_deg_lat = 111320.0
    m_per_deg_lon = 111320.0*math.cos(math.radians(lat0))
    xy = np.c_[ (np.array([p[1] for p in latlon])-lon0)*m_per_deg_lon,
                (np.array([p[0] for p in latlon])-lat0)*m_per_deg_lat ]
    # smooth route
    tck,_ = splprep([xy[:,0], xy[:,1], elev_m], s=0)
    u = np.linspace(0,1,300)
    xs, ys, zs = splev(u, tck)

    # toy terrain
    X,Y = np.meshgrid(np.linspace(xs.min()-250, xs.max()+250, 160),
                      np.linspace(ys.min()-250, ys.max()+250, 160))
    Z = zs.min()-50 + 0.25*(Y-Y.min()) + 10*np.sin(X/150)*np.cos(Y/170)

    fig = plt.figure(figsize=(7,5))
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X,Y,Z, alpha=0.55, linewidth=0)
    line, = ax.plot([],[],[], 'k', lw=3)
    dot, = ax.plot([],[],[], 'ro', ms=5)
    ax.set_xlabel('East (m)'); ax.set_ylabel('North (m)'); ax.set_zlabel('Elevation (m)')
    ax.set_title('3D Flythrough')

    def init():
        ax.view_init(elev=25, azim=-60)
        return line,dot
    def animate(i):
        n=i+2
        line.set_data(xs[:n], ys[:n]); line.set_3d_properties(zs[:n])
        dot.set_data([xs[n-1]],[ys[n-1]]); dot.set_3d_properties([zs[n-1]])
        ax.view_init(elev=22+3*np.sin(i/40), azim=-60+0.5*i)
        return line,dot

    ani = animation.FuncAnimation(fig, animate, init_func=init, frames=len(xs)-1, interval=30, blit=True)
    ani.save(mp4_path, writer=FFMpegWriter(fps=24, bitrate=1800))
    plt.close(fig)