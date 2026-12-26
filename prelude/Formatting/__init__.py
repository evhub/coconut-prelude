#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc8fee2c8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Formatting/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Formatting (the formatting package): text made from values, by formats that
are values too, so that they can be named, changed, and put together.

    import prelude.Formatting as F

    greeting = "Hello, " + F.text + "! You have " + F.int + " new messages."
    F.format(greeting, "Ann", 3) == "Hello, Ann! You have 3 new messages."

    F.format(F.fixed(2) % "%", 99.5) == "99.50%"
    F.format(F.list(F.dquoted(F.text)), ["a", "b"]) == '["a", "b"]'
    F.format(F.took(3, F.commaSpaceSep(F.ords)), count(1)) == "1st, 2nd, 3rd"

Formats are put together with %, as in Haskell, or with +, which can start
with a str (Python has its own meaning for a str % something). later makes a
format from any function that gives a str, Formatting.Combinators has formats
made from others, and Formatting.Time has formats for times. All of the
arguments are given at once, and format$(greeting, "Ann") gives only some.

Many of the names here are Python's too, so import this module qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from prelude.Formatting.Internal import Format  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import now  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import later  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import mapf  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import format  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import sformat  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import bprint  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import bformat  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import formatToString  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import formatted  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import fprint  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import fprintLn  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import hprint  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import hprintLn  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Internal import AsFormat  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Formatting.Formatters import text  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import stext  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import string  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import builder  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import char  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import shown  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import build  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import fconst  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import base  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import int  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import fixed  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import shortest  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import float  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import scifmt  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import sci  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import groupInt  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import commas  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import ords  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import plural  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import asInt  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import bin  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import oct  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import hex  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import prefixBin  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import prefixOct  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import prefixHex  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import bytes  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import left  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import right  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import center  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import fitLeft  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Formatters import fitRight  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Formatting.Combinators import maybed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import optioned  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import eithered  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import lefted  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import righted  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import concatenated  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import joinedWith  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import intercalated  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import unworded  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import unlined  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import spaced  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import commaSep  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import commaSpaceSep  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import took  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import dropped  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import splatWith  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import splat  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import splatOn  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import worded  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import lined  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import alteredWith  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import charsKeptIf  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import charsRemovedIf  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import replaced  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import uppercased  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import lowercased  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import titlecased  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import ltruncated  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import rtruncated  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import ctruncated  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import lpadded  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import rpadded  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import cpadded  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import lfixed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import rfixed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import cfixed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import prefixed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import suffixed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import surrounded  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import enclosed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import squoted  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import dquoted  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import parenthesised  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import squared  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import braced  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import angled  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import backticked  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import indented  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import indentedLines  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import reindented  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import roundedTo  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import truncatedTo  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import ceilingedTo  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import flooredTo  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import viewed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import accessed  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import binPrefix  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import octPrefix  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import hexPrefix  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import list  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import qlist  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Combinators import ListFormat  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Formatting.Internal import _coconut_op_U25_U2b  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.Formatting.Internal import _coconut_op_U3c_U25_U2b_U3e  # NOQA (re-exported)  #138 (line in Coconut source)
from prelude.Formatting.Internal import _coconut_op_U25_U2e  # NOQA (re-exported)  #138 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "Format",  #142 (line in Coconut source)
    "now",  #143 (line in Coconut source)
    "later",  #144 (line in Coconut source)
    "mapf",  #145 (line in Coconut source)
    "format",  #146 (line in Coconut source)
    "sformat",  #147 (line in Coconut source)
    "bprint",  #148 (line in Coconut source)
    "bformat",  #149 (line in Coconut source)
    "formatToString",  #150 (line in Coconut source)
    "formatted",  #151 (line in Coconut source)
    "fprint",  #152 (line in Coconut source)
    "fprintLn",  #153 (line in Coconut source)
    "hprint",  #154 (line in Coconut source)
    "hprintLn",  #155 (line in Coconut source)
    "AsFormat",  #156 (line in Coconut source)
    "text",  #157 (line in Coconut source)
    "stext",  #158 (line in Coconut source)
    "string",  #159 (line in Coconut source)
    "builder",  #160 (line in Coconut source)
    "char",  #161 (line in Coconut source)
    "shown",  #162 (line in Coconut source)
    "build",  #163 (line in Coconut source)
    "fconst",  #164 (line in Coconut source)
    "base",  #165 (line in Coconut source)
    "int",  #166 (line in Coconut source)
    "fixed",  #167 (line in Coconut source)
    "shortest",  #168 (line in Coconut source)
    "float",  #169 (line in Coconut source)
    "scifmt",  #170 (line in Coconut source)
    "sci",  #171 (line in Coconut source)
    "groupInt",  #172 (line in Coconut source)
    "commas",  #173 (line in Coconut source)
    "ords",  #174 (line in Coconut source)
    "plural",  #175 (line in Coconut source)
    "asInt",  #176 (line in Coconut source)
    "bin",  #177 (line in Coconut source)
    "oct",  #178 (line in Coconut source)
    "hex",  #179 (line in Coconut source)
    "prefixBin",  #180 (line in Coconut source)
    "prefixOct",  #181 (line in Coconut source)
    "prefixHex",  #182 (line in Coconut source)
    "bytes",  #183 (line in Coconut source)
    "left",  #184 (line in Coconut source)
    "right",  #185 (line in Coconut source)
    "center",  #186 (line in Coconut source)
    "fitLeft",  #187 (line in Coconut source)
    "fitRight",  #188 (line in Coconut source)
    "maybed",  #189 (line in Coconut source)
    "optioned",  #190 (line in Coconut source)
    "eithered",  #191 (line in Coconut source)
    "lefted",  #192 (line in Coconut source)
    "righted",  #193 (line in Coconut source)
    "concatenated",  #194 (line in Coconut source)
    "joinedWith",  #195 (line in Coconut source)
    "intercalated",  #196 (line in Coconut source)
    "unworded",  #197 (line in Coconut source)
    "unlined",  #198 (line in Coconut source)
    "spaced",  #199 (line in Coconut source)
    "commaSep",  #200 (line in Coconut source)
    "commaSpaceSep",  #201 (line in Coconut source)
    "took",  #202 (line in Coconut source)
    "dropped",  #203 (line in Coconut source)
    "splatWith",  #204 (line in Coconut source)
    "splat",  #205 (line in Coconut source)
    "splatOn",  #206 (line in Coconut source)
    "worded",  #207 (line in Coconut source)
    "lined",  #208 (line in Coconut source)
    "alteredWith",  #209 (line in Coconut source)
    "charsKeptIf",  #210 (line in Coconut source)
    "charsRemovedIf",  #211 (line in Coconut source)
    "replaced",  #212 (line in Coconut source)
    "uppercased",  #213 (line in Coconut source)
    "lowercased",  #214 (line in Coconut source)
    "titlecased",  #215 (line in Coconut source)
    "ltruncated",  #216 (line in Coconut source)
    "rtruncated",  #217 (line in Coconut source)
    "ctruncated",  #218 (line in Coconut source)
    "lpadded",  #219 (line in Coconut source)
    "rpadded",  #220 (line in Coconut source)
    "cpadded",  #221 (line in Coconut source)
    "lfixed",  #222 (line in Coconut source)
    "rfixed",  #223 (line in Coconut source)
    "cfixed",  #224 (line in Coconut source)
    "prefixed",  #225 (line in Coconut source)
    "suffixed",  #226 (line in Coconut source)
    "surrounded",  #227 (line in Coconut source)
    "enclosed",  #228 (line in Coconut source)
    "squoted",  #229 (line in Coconut source)
    "dquoted",  #230 (line in Coconut source)
    "parenthesised",  #231 (line in Coconut source)
    "squared",  #232 (line in Coconut source)
    "braced",  #233 (line in Coconut source)
    "angled",  #234 (line in Coconut source)
    "backticked",  #235 (line in Coconut source)
    "indented",  #236 (line in Coconut source)
    "indentedLines",  #237 (line in Coconut source)
    "reindented",  #238 (line in Coconut source)
    "roundedTo",  #239 (line in Coconut source)
    "truncatedTo",  #240 (line in Coconut source)
    "ceilingedTo",  #241 (line in Coconut source)
    "flooredTo",  #242 (line in Coconut source)
    "viewed",  #243 (line in Coconut source)
    "accessed",  #244 (line in Coconut source)
    "binPrefix",  #245 (line in Coconut source)
    "octPrefix",  #246 (line in Coconut source)
    "hexPrefix",  #247 (line in Coconut source)
    "list",  #248 (line in Coconut source)
    "qlist",  #249 (line in Coconut source)
    "ListFormat", "_coconut_op_U25_U2b", "_coconut_op_U3c_U25_U2b_U3e", "_coconut_op_U25_U2e"]  #250 (line in Coconut source)
