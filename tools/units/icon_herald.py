"""Icon of the new Void Herald: python icon_herald.py"""
import sys; from icon12 import *
import icon12; _c=icon12.compose; icon12.compose=lambda n,o,rgb,al,bg:_c(n,o,ImageEnhance.Color(ImageEnhance.Brightness(rgb).enhance(1.45)).enhance(1.35),al,bg)
unit_icon('titan','titan','gold','head',3.9,dy=-.2)
