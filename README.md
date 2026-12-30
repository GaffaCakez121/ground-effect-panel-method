# Ride height and downforce

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#ground) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

At 4°, the predicted coefficient rises from 0.563 to 1.037 when h/c falls from 0.40 to 0.10. Compare the change over equal gap increments to locate the most sensitive part of the curve.

[Portfolio pages 14–16](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=14) · [Standalone study](study.pdf) · [Clearance and angle sweep](sweep.csv)

![Ground effect | Image-vortex panel method](assets/technical/ground.png)

## Reading the data

Run python front_wing.py in this directory. The script solves the image-vortex influence system and checks zero incidence and the distant-road limit.

## Scope and limitations

The plate has an inviscid slip boundary. Its slope and leading-edge clearance differ from the three-element geometry.

## Reproduce the check

Recompute the clearance sweep and compare twelve operating points with the saved solution.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```

## Supporting material

- [ground (png)](assets/ground.png)
