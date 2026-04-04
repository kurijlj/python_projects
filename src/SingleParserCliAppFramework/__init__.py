# __init__.py

"""
Package initialization module for SingleParserCliAppFramework.
Provides basic package-level attributes and imports.
"""


# =============================================================================
#
# Copyright (C) <yyyy> <Author Name> <author@mail.com>
#
# This file is part of <program name>.
#
# This program is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free Software
# Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along with
# this program.  If not, see <http://www.gnu.org/licenses/>.
#
# =============================================================================


# =============================================================================
#
# <Put documentation here>
#
# <yyyy>-<mm>-<dd> <Author Name> <author@mail.com>
#
# * <programfilename>.py: created.
#
# =============================================================================


# ============================================================================
# Package-level variables
# ============================================================================

__version__ = '0.1.0'
__author__ = 'Author Name'


# =============================================================================
# Explicit exports
# =============================================================================

# List of public modules, classes, functions, etc. to be exported when
# using 'from tests import *'
__all__ = []


# =============================================================================
# Import public interfaces
# =============================================================================


# =============================================================================
# Hide implementation details (if any)
# =============================================================================

# Example of an internal variable that should not be exposed at package level
_internal_helper = None


# =============================================================================
# Package-level functions (if any) can be defined here
# =============================================================================

# -----------------------------------------------------------------------------
# Package version accessor function
# -----------------------------------------------------------------------------
def get_version() -> str:
    """Return the version of the framework."""
    return __version__


# -----------------------------------------------------------------------------
# Package initialization code (if any) can go here
# -----------------------------------------------------------------------------
def initialize_tests() -> None:
    """Perform any necessary initialization for the framework package."""
    # Example: Set up logging, load test configurations, etc.
    global _internal_helper
    _internal_helper = {}


# End of __init__.py
