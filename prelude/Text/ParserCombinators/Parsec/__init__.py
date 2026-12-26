#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd69857a1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/ParserCombinators/Parsec/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.ParserCombinators.Parsec: Text.Parsec with the names that Parsec 2 used.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Text.Parsec import Parsec  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import asParsec  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import lazy  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import label  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import labels  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import unexpected  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parserReturn  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parserBind  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parserFail  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parserPlus  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parsecMap  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import many  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import skipMany  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import manyAccum  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import try_  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import token  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import tokens  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import tokenPrim  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import runP  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import runParser  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parse  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parseTest  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import getPosition  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setPosition  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import getInput  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setInput  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import getState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import putState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import modifyState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import updateState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import State  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import getParserState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setParserState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import updateParserState  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import spaces  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import space  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import newline  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import crlf  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import endOfLine  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import tab  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import upper  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import lower  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import alphaNum  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import letter  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import digit  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import hexDigit  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import octDigit  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import char  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import string  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import string_  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import anyChar  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import oneOf  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import noneOf  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import satisfy  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import choice  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import count  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import between  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import option  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import optional  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import many1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sepBy  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import endBy  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import endBy1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import chainl  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import chainl1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import chainr  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import chainr1  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import eof  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import manyTill  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import anyToken  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import ParseError  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import errorPos  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import SourceName  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import Line  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import Column  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sourceName  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import incSourceLine  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import incSourceColumn  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setSourceLine  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setSourceColumn  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import setSourceName  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import Parser  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import GenParser  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parserZero  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parseFromFile  # NOQA (re-exported)  #6 (line in Coconut source)

#: type CharParser st = GenParser Char st
CharParser = GenParser  #106 (line in Coconut source)

#: pzero :: GenParser tok st a
pzero = parserZero  #109 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3f_U3e",  #112 (line in Coconut source)
    "Parsec",  #114 (line in Coconut source)
    "asParsec",  #115 (line in Coconut source)
    "lazy",  #116 (line in Coconut source)
    "label",  #117 (line in Coconut source)
    "labels",  #118 (line in Coconut source)
    "unexpected",  #119 (line in Coconut source)
    "parserReturn",  #120 (line in Coconut source)
    "parserBind",  #121 (line in Coconut source)
    "parserFail",  #122 (line in Coconut source)
    "parserPlus",  #123 (line in Coconut source)
    "parsecMap",  #124 (line in Coconut source)
    "many",  #125 (line in Coconut source)
    "skipMany",  #126 (line in Coconut source)
    "manyAccum",  #127 (line in Coconut source)
    "try_",  #128 (line in Coconut source)
    "lookAhead",  #129 (line in Coconut source)
    "token",  #130 (line in Coconut source)
    "tokens",  #131 (line in Coconut source)
    "tokenPrim",  #132 (line in Coconut source)
    "runP",  #133 (line in Coconut source)
    "runParser",  #134 (line in Coconut source)
    "parse",  #135 (line in Coconut source)
    "parseTest",  #136 (line in Coconut source)
    "getPosition",  #137 (line in Coconut source)
    "setPosition",  #138 (line in Coconut source)
    "getInput",  #139 (line in Coconut source)
    "setInput",  #140 (line in Coconut source)
    "getState",  #141 (line in Coconut source)
    "putState",  #142 (line in Coconut source)
    "modifyState",  #143 (line in Coconut source)
    "setState",  #144 (line in Coconut source)
    "updateState",  #145 (line in Coconut source)
    "State",  #146 (line in Coconut source)
    "getParserState",  #147 (line in Coconut source)
    "setParserState",  #148 (line in Coconut source)
    "updateParserState",  #149 (line in Coconut source)
    "spaces",  #150 (line in Coconut source)
    "space",  #151 (line in Coconut source)
    "newline",  #152 (line in Coconut source)
    "crlf",  #153 (line in Coconut source)
    "endOfLine",  #154 (line in Coconut source)
    "tab",  #155 (line in Coconut source)
    "upper",  #156 (line in Coconut source)
    "lower",  #157 (line in Coconut source)
    "alphaNum",  #158 (line in Coconut source)
    "letter",  #159 (line in Coconut source)
    "digit",  #160 (line in Coconut source)
    "hexDigit",  #161 (line in Coconut source)
    "octDigit",  #162 (line in Coconut source)
    "char",  #163 (line in Coconut source)
    "string",  #164 (line in Coconut source)
    "string_",  #165 (line in Coconut source)
    "anyChar",  #166 (line in Coconut source)
    "oneOf",  #167 (line in Coconut source)
    "noneOf",  #168 (line in Coconut source)
    "satisfy",  #169 (line in Coconut source)
    "choice",  #170 (line in Coconut source)
    "count",  #171 (line in Coconut source)
    "between",  #172 (line in Coconut source)
    "option",  #173 (line in Coconut source)
    "optionMaybe",  #174 (line in Coconut source)
    "optional",  #175 (line in Coconut source)
    "skipMany1",  #176 (line in Coconut source)
    "many1",  #177 (line in Coconut source)
    "sepBy",  #178 (line in Coconut source)
    "sepBy1",  #179 (line in Coconut source)
    "endBy",  #180 (line in Coconut source)
    "endBy1",  #181 (line in Coconut source)
    "sepEndBy",  #182 (line in Coconut source)
    "sepEndBy1",  #183 (line in Coconut source)
    "chainl",  #184 (line in Coconut source)
    "chainl1",  #185 (line in Coconut source)
    "chainr",  #186 (line in Coconut source)
    "chainr1",  #187 (line in Coconut source)
    "eof",  #188 (line in Coconut source)
    "notFollowedBy",  #189 (line in Coconut source)
    "manyTill",  #190 (line in Coconut source)
    "anyToken",  #191 (line in Coconut source)
    "ParseError",  #192 (line in Coconut source)
    "errorPos",  #193 (line in Coconut source)
    "SourcePos",  #194 (line in Coconut source)
    "SourceName",  #195 (line in Coconut source)
    "Line",  #196 (line in Coconut source)
    "Column",  #197 (line in Coconut source)
    "sourceName",  #198 (line in Coconut source)
    "sourceLine",  #199 (line in Coconut source)
    "sourceColumn",  #200 (line in Coconut source)
    "incSourceLine",  #201 (line in Coconut source)
    "incSourceColumn",  #202 (line in Coconut source)
    "setSourceLine",  #203 (line in Coconut source)
    "setSourceColumn",  #204 (line in Coconut source)
    "setSourceName",  #205 (line in Coconut source)
    "Parser",  #206 (line in Coconut source)
    "GenParser",  #207 (line in Coconut source)
    "parserZero",  #208 (line in Coconut source)
    "parseFromFile",  #209 (line in Coconut source)
    "CharParser",  #210 (line in Coconut source)
    "pzero"]  #211 (line in Coconut source)
