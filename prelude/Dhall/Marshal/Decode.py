#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94589739

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Dhall/Marshal/Decode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Marshal.Decode (the dhall package): how to get a value from an expression.

    auto(Server)                                        # from a type
    record(liftA2(Server, field("host", strictText), field("port", natural)))

See Dhall.Marshal.Internal for what each type is in Dhall. Import this module
qualified, since it has names like pair and unit.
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



from prelude.Dhall.Marshal.Internal import accepts  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import auto  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import bool_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import bounded  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import constructor  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import day  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Decoder  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import defaultInterpretOptions  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import double  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import dynamic  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import extracted  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import extractError  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import ExtractError  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import ExtractErrors  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import ExtractionError  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Extractor  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import field  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import function  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import genericAuto  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import genericAutoWith  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import int_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import integer  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import InterpretOptions  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import InvalidDecoder  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import list_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import localTime  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import map_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import maybe_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import natural  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import nonEmpty  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import pair  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import pairFromMapEntry  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import record  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import RecordDecoder  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import scientific  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import sequence  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import setFromDistinctList  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import setIgnoringDuplicates  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import SingletonConstructors  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Bare  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Wrapped  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import strictBytes  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import strictText  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import timeOfDay  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import timeZone  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import typeError  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import TypeMismatch  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import union_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import UnionDecoder  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import unit  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import utcTime  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import zonedTime  # NOQA (re-exported)  #11 (line in Coconut source)

__all__ = [  #20 (line in Coconut source)
    "accepts",  #21 (line in Coconut source)
    "auto",  #22 (line in Coconut source)
    "bool_",  #23 (line in Coconut source)
    "bounded",  #24 (line in Coconut source)
    "constructor",  #25 (line in Coconut source)
    "day",  #26 (line in Coconut source)
    "Decoder",  #27 (line in Coconut source)
    "defaultInterpretOptions",  #28 (line in Coconut source)
    "double",  #29 (line in Coconut source)
    "dynamic",  #30 (line in Coconut source)
    "extracted",  #31 (line in Coconut source)
    "extractError",  #32 (line in Coconut source)
    "ExtractError",  #33 (line in Coconut source)
    "ExtractErrors",  #34 (line in Coconut source)
    "ExtractionError",  #35 (line in Coconut source)
    "Extractor",  #36 (line in Coconut source)
    "field",  #37 (line in Coconut source)
    "function",  #38 (line in Coconut source)
    "genericAuto",  #39 (line in Coconut source)
    "genericAutoWith",  #40 (line in Coconut source)
    "int_",  #41 (line in Coconut source)
    "integer",  #42 (line in Coconut source)
    "InterpretOptions",  #43 (line in Coconut source)
    "InvalidDecoder",  #44 (line in Coconut source)
    "list_",  #45 (line in Coconut source)
    "localTime",  #46 (line in Coconut source)
    "map_",  #47 (line in Coconut source)
    "maybe_",  #48 (line in Coconut source)
    "natural",  #49 (line in Coconut source)
    "nonEmpty",  #50 (line in Coconut source)
    "pair",  #51 (line in Coconut source)
    "pairFromMapEntry",  #52 (line in Coconut source)
    "record",  #53 (line in Coconut source)
    "RecordDecoder",  #54 (line in Coconut source)
    "scientific",  #55 (line in Coconut source)
    "sequence",  #56 (line in Coconut source)
    "setFromDistinctList",  #57 (line in Coconut source)
    "setIgnoringDuplicates",  #58 (line in Coconut source)
    "SingletonConstructors",  #59 (line in Coconut source)
    "Bare",  #60 (line in Coconut source)
    "Wrapped",  #61 (line in Coconut source)
    "strictBytes",  #62 (line in Coconut source)
    "strictText",  #63 (line in Coconut source)
    "timeOfDay",  #64 (line in Coconut source)
    "timeZone",  #65 (line in Coconut source)
    "typeError",  #66 (line in Coconut source)
    "TypeMismatch",  #67 (line in Coconut source)
    "union_",  #68 (line in Coconut source)
    "UnionDecoder",  #69 (line in Coconut source)
    "unit",  #70 (line in Coconut source)
    "utcTime",  #71 (line in Coconut source)
    "zonedTime"]  #72 (line in Coconut source)
