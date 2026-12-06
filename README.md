# mandelbrot-one-liner

One line of Python that draws the Mandelbrot set as ASCII art in the terminal.

`mandelbrot.py` is a single line of Python. It iterates the Mandelbrot formula over a 60 by 24 grid of points in the complex plane and prints `#` for points that stay bounded (inside the Mandelbrot set) and a space for points that escape, so the famous Mandelbrot shape appears as ASCII art in the terminal.

## Run

```bash
python3 mandelbrot.py
```

No extra dependencies are needed — just Python 3.
