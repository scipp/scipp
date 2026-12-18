# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2023 Scipp contributors (https://github.com/scipp)
# @author Jan-Lukas Wynen
"""Test support.

See also the `testing <../../reference/testing.rst>`_ reference.
"""

from ._pytest import clear_parameter_references_at_exit
from .assertions import assert_allclose, assert_identical

__all__ = ['assert_allclose', 'assert_identical', 'clear_parameter_references_at_exit']
