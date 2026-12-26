#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76068237

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Console/Terminfo/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Terminfo: what a terminal can do, from the terminfo package.

For example:

    terminal = unIO(setupTermFromEnv)
    match getCapability(terminal, withForegroundColor):
        case Just(colored):
            putStrLn(colored(Red(), "Stop!"))
        case Nothing():
            putStrLn("Stop!")

A Capability is a monad and has an `alt`, so several can be put together, and
the result is Nothing if the terminal can't do all of it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.System.Console.Terminfo.Base import SetupTermError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Terminal  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import setupTerm  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import setupTermFromEnv  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tParm  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Capability  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import getCapability  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetFlag  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGuardFlag  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetNum  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetStr  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keypadOn  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keypadOff  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyUp  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyDown  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyLeft  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyRight  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import functionKey  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyBackspace  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyDeleteChar  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyHome  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyEnd  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyPageUp  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyPageDown  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Keys import keyEnter  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import termColors  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Color  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import setForegroundColor  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import setBackgroundColor  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import restoreDefaultColors  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import withForegroundColor  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import withBackgroundColor  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Black  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Red  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Green  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Yellow  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Blue  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Magenta  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import Cyan  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import White  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Color import ColorNumber  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import termLines  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import termColumns  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import autoRightMargin  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import autoLeftMargin  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import wraparoundGlitch  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import carriageReturn  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import scrollForward  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import scrollReverse  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import newline  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorDown1  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorLeft1  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorRight1  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorUp1  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorDown  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorLeft  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorRight  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorUp  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorHome  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorToLL  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import moveDown  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import moveLeft  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import moveRight  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import moveUp  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import Point  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import cursorAddress  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import columnAddress  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Cursor import rowAddress  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import bell  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import visualBell  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import enterStandoutMode  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import exitStandoutMode  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import enterUnderlineMode  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import exitUnderlineMode  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import reverseOn  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import blinkOn  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import boldOn  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import dimOn  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import invisibleOn  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import protectedOn  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import allAttributesOff  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import withStandout  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import withUnderline  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import withBold  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import Attributes  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import defaultAttributes  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import setAttributes  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Effects import withAttributes  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.System.Console.Terminfo.Edit import clearScreen  # NOQA (re-exported)  #117 (line in Coconut source)
from prelude.System.Console.Terminfo.Edit import clearBOL  # NOQA (re-exported)  #117 (line in Coconut source)
from prelude.System.Console.Terminfo.Edit import clearEOL  # NOQA (re-exported)  #117 (line in Coconut source)
from prelude.System.Console.Terminfo.Edit import clearEOS  # NOQA (re-exported)  #117 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "SetupTermError",  #126 (line in Coconut source)
    "Terminal",  #127 (line in Coconut source)
    "setupTerm",  #128 (line in Coconut source)
    "setupTermFromEnv",  #129 (line in Coconut source)
    "tParm",  #130 (line in Coconut source)
    "Capability",  #131 (line in Coconut source)
    "getCapability",  #132 (line in Coconut source)
    "tiGetFlag",  #133 (line in Coconut source)
    "tiGuardFlag",  #134 (line in Coconut source)
    "tiGetNum",  #135 (line in Coconut source)
    "tiGetStr",  #136 (line in Coconut source)
    "tiGetOutput1",  #137 (line in Coconut source)
    "tiGetOutput",  #138 (line in Coconut source)
    "keypadOn",  #139 (line in Coconut source)
    "keypadOff",  #140 (line in Coconut source)
    "keyUp",  #141 (line in Coconut source)
    "keyDown",  #142 (line in Coconut source)
    "keyLeft",  #143 (line in Coconut source)
    "keyRight",  #144 (line in Coconut source)
    "functionKey",  #145 (line in Coconut source)
    "keyBackspace",  #146 (line in Coconut source)
    "keyDeleteChar",  #147 (line in Coconut source)
    "keyHome",  #148 (line in Coconut source)
    "keyEnd",  #149 (line in Coconut source)
    "keyPageUp",  #150 (line in Coconut source)
    "keyPageDown",  #151 (line in Coconut source)
    "keyEnter",  #152 (line in Coconut source)
    "termColors",  #153 (line in Coconut source)
    "Color",  #154 (line in Coconut source)
    "setForegroundColor",  #155 (line in Coconut source)
    "setBackgroundColor",  #156 (line in Coconut source)
    "restoreDefaultColors",  #157 (line in Coconut source)
    "withForegroundColor",  #158 (line in Coconut source)
    "withBackgroundColor",  #159 (line in Coconut source)
    "Black",  #160 (line in Coconut source)
    "Red",  #161 (line in Coconut source)
    "Green",  #162 (line in Coconut source)
    "Yellow",  #163 (line in Coconut source)
    "Blue",  #164 (line in Coconut source)
    "Magenta",  #165 (line in Coconut source)
    "Cyan",  #166 (line in Coconut source)
    "White",  #167 (line in Coconut source)
    "ColorNumber",  #168 (line in Coconut source)
    "termLines",  #169 (line in Coconut source)
    "termColumns",  #170 (line in Coconut source)
    "autoRightMargin",  #171 (line in Coconut source)
    "autoLeftMargin",  #172 (line in Coconut source)
    "wraparoundGlitch",  #173 (line in Coconut source)
    "carriageReturn",  #174 (line in Coconut source)
    "scrollForward",  #175 (line in Coconut source)
    "scrollReverse",  #176 (line in Coconut source)
    "newline",  #177 (line in Coconut source)
    "cursorDown1",  #178 (line in Coconut source)
    "cursorLeft1",  #179 (line in Coconut source)
    "cursorRight1",  #180 (line in Coconut source)
    "cursorUp1",  #181 (line in Coconut source)
    "cursorDown",  #182 (line in Coconut source)
    "cursorLeft",  #183 (line in Coconut source)
    "cursorRight",  #184 (line in Coconut source)
    "cursorUp",  #185 (line in Coconut source)
    "cursorHome",  #186 (line in Coconut source)
    "cursorToLL",  #187 (line in Coconut source)
    "moveDown",  #188 (line in Coconut source)
    "moveLeft",  #189 (line in Coconut source)
    "moveRight",  #190 (line in Coconut source)
    "moveUp",  #191 (line in Coconut source)
    "Point",  #192 (line in Coconut source)
    "cursorAddress",  #193 (line in Coconut source)
    "columnAddress",  #194 (line in Coconut source)
    "rowAddress",  #195 (line in Coconut source)
    "bell",  #196 (line in Coconut source)
    "visualBell",  #197 (line in Coconut source)
    "enterStandoutMode",  #198 (line in Coconut source)
    "exitStandoutMode",  #199 (line in Coconut source)
    "enterUnderlineMode",  #200 (line in Coconut source)
    "exitUnderlineMode",  #201 (line in Coconut source)
    "reverseOn",  #202 (line in Coconut source)
    "blinkOn",  #203 (line in Coconut source)
    "boldOn",  #204 (line in Coconut source)
    "dimOn",  #205 (line in Coconut source)
    "invisibleOn",  #206 (line in Coconut source)
    "protectedOn",  #207 (line in Coconut source)
    "allAttributesOff",  #208 (line in Coconut source)
    "withStandout",  #209 (line in Coconut source)
    "withUnderline",  #210 (line in Coconut source)
    "withBold",  #211 (line in Coconut source)
    "Attributes",  #212 (line in Coconut source)
    "defaultAttributes",  #213 (line in Coconut source)
    "setAttributes",  #214 (line in Coconut source)
    "withAttributes",  #215 (line in Coconut source)
    "clearScreen",  #216 (line in Coconut source)
    "clearBOL",  #217 (line in Coconut source)
    "clearEOL",  #218 (line in Coconut source)
    "clearEOS"]  #219 (line in Coconut source)
