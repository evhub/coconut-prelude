#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2074798c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Toml/Type/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type (the tomland package): what's in a TOML document, and writing one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from prelude.Toml.Type.Key import Diff  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import Equal  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import FstIsPref  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import Key  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import KeysDiff  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import NoPrefix  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import Piece  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import Prefix  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import SndIsPref  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import consKey  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import key  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.Key import keysDiff  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Branch  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Leaf  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import PrefixMap  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import PrefixTree  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import addPrefixT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import differenceWithT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import insertT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import lookupT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import singleT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import toListT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Toml.Type.Value import Array  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Bool  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Day  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Double  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Hours  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Integer  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Local  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TArray  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TBool  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TDay  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TDouble  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import THours  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TInteger  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TLocal  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TText  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TValue  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TZoned  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Text  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import TypeMismatchError  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Value  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import Zoned  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import array  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import sameValue  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import showType  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import toValue  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.Value import valueType  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Toml.Type.AnyValue import AnyValue  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import TomlMatchError  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchArray  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchBool  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchDay  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchDouble  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchHours  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchInteger  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchLocal  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchText  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import matchZoned  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import mkMatchError  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.AnyValue import toMArray  # NOQA (re-exported)  #59 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.TOML import insertKeyAnyVal  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.TOML import insertKeyVal  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTable  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTableArrays  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.TOML import nested  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.TOML import tomlDiff  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Toml.Type.Printer import Lines  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import MultiLine  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import OneLine  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import PrintOptions  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import defaultOptions  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import pretty  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import prettyKey  # NOQA (re-exported)  #83 (line in Coconut source)
from prelude.Toml.Type.Printer import prettyOptions  # NOQA (re-exported)  #83 (line in Coconut source)


__all__ = [  #95 (line in Coconut source)
    "Key",  #96 (line in Coconut source)
    "key",  #97 (line in Coconut source)
    "consKey",  #98 (line in Coconut source)
    "KeysDiff",  #99 (line in Coconut source)
    "keysDiff",  #100 (line in Coconut source)
    "Piece",  #101 (line in Coconut source)
    "Prefix",  #102 (line in Coconut source)
    "Equal",  #103 (line in Coconut source)
    "NoPrefix",  #104 (line in Coconut source)
    "FstIsPref",  #105 (line in Coconut source)
    "SndIsPref",  #106 (line in Coconut source)
    "Diff",  #107 (line in Coconut source)
    "PrefixTree",  #108 (line in Coconut source)
    "singleT",  #109 (line in Coconut source)
    "addPrefixT",  #110 (line in Coconut source)
    "insertT",  #111 (line in Coconut source)
    "lookupT",  #112 (line in Coconut source)
    "toListT",  #113 (line in Coconut source)
    "differenceWithT",  #114 (line in Coconut source)
    "PrefixMap",  #115 (line in Coconut source)
    "Leaf",  #116 (line in Coconut source)
    "Branch",  #117 (line in Coconut source)
    "TValue",  #118 (line in Coconut source)
    "showType",  #119 (line in Coconut source)
    "Value",  #120 (line in Coconut source)
    "valueType",  #121 (line in Coconut source)
    "TypeMismatchError",  #122 (line in Coconut source)
    "sameValue",  #123 (line in Coconut source)
    "array",  #124 (line in Coconut source)
    "toValue",  #125 (line in Coconut source)
    "AnyValue",  #126 (line in Coconut source)
    "TBool",  #127 (line in Coconut source)
    "TInteger",  #128 (line in Coconut source)
    "TDouble",  #129 (line in Coconut source)
    "TText",  #130 (line in Coconut source)
    "TZoned",  #131 (line in Coconut source)
    "TLocal",  #132 (line in Coconut source)
    "TDay",  #133 (line in Coconut source)
    "THours",  #134 (line in Coconut source)
    "TArray",  #135 (line in Coconut source)
    "Bool",  #136 (line in Coconut source)
    "Integer",  #137 (line in Coconut source)
    "Double",  #138 (line in Coconut source)
    "Text",  #139 (line in Coconut source)
    "Zoned",  #140 (line in Coconut source)
    "Local",  #141 (line in Coconut source)
    "Day",  #142 (line in Coconut source)
    "Hours",  #143 (line in Coconut source)
    "Array",  #144 (line in Coconut source)
    "TomlMatchError",  #145 (line in Coconut source)
    "mkMatchError",  #146 (line in Coconut source)
    "matchBool",  #147 (line in Coconut source)
    "matchInteger",  #148 (line in Coconut source)
    "matchDouble",  #149 (line in Coconut source)
    "matchText",  #150 (line in Coconut source)
    "matchZoned",  #151 (line in Coconut source)
    "matchLocal",  #152 (line in Coconut source)
    "matchDay",  #153 (line in Coconut source)
    "matchHours",  #154 (line in Coconut source)
    "matchArray",  #155 (line in Coconut source)
    "toMArray",  #156 (line in Coconut source)
    "TOML",  #157 (line in Coconut source)
    "insertKeyVal",  #158 (line in Coconut source)
    "insertKeyAnyVal",  #159 (line in Coconut source)
    "insertTable",  #160 (line in Coconut source)
    "insertTableArrays",  #161 (line in Coconut source)
    "nested",  #162 (line in Coconut source)
    "tomlDiff",  #163 (line in Coconut source)
    "Lines",  #164 (line in Coconut source)
    "PrintOptions",  #165 (line in Coconut source)
    "defaultOptions",  #166 (line in Coconut source)
    "pretty",  #167 (line in Coconut source)
    "prettyOptions",  #168 (line in Coconut source)
    "prettyKey",  #169 (line in Coconut source)
    "OneLine",  #170 (line in Coconut source)
    "MultiLine"]  #171 (line in Coconut source)
