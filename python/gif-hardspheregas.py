"""Run the 3D hard-sphere gas simulation and save stable PNG/GIF frames.

Install dependencies:
    python -m pip install numpy matplotlib pillow

Matplotlib's usetex setting below also requires a working LaTeX installation
with amsmath and amssymb (normally included in a standard LaTeX distribution).

Run:
    python run_simulation.py
"""
from pathlib import Path
import shutil

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import FuncNorm
from matplotlib.ticker import AutoMinorLocator, MultipleLocator
from PIL import Image

from hardspheregas import HardSphereGas3D


# Apply the requested typography before creating any figures.
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman"],
    "text.latex.preamble": r"""
        \usepackage{amsmath}
        \usepackage{amssymb}
    """,
})


# --------------------------- User-adjustable settings ------------------------
N_PARTICLES = 10_000
PARTICLE_RADIUS = 0.01
TIME_STEP = 0.001
INITIAL_VELOCITY_MODE = "uniform"   # "random" or "uniform"
INITIAL_VELOCITY_VALUE = 1.0       # speed in random mode; common +x speed in uniform mode
BOX_SIZE = 1.0
N_STEPS = 5_000
SAVE_EVERY = 20
MAX_RENDER_PARTICLES = 5_000       # physics uses every particle; only this many are drawn
HISTOGRAM_BINS = 45
SEED = 7

# Fixed 3D camera: these values are deliberately not changed between frames.
CAMERA_ELEVATION = 24
CAMERA_AZIMUTH = -55

# A perceptually uniform sequential map, used for both particles and histogram bars.
COLORMAP = "hot"

DPI=60
OUTPUT = Path("../gifs")
FRAME_DIR = OUTPUT / "maxwell-boltzmann-frames"
GIF_NAME = OUTPUT / "maxwell_boltzmann_3d.gif"
GIF_FRAME_DURATION_MS = 100
# -----------------------------------------------------------------------------


def maxwell_speed_pdf(speed, temperature):
    """3D Maxwell speed probability density for m = k_B = 1."""
    speed = np.asarray(speed, dtype=float)
    if temperature <= 0.0:
        return np.zeros_like(speed)
    return (
        4.0 * np.pi * (1.0 / (2.0 * np.pi * temperature)) ** 1.5
        * speed**2
        * np.exp(-speed**2 / (2.0 * temperature))
    )


def add_grid_and_ticks(ax, x_major, x_minor, y_major=None, y_minor=None):
    """Apply consistent major/minor ticks and the requested grid styling."""
    ax.xaxis.set_major_locator(MultipleLocator(x_major))
    ax.xaxis.set_minor_locator(MultipleLocator(x_minor))
    if y_major is not None:
        ax.yaxis.set_major_locator(MultipleLocator(y_major))
        ax.yaxis.set_minor_locator(AutoMinorLocator(2) if y_minor is None
                                   else MultipleLocator(y_minor))
    ax.grid(which="major", color="#CCCCCC", linestyle="-", linewidth=0.3)
    ax.grid(which="minor", color="#CCCCCC", linestyle="-", linewidth=0.3)


def create_figure(gas, render_indices):
    """Create the figure and artists once; reuse them for every animation frame.

    The final equilibrium temperature is fixed by the initial total kinetic
    energy because the model's particle and wall collisions are elastic.
    """
    temperature_final = gas.temperature
    if temperature_final <= 0.0:
        raise ValueError(
            "The initial kinetic temperature is zero; a Maxwell speed peak "
            "cannot be defined. Use a nonzero INITIAL_VELOCITY_VALUE."
        )

    # The 3D Maxwell speed distribution has its maximum at v_mp = sqrt(2 T).
    peak_speed = np.sqrt(2.0 * temperature_final)

    analytical_peak_height = float(maxwell_speed_pdf(peak_speed, temperature_final))
    histogram_ymax = 1.6 * analytical_peak_height

    cmap = plt.get_cmap(COLORMAP)

    vmax = 4.0 * peak_speed

    # Construct a lookup table for the Maxwell CDF.
    speed_lut = np.linspace(0.0, vmax, 16385)
    pdf_lut = maxwell_speed_pdf(speed_lut, temperature_final)

    cdf_lut = np.zeros_like(speed_lut)
    cdf_lut[1:] = np.cumsum(
        0.5 * (pdf_lut[1:] + pdf_lut[:-1]) * np.diff(speed_lut)
    )
    cdf_lut /= cdf_lut[-1]

    # Forward and inverse transformations.
    def cdf_forward(v):
        return np.interp(v, speed_lut, cdf_lut)
    
    def cdf_inverse(p):
        return np.interp(p, cdf_lut, speed_lut)
    
    norm = FuncNorm(
        (cdf_forward, cdf_inverse),
        vmin=0.0,
        vmax=vmax,
        clip=True
    )

    bins = np.linspace(0.0, vmax, HISTOGRAM_BINS + 1)
    bin_centres = 0.5 * (bins[:-1] + bins[1:])
    bar_colours = cmap(norm(bin_centres))

    fig = plt.figure(figsize=(12.0, 5.4))
    # Explicit axes positions avoid frame-to-frame layout changes.
    ax = fig.add_axes([0.045, 0.12, 0.43, 0.78], projection="3d")
    axh = fig.add_axes([0.57, 0.16, 0.37, 0.70])

    positions = gas.positions[render_indices]
    particle_speeds = gas.speeds[render_indices]
    scatter = ax.scatter(
        positions[:, 0], positions[:, 1], positions[:, 2],
        c=particle_speeds,
        cmap=cmap,
        norm=norm,
        s=5,
        alpha=0.9,
        depthshade=False,
        linewidths=0,
    )

    # Fixed limits, aspect ratio, projection and camera orientation are essential
    # for an animation without apparent camera/scale jumps.
    ax.set_xlim3d(0.0, gas.box_size)
    ax.set_ylim3d(0.0, gas.box_size)
    ax.set_zlim3d(0.0, gas.box_size)
    ax.set_autoscale_on(False)
    ax.set_box_aspect((1.0, 1.0, 1.0))
    ax.set_proj_type("ortho")
    ax.view_init(elev=CAMERA_ELEVATION, azim=CAMERA_AZIMUTH)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.set_zlabel(r"$z$")
    ax.set_title("Particle positions")
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_major_locator(MultipleLocator(gas.box_size / 5.0))
        axis.set_minor_locator(MultipleLocator(gas.box_size / 10.0))
    ax.grid(which="major", color="#CCCCCC", linestyle="-", linewidth=0.3)
    ax.grid(which="minor", color="#CCCCCC", linestyle="-", linewidth=0.3)

    # colorbar = fig.colorbar(scatter, ax=ax, fraction=0.045, pad=0.06, shrink=0.78)
    # colorbar.set_label(r"Particle speed, $v$")
    # colorbar.set_ticks(np.linspace(0.0, vmax, 6))

    # Histogram bins and both axis limits remain identical for every frame.
    counts, _ = np.histogram(gas.speeds, bins=bins)
    histogram = counts / (gas.n * np.diff(bins))
    bars = axh.bar(
        bins[:-1], histogram, width=np.diff(bins), align="edge",
        color=bar_colours, edgecolor="none", linewidth=0.0,
    )
    speed_grid = np.linspace(0.0, vmax, 500)
    analytical_line, = axh.plot(
        speed_grid,
        maxwell_speed_pdf(speed_grid, temperature_final),
        color="black",
        linewidth=1.7,
        label=r"Theoretical equilibrium distribution",
        zorder=4,
    )
    #axh.set_xlim(0.0, vmax)
    #axh.set_ylim(0.0, 1.5)
    axh.set_xlim(0.0, vmax)
    axh.set_ylim(0.0, histogram_ymax)
    axh.set_autoscale_on(False)
    axh.set_xlabel(r"Speed")
    axh.set_ylabel(r"Probability density")
    axh.set_title("Speed distribution")
    axh.legend(loc="upper right", frameon=False)
    axh.set_axisbelow(True)
    # add_grid_and_ticks(
    #     axh,
    #     x_major=peak_speed,
    #     x_minor=peak_speed / 2.0,
    #     y_major=analytical_peak_height / 4.0,
    # )
    add_grid_and_ticks(
        axh,
        x_major=0.5,
        x_minor=0.1,
        y_major=0.25,
        y_minor=0.05,
    )

    # time_title = fig.suptitle(
    #     rf"3D hard-sphere gas: $N={gas.n:,}$, $t={gas.time:.3f}$",
    #     y=0.97,
    # )
    time_title = fig.suptitle(
        rf"3D hard-sphere gas: $N={gas.n:g}$ particles",
        y=0.97,
    )
    return {
        "fig": fig,
        "ax": ax,
        "axh": axh,
        "scatter": scatter,
        "bars": bars,
        "time_title": time_title,
        "bins": bins,
        "bar_colours": bar_colours,
        "vmax": vmax,
        "histogram_ymax": histogram_ymax,
        "temperature_final": temperature_final,
        "peak_speed": peak_speed,
        "analytical_peak_height": analytical_peak_height,
        "norm": norm,
        "cmap": cmap,
        "render_indices": render_indices,
    }


def update_figure(gas, artists):
    """Update data only; preserve axes, camera, colour scale and layout."""
    indices = artists["render_indices"]
    positions = gas.positions[indices]
    speeds = gas.speeds

    artists["scatter"]._offsets3d = (
        positions[:, 0], positions[:, 1], positions[:, 2]
    )
    artists["scatter"].set_array(speeds[indices])

    counts, _ = np.histogram(speeds, bins=artists["bins"])
    histogram = counts / (gas.n * np.diff(artists["bins"]))
    for rectangle, height in zip(artists["bars"], histogram):
        rectangle.set_height(float(height))

    # artists["time_title"].set_text(
    #     rf"3D hard-sphere gas: $N={gas.n:,}$, $t={gas.time:.3f}$"
    # )

def save_gif(frame_paths, gif_path):
    """Create a GIF using a palette representative of all frames."""
    if not frame_paths:
        raise RuntimeError("No PNG frames were generated.")

    rgb_frames = [Image.open(p).convert("RGB") for p in frame_paths]

    try:
        # Construct a contact sheet from representative frames.
        sample_indices = np.linspace(
            0, len(rgb_frames) - 1,
            min(len(rgb_frames), 100),
            dtype=int
        )

        thumb_size = (360, 162)
        ncols = 8
        nrows = int(np.ceil(len(sample_indices) / ncols))

        sheet = Image.new(
            "RGB",
            (ncols * thumb_size[0], nrows * thumb_size[1]),
            "white"
        )

        for k, idx in enumerate(sample_indices):
            thumb = rgb_frames[idx].copy()
            thumb.thumbnail(thumb_size, Image.Resampling.LANCZOS)

            x = (k % ncols) * thumb_size[0]
            y = (k // ncols) * thumb_size[1]

            sheet.paste(thumb, (x, y))
            thumb.close()

        # Derive one palette from the complete animation.
        palette = sheet.quantize(
            colors=256,
            method=Image.Quantize.MEDIANCUT
        )
        sheet.close()

        gif_frames = [
            frame.quantize(
                palette=palette,
                dither=Image.Dither.FLOYDSTEINBERG
            )
            for frame in rgb_frames
        ]

        gif_frames[0].save(
            gif_path,
            save_all=True,
            append_images=gif_frames[1:],
            duration=GIF_FRAME_DURATION_MS,
            loop=0,
            optimize=False,
            disposal=2
        )

        for frame in gif_frames:
            frame.close()
        palette.close()

    finally:
        for frame in rgb_frames:
            frame.close()
    

def main():
    OUTPUT.mkdir(exist_ok=True)
    if FRAME_DIR.exists():
        shutil.rmtree(FRAME_DIR)
    FRAME_DIR.mkdir()

    gas = HardSphereGas3D(
        n_particles=N_PARTICLES,
        radius=PARTICLE_RADIUS,
        dt=TIME_STEP,
        initial_velocity_mode=INITIAL_VELOCITY_MODE,
        initial_velocity=INITIAL_VELOCITY_VALUE,
        box_size=BOX_SIZE,
        seed=SEED,
    )
    rng = np.random.default_rng(SEED)
    n_draw = min(gas.n, MAX_RENDER_PARTICLES)
    render_indices = np.sort(rng.choice(gas.n, n_draw, replace=False))

    print(f"Particles: {gas.n:,}")
    print(f"Initial kinetic temperature: {gas.temperature:.5f}")
    print(f"Initial kinetic energy: {gas.kinetic_energy:.6f}")
    print(f"Initial momentum: {gas.momentum}")

    artists = create_figure(gas, render_indices)
    frame_number = 0
    last_saved_step = 0
    for step, time, _, _ in gas.run(N_STEPS, sample_every=SAVE_EVERY):
        update_figure(gas, artists)
        frame_path = FRAME_DIR / f"frame_{frame_number:05d}.png"
        artists["fig"].savefig(frame_path, dpi=DPI)
        frame_number += 1
        last_saved_step = step
        if frame_number % 10 == 0:
            print(f"Saved frame {frame_number} at t={time:.3f}")

    # Ensure the GIF and static figure include the exact final simulation state,
    # even when N_STEPS is not divisible by SAVE_EVERY.
    if last_saved_step != gas.steps or frame_number == 0:
        update_figure(gas, artists)
        frame_path = FRAME_DIR / f"frame_{frame_number:05d}.png"
        artists["fig"].savefig(frame_path, dpi=DPI)
        frame_number += 1

    # Save the last side-by-side state as a static figure as well.
    final_state_path = OUTPUT / "final_state.png"
    artists["fig"].savefig(final_state_path, dpi=220)
    plt.close(artists["fig"])

    frame_paths = sorted(FRAME_DIR.glob("frame_*.png"))
    save_gif(frame_paths, GIF_NAME)

    print(f"Final temperature: {gas.temperature:.5f}")
    print(f"Final kinetic energy: {gas.kinetic_energy:.6f}")
    print(f"Final momentum: {gas.momentum}")
    print(f"GIF: {GIF_NAME}")
    print(f"Final figure: {final_state_path}")
    print(f"Frames: {FRAME_DIR}")


if __name__ == "__main__":
    main()
