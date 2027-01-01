#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x960a7102

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Dhall.Marshal.Internal import accepts  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import auto  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import bool_  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import bounded  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import constructor  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import day  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Decoder  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import defaultInterpretOptions  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import double  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import dynamic  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import extracted  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import extractError  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import ExtractError  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import ExtractErrors  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import ExtractionError  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Extractor  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import field  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import function  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import genericAuto  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import genericAutoWith  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import int_  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import integer  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import InterpretOptions  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import InvalidDecoder  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import list_  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import localTime  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import map_  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import maybe_  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import natural  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import nonEmpty  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import pair  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import pairFromMapEntry  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import record  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import RecordDecoder  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import scientific  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import sequence  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import setFromDistinctList  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import setIgnoringDuplicates  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import SingletonConstructors  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Bare  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import Wrapped  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import strictBytes  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import strictText  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import timeOfDay  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import timeZone  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import typeError  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import TypeMismatch  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import union_  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import UnionDecoder  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import unit  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import utcTime  #11 (line in Coconut source)
from prelude.Dhall.Marshal.Internal import zonedTime  #11 (line in Coconut source)

__all__ = [  #63 (line in Coconut source)
    "accepts",  #64 (line in Coconut source)
    "auto",  #65 (line in Coconut source)
    "bool_",  #66 (line in Coconut source)
    "bounded",  #67 (line in Coconut source)
    "constructor",  #68 (line in Coconut source)
    "day",  #69 (line in Coconut source)
    "Decoder",  #70 (line in Coconut source)
    "defaultInterpretOptions",  #71 (line in Coconut source)
    "double",  #72 (line in Coconut source)
    "dynamic",  #73 (line in Coconut source)
    "extracted",  #74 (line in Coconut source)
    "extractError",  #75 (line in Coconut source)
    "ExtractError",  #76 (line in Coconut source)
    "ExtractErrors",  #77 (line in Coconut source)
    "ExtractionError",  #78 (line in Coconut source)
    "Extractor",  #79 (line in Coconut source)
    "field",  #80 (line in Coconut source)
    "function",  #81 (line in Coconut source)
    "genericAuto",  #82 (line in Coconut source)
    "genericAutoWith",  #83 (line in Coconut source)
    "int_",  #84 (line in Coconut source)
    "integer",  #85 (line in Coconut source)
    "InterpretOptions",  #86 (line in Coconut source)
    "InvalidDecoder",  #87 (line in Coconut source)
    "list_",  #88 (line in Coconut source)
    "localTime",  #89 (line in Coconut source)
    "map_",  #90 (line in Coconut source)
    "maybe_",  #91 (line in Coconut source)
    "natural",  #92 (line in Coconut source)
    "nonEmpty",  #93 (line in Coconut source)
    "pair",  #94 (line in Coconut source)
    "pairFromMapEntry",  #95 (line in Coconut source)
    "record",  #96 (line in Coconut source)
    "RecordDecoder",  #97 (line in Coconut source)
    "scientific",  #98 (line in Coconut source)
    "sequence",  #99 (line in Coconut source)
    "setFromDistinctList",  #100 (line in Coconut source)
    "setIgnoringDuplicates",  #101 (line in Coconut source)
    "SingletonConstructors",  #102 (line in Coconut source)
    "Bare",  #103 (line in Coconut source)
    "Wrapped",  #104 (line in Coconut source)
    "strictBytes",  #105 (line in Coconut source)
    "strictText",  #106 (line in Coconut source)
    "timeOfDay",  #107 (line in Coconut source)
    "timeZone",  #108 (line in Coconut source)
    "typeError",  #109 (line in Coconut source)
    "TypeMismatch",  #110 (line in Coconut source)
    "union_",  #111 (line in Coconut source)
    "UnionDecoder",  #112 (line in Coconut source)
    "unit",  #113 (line in Coconut source)
    "utcTime",  #114 (line in Coconut source)
    "zonedTime"]  #115 (line in Coconut source)
