# This is a script that can be run in the main directory of 
# `make-rubin-host-prior` as `python scripts/lsst_galaxy_patch.py`
# to produce a single panel plot of one of the galaxies with 
# the correct axis coordinate labels.
#
# A. Ordog, Nov 19, 2026

# Some basic imports:
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import numpy as np
from astropy.wcs import WCS

# Import relevant stuff from make-rubin-host-prior code:
from rubin_host_prior.data import ShardSet
from rubin_host_prior.config import BANDS

# Read in the shards (results of extract_dp2_patches.py):
# NOTE: adjust path for where your outputs are.
shards = ShardSet.from_dir("/arc/home/aordog/make-rubin-host-prior/data/hosts/shards")

# Make list of indices for the whole result set:
Nmaps = len(shards)
print(f'Results contain {Nmaps} maps')
idxs = np.arange(0,Nmaps,1)

# Get the images and their bands for each result:
images = shards.gather(idxs, "image")
bands  = np.asarray(shards.meta["band_idx"])[idxs]

# Pick an image to plot, and find its band name:
#################
image_idx = 0
#################
image = images[image_idx]
band  = BANDS[bands[image_idx]]
print(f'The image has shape: {image.shape}')
print(f'The image is of band: {band}')

# Get the width and height of the image in number of pixels:
npixRA  = image.shape[1]
npixdec = image.shape[0]

# Get centre of image in RA, dec:
RA0  = shards.meta['ra'][image_idx]
dec0 = shards.meta['dec'][image_idx]
print(f'The centre of the image is at RA={RA0}, dec={dec0}')

# Get the scale of the pixels in degrees per pixel:
dxy = shards.meta['pixel_scale'][image_idx]/3600
print(f'Each pixel is {dxy} degrees wide')

# Set up a WCS to use in making the correct axis tick labels:
wcs = WCS(naxis=2)

# Reference pixels (1-based FITS convention, centre of image):
wcs.wcs.crpix = [(npixRA+1)/2, (npixdec+1)/2]

# World coordinates (RA, dec) at image centre:
wcs.wcs.crval = [RA0, dec0]

# Pixel scale (degrees per pixel; negative RA steps east)
wcs.wcs.cdelt = [-dxy, dxy]

# Axis types and projection (TAN = gnomonic/tangent plane)
wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]
wcs.wcs.cunit = ["deg", "deg"]

# Make the figure, using the wcs we created as the projection
fig = plt.figure(figsize=(7,6))
ax = fig.add_subplot(111, projection=wcs)

ax.imshow(image, origin='lower', vmin=0, vmax=200, cmap='cubehelix')
ax.set_xlabel('RA')
ax.set_ylabel('Dec')

# Save the figure (update this to your own directory):
plt.savefig("/arc/home/aordog/make-rubin-host-prior/data/test.png")
