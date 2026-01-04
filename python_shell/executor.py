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
# executor MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# executor
# --------------------------------------------------
class Executor:
    def __init__(self):
        pass

    def execute(self, tokens, environment):
        if '=' in tokens:
            return self.execute_assignment(tokens, environment)
        else:
            return self.execute_expression(tokens, environment)
    
    def execute_assignment(self, tokens, environment):
        var_name = tokens[0]
        value = " ".join(tokens[2:])
        environment.set_variable(var_name, value)
        return f"Variable '{var_name}' set to {value}"
    
    def execute_expression(self, tokens, environment):
        try:
            # Convert environment variables into a dict
            local_vars = {}
            for name, value in environment.get_variables().items():
                try:
                    local_vars[name] = int(value)
                except ValueError:
                    try:
                        local_vars[name] = float(value)
                    except ValueError:
                        local_vars[name] = value
            
            return eval(" ".join(tokens), {}, local_vars)
        except TypeError as e:
            return f"Error evaluating expression: {e}"
        except SyntaxError:
            return "Error evaluating expression: unexpected EOF while parsing"
        except Exception as e:
            return f"Error evaluating expression: {e}"
