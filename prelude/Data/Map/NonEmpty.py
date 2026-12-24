#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x143f3142

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Data/Map/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map.NonEmpty (from the nonempty-containers package): maps that have
something in them.

An NEMap is a frozendict that can't be empty, so everything that takes a map
takes one, Data.Map's functions included. What's here is what's different: a
function that keeps a map from being empty returns an NEMap, one that always
finds something returns it rather than a Maybe, and those that split a map in
two return a These of the parts that aren't empty. The rest, such as delete,
are Data.Map's.

    counts = fromListWith((+), [("a", 1), ("b", 2), ("a", 3)])
    findMin(counts) == ("a", 4)
    partition((.>3), counts) == These(NEMap({"a": 4}), NEMap({"b": 2}))
    delete("a", counts) == {"b": 2}
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

import prelude.Data.Map as _Map  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.foldable import foldl1  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.base.foldable import foldr1  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.base.foldable import toList as _toList  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _nonempty  #25 (line in Coconut source)
from prelude.Data.Map import alterF  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import lookup  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import findWithDefault  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import member  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import notMember  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import lookupLT  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import lookupGT  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import lookupLE  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import lookupGE  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import size  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import difference  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import differenceWith  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import differenceWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import intersection  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import intersectionWith  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import intersectionWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import traverseMaybeWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldr  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldl  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldr_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldl_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldrWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldlWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldrWithKey_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldlWithKey_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import foldMapWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import delete  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import update  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateLookupWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import alter  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import filter  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import filterWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import restrictKeys  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import withoutKeys  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import takeWhileAntitone  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import dropWhileAntitone  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import mapMaybe  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import mapMaybeWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import isSubmapOf  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import isSubmapOfBy  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOf  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOfBy  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import lookupIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import findIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import elemAt  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateAt  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import deleteAt  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import take  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import drop  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import findMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import findMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import deleteMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import deleteMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import deleteFindMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import deleteFindMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateMinWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import updateMaxWithKey  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import valid  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import Map  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Data.Set.NonEmpty import NESet  #91 (line in Coconut source)
from prelude.Data.These import That  #92 (line in Coconut source)
from prelude.Data.These import These  #92 (line in Coconut source)
from prelude.Data.These import These_  #92 (line in Coconut source)
from prelude.Data.These import This  #92 (line in Coconut source)

V = T.TypeVar("V")  #94 (line in Coconut source)
W = T.TypeVar("W")  #95 (line in Coconut source)

# (of a NonEmpty or a list, which are too alike for pyright to tell apart)
_elements: _coconut.typing.Callable[[T.Any], T.Any] = _toList  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #101 (line in Coconut source)
class NEMap(frozendict[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #101 (line in Coconut source)
    """
    data NEMap k a
    -- NEMap(m) throws an error if m is empty; see nonEmptyMap
    """  #105 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def __new__(cls, *args: T.Any) -> T.Self:  #107 (line in Coconut source)
        m = super().__new__(cls, *args)  #108 (line in Coconut source)
        if m:  #109 (line in Coconut source)
            return m  #109 (line in Coconut source)
        return _coconut_tail_call_of(error)("NEMap: empty map")  #109 (line in Coconut source)


# From and to maps:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #109 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def nonEmptyMap(m: T.Mapping[T.Any, V]) -> Maybe[NEMap[T.Any, V]]:  #115 (line in Coconut source)
    """
    nonEmptyMap :: Map k a -> Maybe (NEMap k a)
    """  #118 (line in Coconut source)
    if m:  #119 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NEMap(m))  #119 (line in Coconut source)
    return nothing  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmptyMap)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def toMap(m: NEMap[T.Any, V]) -> T.Mapping[T.Any, V]:  #122 (line in Coconut source)
    """
    toMap :: NEMap k a -> Map k a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(m)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def withNonEmpty(default: W, func: _coconut.typing.Callable[[NEMap[T.Any, V]], W], m: T.Mapping[T.Any, V]) -> W:  #129 (line in Coconut source)
    """
    withNonEmpty :: r -> (NEMap k a -> r) -> Map k a -> r
    """  #132 (line in Coconut source)
    if m:  #133 (line in Coconut source)
        return _coconut_tail_call_of(func)(NEMap(m))  #133 (line in Coconut source)
    return default  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNonEmpty)  #129 (line in Coconut source)


def unsafeFromMap(m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #136 (line in Coconut source)
    """
    unsafeFromMap :: Map k a -> NEMap k a
    -- an error if it's empty
    """  #140 (line in Coconut source)
    return NEMap(m)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromMap)  #136 (line in Coconut source)


def insertMap(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #144 (line in Coconut source)
    """
    insertMap :: Ord k => k -> a -> Map k a -> NEMap k a
    """  #147 (line in Coconut source)
    return NEMap(_Map.insert(k, v, m))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMap)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def insert(k: T.Any, v: V, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #151 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> NEMap k a -> NEMap k a
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(insertMap)(k, v, m)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #151 (line in Coconut source)


def insertMapWith(  #158 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #159 (line in Coconut source)
    k: T.Any,  #160 (line in Coconut source)
    v: V,  #161 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #162 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #163 (line in Coconut source)
    """
    insertMapWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> NEMap k a
    """  #166 (line in Coconut source)
    return NEMap(_Map.insertWith(func, k, v, m))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMapWith)  #158 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def insertWith(  #170 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #171 (line in Coconut source)
    k: T.Any,  #172 (line in Coconut source)
    v: V,  #173 (line in Coconut source)
    m: NEMap[T.Any, V]  #174 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #175 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> NEMap k a -> NEMap k a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(insertMapWith)(func, k, v, m)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #170 (line in Coconut source)


def insertMapWithKey(  #182 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #183 (line in Coconut source)
    k: T.Any,  #184 (line in Coconut source)
    v: V,  #185 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #186 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #187 (line in Coconut source)
    """
    insertMapWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> NEMap k a
    """  #190 (line in Coconut source)
    return NEMap(_Map.insertWithKey(func, k, v, m))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMapWithKey)  #182 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def insertWithKey(  #194 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #195 (line in Coconut source)
    k: T.Any,  #196 (line in Coconut source)
    v: V,  #197 (line in Coconut source)
    m: NEMap[T.Any, V]  #198 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #199 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> NEMap k a -> NEMap k a
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(insertMapWithKey)(func, k, v, m)  #203 (line in Coconut source)


#: insertMapMin, insertMapMax :: k -> a -> Map k a -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #194 (line in Coconut source)


insertMapMin = insertMap  #207 (line in Coconut source)
insertMapMax = insertMap  #208 (line in Coconut source)


def insertLookupWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], NEMap[T.Any, V]]):  #211 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> NEMap k a -> (Maybe a, NEMap k a)
    """  #214 (line in Coconut source)
    return (_Map.lookup(k, m), insertWithKey(func, k, v, m))  #215 (line in Coconut source)


# Construction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #211 (line in Coconut source)


def singleton(k: T.Any, v: V) -> NEMap[T.Any, V]:  #221 (line in Coconut source)
    """
    singleton :: k -> a -> NEMap k a
    """  #224 (line in Coconut source)
    return NEMap({k: v})  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #221 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: NESet[T.Any]) -> NEMap[T.Any, V]:  #228 (line in Coconut source)
    """
    fromSet :: (k -> a) -> NESet k -> NEMap k a
    """  #231 (line in Coconut source)
    return NEMap(_Map.fromSet(func, keys))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #228 (line in Coconut source)


def fromList(items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #235 (line in Coconut source)
    """
    fromList :: Ord k => NonEmpty (k, a) -> NEMap k a
    -- items can also be a list, if it isn't empty
    """  #239 (line in Coconut source)
    return NEMap(_Map.fromList(_elements(items)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #235 (line in Coconut source)


def fromListWith(func: _coconut.typing.Callable[[V, V], V], items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #243 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
    """  #246 (line in Coconut source)
    return NEMap(_Map.fromListWith(func, _elements(items)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #243 (line in Coconut source)


def fromListWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #250 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
    """  #253 (line in Coconut source)
    return NEMap(_Map.fromListWithKey(func, _elements(items)))  #254 (line in Coconut source)


#: fromAscList, fromDistinctAscList, fromDescList, fromDistinctDescList :: NonEmpty (k, a) -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #250 (line in Coconut source)


fromAscList = fromList  #258 (line in Coconut source)
fromDistinctAscList = fromList  #259 (line in Coconut source)
fromDescList = fromList  #260 (line in Coconut source)
fromDistinctDescList = fromList  #261 (line in Coconut source)

#: fromAscListWith, fromDescListWith :: Eq k => (a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
fromAscListWith = fromListWith  #264 (line in Coconut source)
fromDescListWith = fromListWith  #265 (line in Coconut source)

#: fromAscListWithKey, fromDescListWithKey :: Eq k => (k -> a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
fromAscListWithKey = fromListWithKey  #268 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #269 (line in Coconut source)


# Changing and combining:


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #275 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> NEMap k a -> NEMap k a
    """  #278 (line in Coconut source)
    return NEMap(_Map.adjust(func, k, m))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #275 (line in Coconut source)


def adjustWithKey(  #282 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], V],  #283 (line in Coconut source)
    k: T.Any,  #284 (line in Coconut source)
    m: NEMap[T.Any, V]  #285 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #286 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> NEMap k a -> NEMap k a
    """  #289 (line in Coconut source)
    return NEMap(_Map.adjustWithKey(func, k, m))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #282 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def adjustAt(func: _coconut.typing.Callable[[T.Any, V], V], i: int, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #293 (line in Coconut source)
    """
    adjustAt :: (k -> a -> a) -> Int -> NEMap k a -> NEMap k a
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.elemAt(i, m)[0], m)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustAt)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def adjustMin(func: _coconut.typing.Callable[[V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #300 (line in Coconut source)
    """
    adjustMin :: (a -> a) -> NEMap k a -> NEMap k a
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(func, _Map.findMin(m)[0], m)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMin)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def adjustMinWithKey(func: _coconut.typing.Callable[[T.Any, V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #307 (line in Coconut source)
    """
    adjustMinWithKey :: (k -> a -> a) -> NEMap k a -> NEMap k a
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.findMin(m)[0], m)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMinWithKey)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def adjustMax(func: _coconut.typing.Callable[[V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #314 (line in Coconut source)
    """
    adjustMax :: (a -> a) -> NEMap k a -> NEMap k a
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(func, _Map.findMax(m)[0], m)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMax)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def adjustMaxWithKey(func: _coconut.typing.Callable[[T.Any, V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #321 (line in Coconut source)
    """
    adjustMaxWithKey :: (k -> a -> a) -> NEMap k a -> NEMap k a
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.findMax(m)[0], m)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMaxWithKey)  #321 (line in Coconut source)


def upsert(func: _coconut.typing.Callable[[Maybe[V]], V], k: T.Any, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #328 (line in Coconut source)
    """
    alter' :: Ord k => (Maybe a -> a) -> k -> NEMap k a -> NEMap k a
    -- alter, for a function that always keeps something
    """  #332 (line in Coconut source)
    return NEMap(_Map.upsert(func, k, m))  #333 (line in Coconut source)


#: alter' :: Ord k => (Maybe a -> a) -> k -> NEMap k a -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #328 (line in Coconut source)


alter_ = upsert  #337 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def alterF_(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: NEMap[T.Any, V]) -> T.Any:  #340 (line in Coconut source)
    """
    alterF' :: (Ord k, Functor f) => (Maybe a -> f a) -> k -> NEMap k a -> f (NEMap k a)
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda v: insert(k, v, m), func(_Map.lookup(k, m)))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF_)  #340 (line in Coconut source)


def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #347 (line in Coconut source)
    """
    union :: Ord k => NEMap k a -> NEMap k a -> NEMap k a
    -- only one of them has to be an NEMap
    """  #351 (line in Coconut source)
    return NEMap(_Map.union(m1, m2))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #347 (line in Coconut source)


def unionWith(  #355 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #356 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #357 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #358 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #359 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> NEMap k a -> NEMap k a -> NEMap k a
    """  #362 (line in Coconut source)
    return NEMap(_Map.unionWith(func, m1, m2))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #355 (line in Coconut source)


def unionWithKey(  #366 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #367 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #368 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #369 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #370 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> NEMap k a -> NEMap k a -> NEMap k a
    """  #373 (line in Coconut source)
    return NEMap(_Map.unionWithKey(func, m1, m2))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #366 (line in Coconut source)


def unions(ms: _coconut.typing.Union[NonEmpty[NEMap[T.Any, V]], _coconut.typing.Iterable[NEMap[T.Any, V]]]) -> NEMap[T.Any, V]:  #377 (line in Coconut source)
    """
    unions :: (Foldable1 f, Ord k) => f (NEMap k a) -> NEMap k a
    """  #380 (line in Coconut source)
    return NEMap(_Map.unions(_elements(ms)))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #377 (line in Coconut source)


def unionsWith(  #384 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #385 (line in Coconut source)
    ms: _coconut.typing.Union[NonEmpty[NEMap[T.Any, V]], _coconut.typing.Iterable[NEMap[T.Any, V]]]  #386 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #387 (line in Coconut source)
    """
    unionsWith :: (Foldable1 f, Ord k) => (a -> a -> a) -> f (NEMap k a) -> NEMap k a
    """  #390 (line in Coconut source)
    return NEMap(_Map.unionsWith(func, _elements(ms)))  #391 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #384 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: NEMap[T.Any, V]) -> NEMap[T.Any, W]:  #397 (line in Coconut source)
    """
    map :: (a -> b) -> NEMap k a -> NEMap k b
    """  #400 (line in Coconut source)
    return NEMap(_Map.map(func, m))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #397 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: NEMap[T.Any, V]) -> NEMap[T.Any, W]:  #404 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> NEMap k a -> NEMap k b
    """  #407 (line in Coconut source)
    return NEMap(_Map.mapWithKey(func, m))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: NEMap[T.Any, V]) -> T.Any:  #411 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> NEMap k a -> t (NEMap k b)
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(NEMap, _Map.traverseWithKey(func, m))  #415 (line in Coconut source)


#: traverseWithKey1 :: Apply t => (k -> a -> t b) -> NEMap k a -> t (NEMap k b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #411 (line in Coconut source)


traverseWithKey1 = traverseWithKey  #419 (line in Coconut source)


def mapAccum(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, NEMap[T.Any, W]]):  #422 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #425 (line in Coconut source)
    _coconut_where_end_0, _coconut_where_mapped_0 = _Map.mapAccum(func, acc, m)  #427 (line in Coconut source)


    return (_coconut_where_end_0, NEMap(_coconut_where_mapped_0))  #426 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #422 (line in Coconut source)


def mapAccumWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, NEMap[T.Any, W]]):  #430 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #433 (line in Coconut source)
    _coconut_where_end_1, _coconut_where_mapped_1 = _Map.mapAccumWithKey(func, acc, m)  #435 (line in Coconut source)


    return (_coconut_where_end_1, NEMap(_coconut_where_mapped_1))  #434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #430 (line in Coconut source)


def mapAccumRWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, NEMap[T.Any, W]]):  #438 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #441 (line in Coconut source)
    _coconut_where_end_2, _coconut_where_mapped_2 = _Map.mapAccumRWithKey(func, acc, m)  #443 (line in Coconut source)


    return (_coconut_where_end_2, NEMap(_coconut_where_mapped_2))  #442 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #438 (line in Coconut source)


def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #446 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
    """  #449 (line in Coconut source)
    return NEMap(_Map.mapKeys(func, m))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #446 (line in Coconut source)


def mapKeysWith(  #453 (line in Coconut source)
    combine: _coconut.typing.Callable[[V, V], V],  #454 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #455 (line in Coconut source)
    m: NEMap[T.Any, V]  #456 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #457 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
    """  #460 (line in Coconut source)
    return NEMap(_Map.mapKeysWith(combine, func, m))  #461 (line in Coconut source)


#: mapKeysMonotonic :: (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #453 (line in Coconut source)


mapKeysMonotonic = mapKeys  #465 (line in Coconut source)


# As lists:


@_coconut_tco  #471 (line in Coconut source)
def elems(m: NEMap[T.Any, V]) -> NonEmpty[V]:  #471 (line in Coconut source)
    """
    elems :: NEMap k a -> NonEmpty a
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.elems(m))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def keys(m: NEMap[T.Any, V]) -> NonEmpty[T.Any]:  #478 (line in Coconut source)
    """
    keys :: NEMap k a -> NonEmpty k
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.keys(m))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #478 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def keysSet(m: NEMap[T.Any, V]) -> NESet[T.Any]:  #485 (line in Coconut source)
    """
    keysSet :: NEMap k a -> NESet k
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(NESet)(m)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #485 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def toList(m: NEMap[T.Any, V]) -> NonEmpty[(_coconut.typing.Tuple[T.Any, V])]:  #492 (line in Coconut source)
    """
    toList :: NEMap k a -> NonEmpty (k, a)
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.toList(m))  #496 (line in Coconut source)


#: assocs, toAscList :: NEMap k a -> NonEmpty (k, a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #492 (line in Coconut source)


assocs = toList  #500 (line in Coconut source)
toAscList = toList  #501 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def toDescList(m: NEMap[T.Any, V]) -> NonEmpty[(_coconut.typing.Tuple[T.Any, V])]:  #504 (line in Coconut source)
    """
    toDescList :: NEMap k a -> NonEmpty (k, a)
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.toDescList(m))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #504 (line in Coconut source)


def minView(m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[V, T.Mapping[T.Any, V]]):  #511 (line in Coconut source)
    """
    minView :: NEMap k a -> (a, Map k a)
    """  #514 (line in Coconut source)
    ((_coconut_where___0, _coconut_where_v_0), _coconut_where_rest_0) = _Map.deleteFindMin(m)  #516 (line in Coconut source)


    return (_coconut_where_v_0, _coconut_where_rest_0)  #515 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #511 (line in Coconut source)


def maxView(m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[V, T.Mapping[T.Any, V]]):  #519 (line in Coconut source)
    """
    maxView :: NEMap k a -> (a, Map k a)
    """  #522 (line in Coconut source)
    ((_coconut_where___1, _coconut_where_v_1), _coconut_where_rest_1) = _Map.deleteFindMax(m)  #524 (line in Coconut source)


# Splitting:


    return (_coconut_where_v_1, _coconut_where_rest_1)  #523 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #519 (line in Coconut source)


if TYPE_CHECKING:  #530 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    def _these(parts: (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, W]])) -> These_[NEMap[T.Any, V], NEMap[T.Any, W]]:  #530 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #530 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #530 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #530 (line in Coconut source)
                pass  #530 (line in Coconut source)
            else:  #530 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #530 (line in Coconut source)
        _coconut_case_item_0 = parts  #533 (line in Coconut source)
        if _coconut.bool():  #533 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #533 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #533 (line in Coconut source)
            _coconut_case_left_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #533 (line in Coconut source)
            _coconut_case_right_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #533 (line in Coconut source)
            if not _coconut_case_right_0:  #533 (line in Coconut source)
                return This(NEMap(_coconut_case_left_0))  #533 (line in Coconut source)
        _coconut_case_item_1 = parts  #534 (line in Coconut source)
        if _coconut.bool():  #534 (line in Coconut source)
            _coconut_case_right_1 = _coconut_sentinel  #534 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #534 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #534 (line in Coconut source)
            _coconut_case_left_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #534 (line in Coconut source)
            if not _coconut_case_left_1:  #534 (line in Coconut source)
                return That(NEMap(_coconut_case_right_1))  #534 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #535 (line in Coconut source)
            _coconut_case_left_2 = _coconut_case_right_2 = _coconut_sentinel  #535 (line in Coconut source)
            return These(NEMap(_coconut_case_left_2), NEMap(_coconut_case_right_2))  #535 (line in Coconut source)


        raise _coconut.NotImplementedError  #530 (line in Coconut source)
else:  #530 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, W]])', "return": 'These_[NEMap[T.Any, V], NEMap[T.Any, W]]'})  #531 (line in Coconut source)
    def _these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #530 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #530 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #530 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
        if not _coconut_match_check_0:  #533 (line in Coconut source)
            if _coconut_match_args_len == 1:  #533 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #533 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #533 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_0[0]  #533 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_0[1]  #533 (line in Coconut source)
                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                        _coconut_match_check_0 = True  #533 (line in Coconut source)
            if _coconut_match_check_0:  #533 (line in Coconut source)
                left = _coconut_match_set_name_left  #533 (line in Coconut source)
                right = _coconut_match_set_name_right  #533 (line in Coconut source)
                if not right:  #533 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #533 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #533 (line in Coconut source)

                    return _coconut_tail_call_of(This)(NEMap(left))  #533 (line in Coconut source)
                else:  #533 (line in Coconut source)
                    _coconut_match_check_0 = False  #533 (line in Coconut source)

        if not _coconut_match_check_0:  #534 (line in Coconut source)
            if _coconut_match_args_len == 1:  #534 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #534 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #534 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[0]  #534 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_1[1]  #534 (line in Coconut source)
                    if not _coconut_match_kwargs:  #534 (line in Coconut source)
                        _coconut_match_check_0 = True  #534 (line in Coconut source)
            if _coconut_match_check_0:  #534 (line in Coconut source)
                left = _coconut_match_set_name_left  #534 (line in Coconut source)
                right = _coconut_match_set_name_right  #534 (line in Coconut source)
                if not left:  #534 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #534 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #534 (line in Coconut source)

                    return _coconut_tail_call_of(That)(NEMap(right))  #534 (line in Coconut source)
                else:  #534 (line in Coconut source)
                    _coconut_match_check_0 = False  #534 (line in Coconut source)

        if not _coconut_match_check_0:  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #535 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #535 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_2[0]  #535 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_2[1]  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_0 = True  #535 (line in Coconut source)
            if _coconut_match_check_0:  #535 (line in Coconut source)
                left = _coconut_match_set_name_left  #535 (line in Coconut source)
                right = _coconut_match_set_name_right  #535 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #535 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #535 (line in Coconut source)

                return _coconut_tail_call_of(These)(NEMap(left), NEMap(right))  #535 (line in Coconut source)



        if _coconut_match_check_0 is False:  #530 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _these:', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)




@_coconut_tco  #538 (line in Coconut source)
def partition(  #538 (line in Coconut source)
    pred: _coconut.typing.Callable[[V], bool],  #539 (line in Coconut source)
    m: NEMap[T.Any, V]  #540 (line in Coconut source)
    ) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #541 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.partition(pred, m))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #538 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def partitionWithKey(  #548 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, V], bool],  #549 (line in Coconut source)
    m: NEMap[T.Any, V]  #550 (line in Coconut source)
    ) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #551 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.partitionWithKey(pred, m))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #548 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def spanAntitone(  #558 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #559 (line in Coconut source)
    m: NEMap[T.Any, V]  #560 (line in Coconut source)
    ) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #561 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.spanAntitone(pred, m))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #558 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def splitAt(n: int, m: NEMap[T.Any, V]) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #568 (line in Coconut source)
    """
    splitAt :: Int -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.splitAt(n, m))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def mapEither(  #575 (line in Coconut source)
    func: _coconut.typing.Callable[[V], Either[T.Any, T.Any]],  #576 (line in Coconut source)
    m: NEMap[T.Any, V]  #577 (line in Coconut source)
    ) -> These_[NEMap[T.Any, T.Any], NEMap[T.Any, T.Any]]:  #578 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> NEMap k a -> These (NEMap k b) (NEMap k c)
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.mapEither(func, m))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #575 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def mapEitherWithKey(  #585 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Either[T.Any, T.Any]],  #586 (line in Coconut source)
    m: NEMap[T.Any, V]  #587 (line in Coconut source)
    ) -> These_[NEMap[T.Any, T.Any], NEMap[T.Any, T.Any]]:  #588 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> NEMap k a -> These (NEMap k b) (NEMap k c)
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.mapEitherWithKey(func, m))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #585 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def split(  #595 (line in Coconut source)
    k: T.Any,  #596 (line in Coconut source)
    m: NEMap[T.Any, V]  #597 (line in Coconut source)
    ) -> Maybe[These_[NEMap[T.Any, V], NEMap[T.Any, V]]]:  #598 (line in Coconut source)
    """
    split :: Ord k => k -> NEMap k a -> Maybe (These (NEMap k a) (NEMap k a))
    -- what's before k, and what's after it
    """  #602 (line in Coconut source)
    _coconut_where_parts_0 = _Map.split(k, m)  #604 (line in Coconut source)


    if any(_coconut_where_parts_0):  #603 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_these(_coconut_where_parts_0))  #603 (line in Coconut source)
    return nothing  #603 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #595 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def splitLookup(  #607 (line in Coconut source)
    k: T.Any,  #608 (line in Coconut source)
    m: NEMap[T.Any, V]  #609 (line in Coconut source)
    ) -> These_[V, These_[NEMap[T.Any, V], NEMap[T.Any, V]]]:  #610 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> NEMap k a -> These a (These (NEMap k a) (NEMap k a))
    -- what k has, and what split gives
    """  #614 (line in Coconut source)
    _coconut_case_match_to_0 = (_Map.lookup(k, m), split(k, m))  #615 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #616 (line in Coconut source)
    if TYPE_CHECKING:  #616 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #616 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_sentinel  #616 (line in Coconut source)
        _coconut_match_set_name_parts = _coconut_sentinel  #616 (line in Coconut source)
        v = _coconut_sentinel  #616 (line in Coconut source)
        parts = _coconut_sentinel  #616 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #616 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_0[0]  #616 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_0[1]  #616 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_3, Just)) and (_coconut.isinstance(_coconut_match_temp_4, Just)):  #616 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #616 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #616 (line in Coconut source)
            if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #616 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_5[0]  #616 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_6[0]  #616 (line in Coconut source)
                _coconut_case_match_check_0 = True  #616 (line in Coconut source)
    if _coconut_case_match_check_0:  #616 (line in Coconut source)
        v = _coconut_match_set_name_v  #616 (line in Coconut source)
        parts = _coconut_match_set_name_parts  #616 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #616 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(v), Just(parts)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #616 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #616 (line in Coconut source)
        return _coconut_tail_call_of(These)(v, parts)  #617 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #618 (line in Coconut source)
        if not TYPE_CHECKING:  #618 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #618 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #618 (line in Coconut source)
            if TYPE_CHECKING:  #618 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #618 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #618 (line in Coconut source)
                v = _coconut_sentinel  #618 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #618 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0[0]  #618 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #618 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #618 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_8[0]  #618 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #618 (line in Coconut source)
            if _coconut_case_match_check_0:  #618 (line in Coconut source)
                v = _coconut_match_set_name_v  #618 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #618 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(v), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #618 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #618 (line in Coconut source)
            return _coconut_tail_call_of(This)(v)  #619 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #620 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #620 (line in Coconut source)
            if TYPE_CHECKING:  #620 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #620 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #620 (line in Coconut source)
                parts = _coconut_sentinel  #620 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #620 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_case_match_to_0[1]  #620 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just):  #620 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #620 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #620 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_10[0]  #620 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #620 (line in Coconut source)
            if _coconut_case_match_check_0:  #620 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #620 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #620 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(parts)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #620 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #620 (line in Coconut source)
            return _coconut_tail_call_of(That)(parts)  #621 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #622 (line in Coconut source)
        return _coconut_tail_call_of(error)("NEMap: empty map")  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #607 (line in Coconut source)


def splitRoot(m: NEMap[T.Any, V]) -> T.List[NEMap[T.Any, V]]:  #626 (line in Coconut source)
    """
    splitRoot :: NEMap k a -> NonEmpty (NEMap k a)
    """  #629 (line in Coconut source)
    return [NEMap(part) for part in _Map.splitRoot(m) if part]  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #626 (line in Coconut source)


__all__ = [  #633 (line in Coconut source)
    "NEMap",  #634 (line in Coconut source)
    "nonEmptyMap",  #635 (line in Coconut source)
    "toMap",  #636 (line in Coconut source)
    "withNonEmpty",  #637 (line in Coconut source)
    "unsafeFromMap",  #638 (line in Coconut source)
    "insertMap",  #639 (line in Coconut source)
    "insert",  #640 (line in Coconut source)
    "insertMapWith",  #641 (line in Coconut source)
    "insertWith",  #642 (line in Coconut source)
    "insertMapWithKey",  #643 (line in Coconut source)
    "insertWithKey",  #644 (line in Coconut source)
    "insertMapMin",  #645 (line in Coconut source)
    "insertMapMax",  #646 (line in Coconut source)
    "insertLookupWithKey",  #647 (line in Coconut source)
    "singleton",  #648 (line in Coconut source)
    "fromSet",  #649 (line in Coconut source)
    "fromList",  #650 (line in Coconut source)
    "fromListWith",  #651 (line in Coconut source)
    "fromListWithKey",  #652 (line in Coconut source)
    "fromAscList",  #653 (line in Coconut source)
    "foldr1",  #654 (line in Coconut source)
    "foldl1",  #655 (line in Coconut source)
    "fromDistinctAscList",  #656 (line in Coconut source)
    "fromDescList",  #657 (line in Coconut source)
    "fromDistinctDescList",  #658 (line in Coconut source)
    "fromAscListWith",  #659 (line in Coconut source)
    "fromDescListWith",  #660 (line in Coconut source)
    "fromAscListWithKey",  #661 (line in Coconut source)
    "fromDescListWithKey",  #662 (line in Coconut source)
    "adjust",  #663 (line in Coconut source)
    "adjustWithKey",  #664 (line in Coconut source)
    "adjustAt",  #665 (line in Coconut source)
    "adjustMin",  #666 (line in Coconut source)
    "adjustMinWithKey",  #667 (line in Coconut source)
    "adjustMax",  #668 (line in Coconut source)
    "adjustMaxWithKey",  #669 (line in Coconut source)
    "upsert",  #670 (line in Coconut source)
    "alter_",  #671 (line in Coconut source)
    "alterF_",  #672 (line in Coconut source)
    "union",  #673 (line in Coconut source)
    "unionWith",  #674 (line in Coconut source)
    "unionWithKey",  #675 (line in Coconut source)
    "unions",  #676 (line in Coconut source)
    "unionsWith",  #677 (line in Coconut source)
    "map",  #678 (line in Coconut source)
    "mapWithKey",  #679 (line in Coconut source)
    "traverseWithKey",  #680 (line in Coconut source)
    "traverseWithKey1",  #681 (line in Coconut source)
    "mapAccum",  #682 (line in Coconut source)
    "mapAccumWithKey",  #683 (line in Coconut source)
    "mapAccumRWithKey",  #684 (line in Coconut source)
    "mapKeys",  #685 (line in Coconut source)
    "mapKeysWith",  #686 (line in Coconut source)
    "mapKeysMonotonic",  #687 (line in Coconut source)
    "elems",  #688 (line in Coconut source)
    "keys",  #689 (line in Coconut source)
    "keysSet",  #690 (line in Coconut source)
    "toList",  #691 (line in Coconut source)
    "assocs",  #692 (line in Coconut source)
    "toAscList",  #693 (line in Coconut source)
    "toDescList",  #694 (line in Coconut source)
    "minView",  #695 (line in Coconut source)
    "maxView",  #696 (line in Coconut source)
    "partition",  #697 (line in Coconut source)
    "partitionWithKey",  #698 (line in Coconut source)
    "spanAntitone",  #699 (line in Coconut source)
    "splitAt",  #700 (line in Coconut source)
    "mapEither",  #701 (line in Coconut source)
    "mapEitherWithKey",  #702 (line in Coconut source)
    "split",  #703 (line in Coconut source)
    "splitLookup",  #704 (line in Coconut source)
    "splitRoot",  #705 (line in Coconut source)
    "alterF",  #706 (line in Coconut source)
    "lookup",  #707 (line in Coconut source)
    "findWithDefault",  #708 (line in Coconut source)
    "member",  #709 (line in Coconut source)
    "notMember",  #710 (line in Coconut source)
    "lookupLT",  #711 (line in Coconut source)
    "lookupGT",  #712 (line in Coconut source)
    "lookupLE",  #713 (line in Coconut source)
    "lookupGE",  #714 (line in Coconut source)
    "size",  #715 (line in Coconut source)
    "difference",  #716 (line in Coconut source)
    "differenceWith",  #717 (line in Coconut source)
    "differenceWithKey",  #718 (line in Coconut source)
    "intersection",  #719 (line in Coconut source)
    "intersectionWith",  #720 (line in Coconut source)
    "intersectionWithKey",  #721 (line in Coconut source)
    "traverseMaybeWithKey",  #722 (line in Coconut source)
    "foldr",  #723 (line in Coconut source)
    "foldl",  #724 (line in Coconut source)
    "foldr_",  #725 (line in Coconut source)
    "foldl_",  #726 (line in Coconut source)
    "foldrWithKey",  #727 (line in Coconut source)
    "foldlWithKey",  #728 (line in Coconut source)
    "foldrWithKey_",  #729 (line in Coconut source)
    "foldlWithKey_",  #730 (line in Coconut source)
    "foldMapWithKey",  #731 (line in Coconut source)
    "delete",  #732 (line in Coconut source)
    "update",  #733 (line in Coconut source)
    "updateWithKey",  #734 (line in Coconut source)
    "updateLookupWithKey",  #735 (line in Coconut source)
    "alter",  #736 (line in Coconut source)
    "filter",  #737 (line in Coconut source)
    "filterWithKey",  #738 (line in Coconut source)
    "restrictKeys",  #739 (line in Coconut source)
    "withoutKeys",  #740 (line in Coconut source)
    "takeWhileAntitone",  #741 (line in Coconut source)
    "dropWhileAntitone",  #742 (line in Coconut source)
    "mapMaybe",  #743 (line in Coconut source)
    "mapMaybeWithKey",  #744 (line in Coconut source)
    "isSubmapOf",  #745 (line in Coconut source)
    "isSubmapOfBy",  #746 (line in Coconut source)
    "isProperSubmapOf",  #747 (line in Coconut source)
    "isProperSubmapOfBy",  #748 (line in Coconut source)
    "lookupIndex",  #749 (line in Coconut source)
    "findIndex",  #750 (line in Coconut source)
    "elemAt",  #751 (line in Coconut source)
    "updateAt",  #752 (line in Coconut source)
    "deleteAt",  #753 (line in Coconut source)
    "take",  #754 (line in Coconut source)
    "drop",  #755 (line in Coconut source)
    "findMin",  #756 (line in Coconut source)
    "findMax",  #757 (line in Coconut source)
    "deleteMin",  #758 (line in Coconut source)
    "deleteMax",  #759 (line in Coconut source)
    "deleteFindMin",  #760 (line in Coconut source)
    "deleteFindMax",  #761 (line in Coconut source)
    "updateMin",  #762 (line in Coconut source)
    "updateMax",  #763 (line in Coconut source)
    "updateMinWithKey",  #764 (line in Coconut source)
    "updateMaxWithKey",  #765 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f"]  #766 (line in Coconut source)
