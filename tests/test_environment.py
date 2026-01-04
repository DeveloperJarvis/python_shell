# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Python Shell (REPL) Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Python Shell (REPL) - A small command interpreter with variables and commands
#                       Skills: parsing, tokenization, REPL design
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# test_environment MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
from python_shell.environment import Environment


# --------------------------------------------------
# test environment
# --------------------------------------------------
class TestEnvironment(unittest.TestCase):
    def setUp(self):
        self.environment = Environment()
    
    def test_set_variable(self):
        self.environment.set_variable("x", "10")
        self.assertEqual(self.environment.get_variable("x"), "10")
    
    def test_get_variable(self):
        self.environment.set_variable("x", "10")
        self.assertEqual(self.environment.get_variable("x"), "10")
        self.assertEqual(self.environment.get_variable("y"), None)
    
    def test_delete_variable(self):
        self.environment.set_variable("x", "10")
        self.environment.delete_variable("x")
        self.assertEqual(self.environment.get_variable("x"), None)
