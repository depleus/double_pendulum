from manim import *
from utils.doub_pend import calculate_angle


class UsingRotate(Scene):
    def construct(self):
        line = Line(UP, DOWN).shift(UP * 2)
        for i in calculate_angle():
            self.play(
                Rotate(
                    line,
                    angle=i,
                    about_point=UP,
                    rate_func=linear,
                ),
            )
