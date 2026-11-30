# cs-galaxies
## Shared notebooks for CS4490Z 

This repository contains notebooks that demonstrate how to read in or interact with EMU and LSST data. Code for the actual pipelines for the project should be stored elsewhere (i.e. in your own repositories), but contributions in the form of notebooks/scripts demonstrating tips/tricks/ideas/exploration are welcome here!

### Initial steps
1. Copy the repo to your machine (or in CANFAR or RSP session):

    `git clone git@github.com:aordog/cs-galaxies.git`

2. Recommended: if working on your own machine, set up a virtual environment inside the code directory (or elsewhere on your machine, depending on how you organize things) so that any packages that need to be installed don't conflict with your system-level installations:

    `python -m venv .cs_venv`

3. Install `ipykernel` inside the environment in order to use the environment in notebooks.

4. Each time you work with the code, start by activating the environment (will need to specify path if the environment is not installed in your working directory):

    `source .cs_venv/bin/activate`

5. Will need to install packages such as `astropy` and `matplotlib` inside the environment.

#### Workflows

If you just want to experiment and not make changes to my 'tutorial' notebooks, it's probably best to start by making your own copy of the notebook you want to work with.

If you would like to contribute anything, you can push changes to the shared repository.

You can use `git pull` to access new content whenever any of us adds new notebooks/scripts.