## Notes for running `make-rubin-host-prior` on CANFAR
### Initial setup
#

1. Request an LSST session on CANFAR by choosing `lsst` from the Project drop-down menu.

2. Once the session is running, open it, and open a terminal window inside the session. You will see some instructions listed for using LSST on CANFAR. For now, the only one of these you need to run is:

    `setup lsst_distrib`

3. Get a copy of `make-rubin-host-prior` (clone your copy of the repo, assuming you have already made a fork).

4. Change to the `make-rubin-host-prior` directory and install the code as before:

    `python -m pip install -e .`

If you try to run the extraction script now, you will see an error about the Rubin access token. Do the following.

#
### Setting up the Rubin access token
#
Rubin data rights access tokens need to be set up in order to read in the Rubin data.

CANFAR has a tutorial notebook for this (see `Tutorials/CANFAR/Get_A_Rubin_Token`), which you can implement directly into your own code. However, the code for `make-rubin-host-prior` already has some functions that search for this token in a particular way, so we have to adjust things a bit.

1. Open the `Tutorials/CANFAR/Get_A_Rubin_Token` and run the first cell, uncommenting the necessary line, and following the instructions for getting a Rubin access token.

2. Open `make-rubin-host-prior/src/rubin_host_prior/rubin/extract.py` and make the following changes:

    - Add the following imports at the start of the module:

        `import os`

        `from canfar_tokens import rubin_token`

    - Before `TOKEN_ENV_VARS` is defined (around line 360), add the following lines:

        `access_token = rubin_token()`
        
        `os.environ["ACCESS_TOKEN"] = access_token`

    - Replace this line:

        `TOKEN_PATHS = ("/etc/nublado/secrets/token", "~/.rsp-token", "~/.rsp_token")`

        with

        `TOKEN_PATHS = ("/arc/home/<username>/.config/canfar/rubin_token")`

        where 'username' is your CANFAR username.

3. Now try running the script!

    `python scripts/extract_dp2_patches.py --config extraction.yaml`