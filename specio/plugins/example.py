"""Example plugin. You can use this as a template for your own plugin."""

# Copyright (c) 2017
# Authors: Guillaume Lemaitre <guillaume.lemaitre@inria.fr>
# License: BSD 3 clause

from __future__ import absolute_import, print_function, division

import numpy as np

from .. import formats
from ..core import Format
from ..core import Spectrum


class DummyFormat(Format):
    """ The dummy format is an example format that does nothing.
    It will never indicate that it can read a file. When
    explicitly asked to read, it will simply read the bytes.

    This documentation is shown when the user does ``help('thisformat')``.

    Parameters
    ----------
    Specify arguments in numpy doc style here.

    Attributes
    ----------
    Specify the specific attributes that can be useful.

    """

    def _can_read(self, request):
        """Always return False since this is a dummy format that does nothing."""
        return False


    class Reader(Format.Reader):

        def _open(self, some_option=False, length=1):
            """Initialize the dummy reader with specified length."""
            self._length = length
            self._some_option = some_option

        def _close(self):
            """Close the dummy reader (nothing to clean up)."""
            pass

        def _get_length(self):
            """Return the number of spectra in the dummy file."""
            return getattr(self, '_length', 1)

        def _get_data(self, index=None):
            """Return dummy spectrum data."""
            # Create a simple dummy spectrum with some fake data
            wavelength = np.linspace(400, 700, 100)  # 100 points from 400-700 nm
            intensity = np.random.random(100)  # Random intensity values
            return Spectrum(intensity, wavelength)

        def _get_meta_data(self, index):
            """Return dummy metadata."""
            return {'dummy': True, 'index': index}


# Register. You register an *instance* of a Format class. Here specify:
format = DummyFormat('dummy',  # short name
                     'An example format that does nothing.',  # one line descr.
                     '.foobar .nonexistentext',  # list of extensions
                     )
formats.add_format(format)
