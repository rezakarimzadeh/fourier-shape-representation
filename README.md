# Fourier SVG Epicycles (SVG → Fourier → GIF)

This project takes an SVG outline and shows how it can be reconstructed using a finite number of rotating vectors, based on the Fourier series.

The output is an animated GIF that visualizes:
- the original SVG outline,
- the progressively reconstructed curve,
- and the rotating “epicycles” whose sum traces the shape.


<p align="center">
  <img src="outputs/diku_K1000.gif" alt="DIKU" width="45%" />
  <img src="outputs/reindeer_K1000.gif" alt="Reindeer" width="45%" />
</p>

---

## What this is about

Any closed 2D curve can be seen as a signal that evolves over time.  
If we encode the x- and y-coordinates of the curve as a single complex-valued signal, we can analyze it using the Fourier transform.

The Fourier transform decomposes the curve into a set of rotating vectors:
- each vector rotates at a fixed angular speed,
- has a fixed length,
- and contributes a small part to the final shape.

When all these vectors are added together tip-to-tail, their sum traces the original curve.

---

## How the method works

1. **Sampling the SVG**  
   The longest path in the SVG is selected and sampled uniformly.  
   Each sampled point is treated as a complex number (x + i·y).

2. **Normalization**  
   The curve is centered at the origin and scaled to unit size.  
   This makes the Fourier coefficients stable and easier to interpret.

3. **Fourier decomposition**  
   A discrete Fourier transform is applied to the sampled points.  
   This produces a set of frequency components, each describing a rotating motion.

4. **Truncation**  
   Only a limited number of low-frequency components are kept.  
   Fewer components give a rough approximation; more components add detail.

5. **Reconstruction**  
   At each animation frame, all retained vectors are rotated to the current time step and summed together.  
   The endpoint of this sum is one point on the reconstructed curve.

6. **Visualization**  
   - Arrows represent the rotating vectors  
   - Circles show the radius of each vector  
   - The blue curve is the path traced by the vector sum

---

## Intuition

You can think of the process as a mechanical drawing machine:
- each rotating arm draws a simple circular motion,
- stacking many such motions together produces complex shapes,
- the final drawing emerges from their synchronized rotation.

Large vectors capture the coarse shape, while smaller ones refine the details.

---

## Requirements

- Python 3.9+
- numpy
- matplotlib
- svgpathtools
- pillow

Install dependencies:
```bash
pip install numpy matplotlib svgpathtools pillow

Usage
python fourier_svg.py path/to/shape.svg \
  --M 2000 \
  --K 500 \
  --max_point 500 \
  --gif_name outputs/fourier_output.gif

```

## Parameters:

M controls how finely the SVG is sampled

K controls how many Fourier components are used

max_point controls animation length and smoothness

gif_name sets the output file name







