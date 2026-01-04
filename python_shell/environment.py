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
# environment MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# environment
# --------------------------------------------------
class Environment:
    def __init__(self):
        self.variables = {}
    
    def get_variables(self):
        return self.variables
    
    def get_variable(self, name):
        return self.variables.get(name, None)
    
    def set_variable(self, name, value):
        self.variables[name] = value
    
    def delete_variable(self, name):
        if name in self.variables:
            del self.variables[name]
