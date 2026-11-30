# Some basic imports:
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import numpy as np
from astropy.wcs import WCS
from astropy.io import fits
from astropy.nddata import Cutout2D
from astropy.coordinates import SkyCoord
from astropy import units as u

# Import relevant stuff from make-rubin-host-prior code:
from rubin_host_prior.data import ShardSet
from rubin_host_prior.config import BANDS

# NOTE: adjust path for where your outputs are.
rubin_path = "/arc/home/aordog/make-rubin-host-prior/data/hosts/shards"
emu_path   = "/arc/home/aordog/cs-galaxies/data/image.i.EMU_2026-18.SB52179.cont.taylor.0.restored.conv.fits"

def rubin_image(rubin_path, image_idx=0):

    print('')
    print('Rubin LSST image:')

    # Read in the shards (results of extract_dp2_patches.py):
    shards = ShardSet.from_dir(rubin_path)

    # Make list of indices for the whole result set:
    Nmaps = len(shards)
    print(f'Results contain {Nmaps} maps')
    idxs = np.arange(0,Nmaps,1)

    # Get the images and their bands for each result:
    images = shards.gather(idxs, "image")
    bands  = np.asarray(shards.meta["band_idx"])[idxs]

    # Pick an image to plot, and find its band name:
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

    # Get the overall width and height of the image
    width  = dxy*npixRA
    height = dxy*npixdec
    print(f'The image is {width} degrees wide and {height} degrees tall')

    return image, band, RA0, dec0, npixRA, npixdec, dxy, width, height


def rubin_wcs(RA0, dec0, npixRA, npixdec, dxy):

    # Set up a WCS to use in making the correct axis tick labels:
    wcs = WCS(naxis=2)
    
    # Reference pixels (1-based FITS convention, centre of image):
    wcs.wcs.crpix = [(npixRA+1)/2, (npixdec+1)/2]
    
    # World coordinates (RA, dec) at image centre:
    wcs.wcs.crval = [RA0, dec0]
    
    # Pixel scale (degrees per pixel; negative RA steps east)
    wcs.wcs.cdelt = [-dxy, dxy]
    
    # Axis types and projection (TAN = gnomonic/tangent plane)
    wcs.wcs.ctype = ["RA---SIN", "DEC--SIN"]
    wcs.wcs.cunit = ["deg", "deg"]

    return wcs

def emu_image_and_wcs(emu_path, RA0, dec0, width, height):

    print('')
    print('EMU image:')

    hdu = fits.open(emu_path)
    data = hdu[0].data[0][0]
    print(f'The original shape of the EMU image is {data.shape}')
    wcs_og = WCS(hdu[0].header).dropaxis(3).dropaxis(2)
    
    pos = SkyCoord(ra=RA0*u.deg, dec=dec0*u.deg, frame="icrs")
    size = (width * u.deg, height * u.deg)
    cutout = Cutout2D(data, position=pos, size=size, wcs=wcs_og)
    print(f'The shape of the EMU cutout image matching LSST is {cutout.data.shape}')

    return cutout.data, cutout.wcs


# Rubin LSST image: 
image_lsst, band, RA0, dec0, npixRA, npixdec, dxy, width, height = rubin_image(rubin_path, image_idx=0)

# Rubin LSST WCS (for projection):
wcs_lsst = rubin_wcs(RA0, dec0, npixRA, npixdec, dxy)
print('')
print(wcs_lsst)

image_emu, wcs_emu = emu_image_and_wcs(emu_path, RA0, dec0, width, height)
print('')
print(wcs_emu)

# Make the figure, using each wcs we created as the projections
fig = plt.figure(figsize=(14,6))
ax1 = fig.add_subplot(121, projection=wcs_lsst)
ax2 = fig.add_subplot(122, projection=wcs_emu)

ax1.imshow(image_lsst, origin='lower', vmin=0, vmax=200, cmap='cubehelix')
ax1.set_xlabel('RA')
ax1.set_ylabel('Dec')

ax2.imshow(image_emu, origin='lower', vmin=-0.0001, vmax=0.0001, cmap='cubehelix')
ax2.set_xlabel('RA')
ax2.set_ylabel('Dec')

# Save the figure (update this to your own directory):
plt.savefig("/arc/home/aordog/make-rubin-host-prior/data/EMU_LSST_Charlotte_source.png")
