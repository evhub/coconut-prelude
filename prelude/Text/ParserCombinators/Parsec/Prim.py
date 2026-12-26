#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a3f7ec7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/ParserCombinators/Parsec/Prim.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.ParserCombinators.Parsec.Prim: Text.Parsec.Prim with the names that Parsec 2 used.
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
from prelude.Text.Parsec import parserZero  # NOQA (re-exported)  #6 (line in Coconut source)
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
from prelude.Text.Parsec import Parser  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import GenParser  # NOQA (re-exported)  #6 (line in Coconut source)
from prelude.Text.Parsec import parseFromFile  # NOQA (re-exported)  #6 (line in Coconut source)

pzero = parserZero  #49 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3f_U3e",  #52 (line in Coconut source)
    "Parsec",  #54 (line in Coconut source)
    "asParsec",  #55 (line in Coconut source)
    "lazy",  #56 (line in Coconut source)
    "label",  #57 (line in Coconut source)
    "labels",  #58 (line in Coconut source)
    "unexpected",  #59 (line in Coconut source)
    "parserReturn",  #60 (line in Coconut source)
    "parserBind",  #61 (line in Coconut source)
    "parserFail",  #62 (line in Coconut source)
    "parserZero",  #63 (line in Coconut source)
    "parserPlus",  #64 (line in Coconut source)
    "parsecMap",  #65 (line in Coconut source)
    "many",  #66 (line in Coconut source)
    "skipMany",  #67 (line in Coconut source)
    "manyAccum",  #68 (line in Coconut source)
    "try_",  #69 (line in Coconut source)
    "lookAhead",  #70 (line in Coconut source)
    "token",  #71 (line in Coconut source)
    "tokens",  #72 (line in Coconut source)
    "tokenPrim",  #73 (line in Coconut source)
    "runP",  #74 (line in Coconut source)
    "runParser",  #75 (line in Coconut source)
    "parse",  #76 (line in Coconut source)
    "parseTest",  #77 (line in Coconut source)
    "getPosition",  #78 (line in Coconut source)
    "setPosition",  #79 (line in Coconut source)
    "getInput",  #80 (line in Coconut source)
    "setInput",  #81 (line in Coconut source)
    "getState",  #82 (line in Coconut source)
    "putState",  #83 (line in Coconut source)
    "modifyState",  #84 (line in Coconut source)
    "setState",  #85 (line in Coconut source)
    "updateState",  #86 (line in Coconut source)
    "State",  #87 (line in Coconut source)
    "getParserState",  #88 (line in Coconut source)
    "setParserState",  #89 (line in Coconut source)
    "updateParserState",  #90 (line in Coconut source)
    "Parser",  #91 (line in Coconut source)
    "GenParser",  #92 (line in Coconut source)
    "parseFromFile",  #93 (line in Coconut source)
    "pzero"]  #94 (line in Coconut source)
