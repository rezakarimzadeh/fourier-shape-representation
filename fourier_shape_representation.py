import numpy as np
import matplotlib.pyplot as plt
from svgpathtools import svg2paths2
from matplotlib.animation import FuncAnimation, PillowWriter

def load_and_sample_svg(svg_file, M=2000):
    paths, _, _ = svg2paths2(svg_file)
    path = max(paths, key=lambda p: p.length())

    ts = np.linspace(0, 1, M, endpoint=False)
    z = np.array([path.point(t) for t in ts])

    # SVG y-down → math y-up, center, normalize
    z = z.real - 1j * z.imag
    z = z - np.mean(z)
    z = z / np.max(np.abs(z))
    return z


def fourier_coefficients(z_samples, K):
    M = len(z_samples)
    C = np.fft.fft(z_samples) / M
    freq = (np.fft.fftfreq(M) * M).astype(int)

    keep = np.abs(freq) <= K
    ks = freq[keep]
    cks = C[keep]
    return ks, cks


def draw_fourier_svg(z_samples, ks, cks, max_point):
    t = np.linspace(0, 2 * np.pi, max_point, endpoint=False)
    z_hat = np.zeros(max_point, dtype=complex)

    theta = np.linspace(0, 2 * np.pi, 300)

    for n in range(max_point):
        vectors = cks * np.exp(1j * ks * t[n])
        z_hat[n] = np.sum(vectors)

        centers = np.concatenate(([0j], np.cumsum(vectors)[:-1]))

        plt.figure(figsize=(6, 6))
        plt.plot(z_samples.real, z_samples.imag, "k--", lw=1)
        plt.plot(z_hat.real[: n + 1], z_hat.imag[: n + 1], "b", lw=2)

        plt.quiver(
            centers.real,
            centers.imag,
            vectors.real,
            vectors.imag,
            angles="xy",
            scale_units="xy",
            scale=1,
        )

        for c, r in zip(centers, np.abs(cks)):
            circle = c + r * np.exp(1j * theta)
            plt.plot(circle.real, circle.imag, "g:", lw=0.5)

        plt.axis("equal")
        plt.axis("off")
    plt.show()


def draw_fourier_svg_gif(z_samples, ks, cks, max_point, gif_name="fourier.gif"):
    t = np.linspace(0, 2*np.pi, max_point, endpoint=False)
    z_hat = np.zeros(max_point, dtype=complex)
    theta = np.linspace(0, 2*np.pi, 300)

    radii = np.abs(cks)
    n_terms = len(cks)

    fig, ax = plt.subplots(figsize=(6, 6), dpi=150)
    ax.plot(z_samples.real, z_samples.imag, "k--", lw=0.1)

    line, = ax.plot([], [], "b", lw=2)

    # IMPORTANT: initialize quiver with the correct number of arrows (not empty)
    zeros = np.zeros(n_terms)
    quiv = ax.quiver(zeros, zeros, zeros, zeros, angles="xy", scale_units="xy", scale=1)

    circle_lines = [ax.plot([], [], "g:", lw=0.5)[0] for _ in range(n_terms)]

    ax.axis("equal")
    ax.axis("off")

    def update(n):

        vectors = cks * np.exp(1j * ks * t[n])
        z_hat[n] = np.sum(vectors)

        centers = np.concatenate(([0j], np.cumsum(vectors)[:-1]))

        # path
        line.set_data(z_hat.real[:n+1], z_hat.imag[:n+1])

        # quiver: update positions and arrow components (sizes now match n_terms)
        quiv.set_offsets(np.c_[centers.real, centers.imag])
        quiv.set_UVC(vectors.real, vectors.imag)

        # circles
        for cl, c0, r in zip(circle_lines, centers, radii):
            circ = c0 + r * np.exp(1j * theta)
            cl.set_data(circ.real, circ.imag)

        return [line, quiv, *circle_lines]

    anim = FuncAnimation(fig, update, frames=max_point, interval=1, blit=False)
    anim.save(gif_name, writer=PillowWriter(fps=50))
    plt.close(fig)


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Fourier Shape Representation from SVG")
    parser.add_argument("svg_file", type=str, help="Path to the SVG file")
    parser.add_argument("--M", type=int, default=2000, help="Number of samples from SVG")
    parser.add_argument("--K", type=int, default=500, help="Number of Fourier coefficients to keep")
    parser.add_argument("--max_point", type=int, default=500, help="Number of points in the animation")
    parser.add_argument("--gif_name", type=str, default="outputs/fourier_output.gif", help="Output GIF file name")
    args = parser.parse_args()
    z_samples = load_and_sample_svg(args.svg_file, args.M)
    ks, cks = fourier_coefficients(z_samples, args.K)
    draw_fourier_svg_gif(z_samples, ks, cks, args.max_point, gif_name=args.gif_name)

if __name__ == "__main__":
    main()