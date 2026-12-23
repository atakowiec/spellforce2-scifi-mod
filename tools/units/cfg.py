"""Paths. Override with environment variables SF2_CROSSBOW (originals), SF2_UNIT_OUT (output), SF2_UNIT_WORK (scratch)."""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); LIB=os.path.join(HERE,'..','lib')
X=os.environ.get('SF2_CROSSBOW',os.path.join(HERE,'..','..','extracted','crossbowman'))+'/'
OUT=os.environ.get('SF2_UNIT_OUT',os.path.join(HERE,'out')); WORK=os.environ.get('SF2_UNIT_WORK',os.path.join(HERE,'work'))
os.makedirs(OUT,exist_ok=True); os.makedirs(WORK,exist_ok=True); sys.path[:0]=[HERE,LIB]
