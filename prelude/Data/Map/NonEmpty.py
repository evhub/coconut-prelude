#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ced189f

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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


def insertMapWith(func: _coconut.typing.Callable[[V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #158 (line in Coconut source)
    """
    insertMapWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> NEMap k a
    """  #161 (line in Coconut source)
    return NEMap(_Map.insertWith(func, k, v, m))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMapWith)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def insertWith(func: _coconut.typing.Callable[[V, V], V], k: T.Any, v: V, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #165 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> NEMap k a -> NEMap k a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(insertMapWith)(func, k, v, m)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #165 (line in Coconut source)


def insertMapWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #172 (line in Coconut source)
    """
    insertMapWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> NEMap k a
    """  #175 (line in Coconut source)
    return NEMap(_Map.insertWithKey(func, k, v, m))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMapWithKey)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def insertWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #179 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> NEMap k a -> NEMap k a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(insertMapWithKey)(func, k, v, m)  #183 (line in Coconut source)


#: insertMapMin, insertMapMax :: k -> a -> Map k a -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #179 (line in Coconut source)


insertMapMin = insertMap  #187 (line in Coconut source)
insertMapMax = insertMap  #188 (line in Coconut source)


def insertLookupWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], NEMap[T.Any, V]]):  #191 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> NEMap k a -> (Maybe a, NEMap k a)
    """  #194 (line in Coconut source)
    return (_Map.lookup(k, m), insertWithKey(func, k, v, m))  #195 (line in Coconut source)


# Construction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #191 (line in Coconut source)


def singleton(k: T.Any, v: V) -> NEMap[T.Any, V]:  #201 (line in Coconut source)
    """
    singleton :: k -> a -> NEMap k a
    """  #204 (line in Coconut source)
    return NEMap({k: v})  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #201 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: NESet[T.Any]) -> NEMap[T.Any, V]:  #208 (line in Coconut source)
    """
    fromSet :: (k -> a) -> NESet k -> NEMap k a
    """  #211 (line in Coconut source)
    return NEMap(_Map.fromSet(func, keys))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #208 (line in Coconut source)


def fromList(items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #215 (line in Coconut source)
    """
    fromList :: Ord k => NonEmpty (k, a) -> NEMap k a
    -- items can also be a list, if it isn't empty
    """  #219 (line in Coconut source)
    return NEMap(_Map.fromList(_elements(items)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #215 (line in Coconut source)


def fromListWith(func: _coconut.typing.Callable[[V, V], V], items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #223 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
    """  #226 (line in Coconut source)
    return NEMap(_Map.fromListWith(func, _elements(items)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #223 (line in Coconut source)


def fromListWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #230 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
    """  #233 (line in Coconut source)
    return NEMap(_Map.fromListWithKey(func, _elements(items)))  #234 (line in Coconut source)


#: fromAscList, fromDistinctAscList, fromDescList, fromDistinctDescList :: NonEmpty (k, a) -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #230 (line in Coconut source)


fromAscList = fromList  #238 (line in Coconut source)
fromDistinctAscList = fromList  #239 (line in Coconut source)
fromDescList = fromList  #240 (line in Coconut source)
fromDistinctDescList = fromList  #241 (line in Coconut source)

#: fromAscListWith, fromDescListWith :: Eq k => (a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
fromAscListWith = fromListWith  #244 (line in Coconut source)
fromDescListWith = fromListWith  #245 (line in Coconut source)

#: fromAscListWithKey, fromDescListWithKey :: Eq k => (k -> a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
fromAscListWithKey = fromListWithKey  #248 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #249 (line in Coconut source)


# Changing and combining:


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #255 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> NEMap k a -> NEMap k a
    """  #258 (line in Coconut source)
    return NEMap(_Map.adjust(func, k, m))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #255 (line in Coconut source)


def adjustWithKey(func: _coconut.typing.Callable[[T.Any, V], V], k: T.Any, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #262 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> NEMap k a -> NEMap k a
    """  #265 (line in Coconut source)
    return NEMap(_Map.adjustWithKey(func, k, m))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def adjustAt(func: _coconut.typing.Callable[[T.Any, V], V], i: int, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #269 (line in Coconut source)
    """
    adjustAt :: (k -> a -> a) -> Int -> NEMap k a -> NEMap k a
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.elemAt(i, m)[0], m)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustAt)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def adjustMin(func: _coconut.typing.Callable[[V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #276 (line in Coconut source)
    """
    adjustMin :: (a -> a) -> NEMap k a -> NEMap k a
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(func, _Map.findMin(m)[0], m)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMin)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def adjustMinWithKey(func: _coconut.typing.Callable[[T.Any, V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #283 (line in Coconut source)
    """
    adjustMinWithKey :: (k -> a -> a) -> NEMap k a -> NEMap k a
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.findMin(m)[0], m)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMinWithKey)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def adjustMax(func: _coconut.typing.Callable[[V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #290 (line in Coconut source)
    """
    adjustMax :: (a -> a) -> NEMap k a -> NEMap k a
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(func, _Map.findMax(m)[0], m)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMax)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def adjustMaxWithKey(func: _coconut.typing.Callable[[T.Any, V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #297 (line in Coconut source)
    """
    adjustMaxWithKey :: (k -> a -> a) -> NEMap k a -> NEMap k a
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.findMax(m)[0], m)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMaxWithKey)  #297 (line in Coconut source)


def upsert(func: _coconut.typing.Callable[[Maybe[V]], V], k: T.Any, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #304 (line in Coconut source)
    """
    alter' :: Ord k => (Maybe a -> a) -> k -> NEMap k a -> NEMap k a
    -- alter, for a function that always keeps something
    """  #308 (line in Coconut source)
    return NEMap(_Map.upsert(func, k, m))  #309 (line in Coconut source)


#: alter' :: Ord k => (Maybe a -> a) -> k -> NEMap k a -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #304 (line in Coconut source)


alter_ = upsert  #313 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def alterF_(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: NEMap[T.Any, V]) -> T.Any:  #316 (line in Coconut source)
    """
    alterF' :: (Ord k, Functor f) => (Maybe a -> f a) -> k -> NEMap k a -> f (NEMap k a)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda v: insert(k, v, m), func(_Map.lookup(k, m)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF_)  #316 (line in Coconut source)


def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #323 (line in Coconut source)
    """
    union :: Ord k => NEMap k a -> NEMap k a -> NEMap k a
    -- only one of them has to be an NEMap
    """  #327 (line in Coconut source)
    return NEMap(_Map.union(m1, m2))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #323 (line in Coconut source)


def unionWith(func: _coconut.typing.Callable[[V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #331 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> NEMap k a -> NEMap k a -> NEMap k a
    """  #334 (line in Coconut source)
    return NEMap(_Map.unionWith(func, m1, m2))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #331 (line in Coconut source)


def unionWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #338 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> NEMap k a -> NEMap k a -> NEMap k a
    """  #341 (line in Coconut source)
    return NEMap(_Map.unionWithKey(func, m1, m2))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #338 (line in Coconut source)


def unions(ms: _coconut.typing.Union[NonEmpty[NEMap[T.Any, V]], _coconut.typing.Iterable[NEMap[T.Any, V]]]) -> NEMap[T.Any, V]:  #345 (line in Coconut source)
    """
    unions :: (Foldable1 f, Ord k) => f (NEMap k a) -> NEMap k a
    """  #348 (line in Coconut source)
    return NEMap(_Map.unions(_elements(ms)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #345 (line in Coconut source)


def unionsWith(func: _coconut.typing.Callable[[V, V], V], ms: _coconut.typing.Union[NonEmpty[NEMap[T.Any, V]], _coconut.typing.Iterable[NEMap[T.Any, V]]]) -> NEMap[T.Any, V]:  #352 (line in Coconut source)
    """
    unionsWith :: (Foldable1 f, Ord k) => (a -> a -> a) -> f (NEMap k a) -> NEMap k a
    """  #355 (line in Coconut source)
    return NEMap(_Map.unionsWith(func, _elements(ms)))  #356 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #352 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: NEMap[T.Any, V]) -> NEMap[T.Any, W]:  #362 (line in Coconut source)
    """
    map :: (a -> b) -> NEMap k a -> NEMap k b
    """  #365 (line in Coconut source)
    return NEMap(_Map.map(func, m))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #362 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: NEMap[T.Any, V]) -> NEMap[T.Any, W]:  #369 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> NEMap k a -> NEMap k b
    """  #372 (line in Coconut source)
    return NEMap(_Map.mapWithKey(func, m))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: NEMap[T.Any, V]) -> T.Any:  #376 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> NEMap k a -> t (NEMap k b)
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(NEMap, _Map.traverseWithKey(func, m))  #380 (line in Coconut source)


#: traverseWithKey1 :: Apply t => (k -> a -> t b) -> NEMap k a -> t (NEMap k b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #376 (line in Coconut source)


traverseWithKey1 = traverseWithKey  #384 (line in Coconut source)


def mapAccum(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, NEMap[T.Any, W]]):  #387 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #390 (line in Coconut source)
    _coconut_where_end_0, _coconut_where_mapped_0 = _Map.mapAccum(func, acc, m)  #392 (line in Coconut source)


    return (_coconut_where_end_0, NEMap(_coconut_where_mapped_0))  #391 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #387 (line in Coconut source)


def mapAccumWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, NEMap[T.Any, W]]):  #395 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #398 (line in Coconut source)
    _coconut_where_end_1, _coconut_where_mapped_1 = _Map.mapAccumWithKey(func, acc, m)  #400 (line in Coconut source)


    return (_coconut_where_end_1, NEMap(_coconut_where_mapped_1))  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #395 (line in Coconut source)


def mapAccumRWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, NEMap[T.Any, W]]):  #403 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #406 (line in Coconut source)
    _coconut_where_end_2, _coconut_where_mapped_2 = _Map.mapAccumRWithKey(func, acc, m)  #408 (line in Coconut source)


    return (_coconut_where_end_2, NEMap(_coconut_where_mapped_2))  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #403 (line in Coconut source)


def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #411 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
    """  #414 (line in Coconut source)
    return NEMap(_Map.mapKeys(func, m))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #411 (line in Coconut source)


def mapKeysWith(combine: _coconut.typing.Callable[[V, V], V], func: _coconut.typing.Callable[[T.Any], T.Any], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #418 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
    """  #421 (line in Coconut source)
    return NEMap(_Map.mapKeysWith(combine, func, m))  #422 (line in Coconut source)


#: mapKeysMonotonic :: (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #418 (line in Coconut source)


mapKeysMonotonic = mapKeys  #426 (line in Coconut source)


# As lists:


@_coconut_tco  #432 (line in Coconut source)
def elems(m: NEMap[T.Any, V]) -> NonEmpty[V]:  #432 (line in Coconut source)
    """
    elems :: NEMap k a -> NonEmpty a
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.elems(m))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def keys(m: NEMap[T.Any, V]) -> NonEmpty[T.Any]:  #439 (line in Coconut source)
    """
    keys :: NEMap k a -> NonEmpty k
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.keys(m))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def keysSet(m: NEMap[T.Any, V]) -> NESet[T.Any]:  #446 (line in Coconut source)
    """
    keysSet :: NEMap k a -> NESet k
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(NESet)(m)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def toList(m: NEMap[T.Any, V]) -> NonEmpty[(_coconut.typing.Tuple[T.Any, V])]:  #453 (line in Coconut source)
    """
    toList :: NEMap k a -> NonEmpty (k, a)
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.toList(m))  #457 (line in Coconut source)


#: assocs, toAscList :: NEMap k a -> NonEmpty (k, a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #453 (line in Coconut source)


assocs = toList  #461 (line in Coconut source)
toAscList = toList  #462 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def toDescList(m: NEMap[T.Any, V]) -> NonEmpty[(_coconut.typing.Tuple[T.Any, V])]:  #465 (line in Coconut source)
    """
    toDescList :: NEMap k a -> NonEmpty (k, a)
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.toDescList(m))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #465 (line in Coconut source)


def minView(m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[V, T.Mapping[T.Any, V]]):  #472 (line in Coconut source)
    """
    minView :: NEMap k a -> (a, Map k a)
    """  #475 (line in Coconut source)
    ((_coconut_where___0, _coconut_where_v_0), _coconut_where_rest_0) = _Map.deleteFindMin(m)  #477 (line in Coconut source)


    return (_coconut_where_v_0, _coconut_where_rest_0)  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #472 (line in Coconut source)


def maxView(m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[V, T.Mapping[T.Any, V]]):  #480 (line in Coconut source)
    """
    maxView :: NEMap k a -> (a, Map k a)
    """  #483 (line in Coconut source)
    ((_coconut_where___1, _coconut_where_v_1), _coconut_where_rest_1) = _Map.deleteFindMax(m)  #485 (line in Coconut source)


# Splitting:


    return (_coconut_where_v_1, _coconut_where_rest_1)  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #480 (line in Coconut source)


if TYPE_CHECKING:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def _these(parts: (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, W]])) -> These_[NEMap[T.Any, V], NEMap[T.Any, W]]:  #491 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #491 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #491 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #491 (line in Coconut source)
                pass  #491 (line in Coconut source)
            else:  #491 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #491 (line in Coconut source)
        _coconut_case_item_0 = parts  #494 (line in Coconut source)
        if _coconut.bool():  #494 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #494 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #494 (line in Coconut source)
            _coconut_case_left_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #494 (line in Coconut source)
            _coconut_case_right_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #494 (line in Coconut source)
            if not _coconut_case_right_0:  #494 (line in Coconut source)
                return This(NEMap(_coconut_case_left_0))  #494 (line in Coconut source)
        _coconut_case_item_1 = parts  #495 (line in Coconut source)
        if _coconut.bool():  #495 (line in Coconut source)
            _coconut_case_right_1 = _coconut_sentinel  #495 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #495 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #495 (line in Coconut source)
            _coconut_case_left_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #495 (line in Coconut source)
            if not _coconut_case_left_1:  #495 (line in Coconut source)
                return That(NEMap(_coconut_case_right_1))  #495 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #496 (line in Coconut source)
            _coconut_case_left_2 = _coconut_case_right_2 = _coconut_sentinel  #496 (line in Coconut source)
            return These(NEMap(_coconut_case_left_2), NEMap(_coconut_case_right_2))  #496 (line in Coconut source)


        raise _coconut.NotImplementedError  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, W]])', "return": 'These_[NEMap[T.Any, V], NEMap[T.Any, W]]'})  #492 (line in Coconut source)
    def _these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #491 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #491 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
        if not _coconut_match_check_0:  #494 (line in Coconut source)
            if _coconut_match_args_len == 1:  #494 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #494 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #494 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_0[0]  #494 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_0[1]  #494 (line in Coconut source)
                    if not _coconut_match_kwargs:  #494 (line in Coconut source)
                        _coconut_match_check_0 = True  #494 (line in Coconut source)
            if _coconut_match_check_0:  #494 (line in Coconut source)
                left = _coconut_match_set_name_left  #494 (line in Coconut source)
                right = _coconut_match_set_name_right  #494 (line in Coconut source)
                if not right:  #494 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #494 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #494 (line in Coconut source)

                    return _coconut_tail_call_of(This)(NEMap(left))  #494 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut_match_check_0 = False  #494 (line in Coconut source)

        if not _coconut_match_check_0:  #495 (line in Coconut source)
            if _coconut_match_args_len == 1:  #495 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #495 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #495 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[0]  #495 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_1[1]  #495 (line in Coconut source)
                    if not _coconut_match_kwargs:  #495 (line in Coconut source)
                        _coconut_match_check_0 = True  #495 (line in Coconut source)
            if _coconut_match_check_0:  #495 (line in Coconut source)
                left = _coconut_match_set_name_left  #495 (line in Coconut source)
                right = _coconut_match_set_name_right  #495 (line in Coconut source)
                if not left:  #495 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #495 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #495 (line in Coconut source)

                    return _coconut_tail_call_of(That)(NEMap(right))  #495 (line in Coconut source)
                else:  #495 (line in Coconut source)
                    _coconut_match_check_0 = False  #495 (line in Coconut source)

        if not _coconut_match_check_0:  #496 (line in Coconut source)
            if _coconut_match_args_len == 1:  #496 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #496 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #496 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_2[0]  #496 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_2[1]  #496 (line in Coconut source)
                    if not _coconut_match_kwargs:  #496 (line in Coconut source)
                        _coconut_match_check_0 = True  #496 (line in Coconut source)
            if _coconut_match_check_0:  #496 (line in Coconut source)
                left = _coconut_match_set_name_left  #496 (line in Coconut source)
                right = _coconut_match_set_name_right  #496 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #496 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _these:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #496 (line in Coconut source)

                return _coconut_tail_call_of(These)(NEMap(left), NEMap(right))  #496 (line in Coconut source)



        if _coconut_match_check_0 is False:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _these:', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)




@_coconut_tco  #499 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[V], bool], m: NEMap[T.Any, V]) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #499 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.partition(pred, m))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #499 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def partitionWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: NEMap[T.Any, V]) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #506 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.partitionWithKey(pred, m))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #506 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def spanAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: NEMap[T.Any, V]) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #513 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.spanAntitone(pred, m))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #513 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def splitAt(n: int, m: NEMap[T.Any, V]) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #520 (line in Coconut source)
    """
    splitAt :: Int -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.splitAt(n, m))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #520 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def mapEither(  #527 (line in Coconut source)
    func: _coconut.typing.Callable[[V], Either[T.Any, T.Any]], m: NEMap[T.Any, V]  #528 (line in Coconut source)
    ) -> These_[NEMap[T.Any, T.Any], NEMap[T.Any, T.Any]]:  #529 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> NEMap k a -> These (NEMap k b) (NEMap k c)
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.mapEither(func, m))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #527 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def mapEitherWithKey(  #536 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Either[T.Any, T.Any]], m: NEMap[T.Any, V]  #537 (line in Coconut source)
    ) -> These_[NEMap[T.Any, T.Any], NEMap[T.Any, T.Any]]:  #538 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> NEMap k a -> These (NEMap k b) (NEMap k c)
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.mapEitherWithKey(func, m))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #536 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def split(k: T.Any, m: NEMap[T.Any, V]) -> Maybe[These_[NEMap[T.Any, V], NEMap[T.Any, V]]]:  #545 (line in Coconut source)
    """
    split :: Ord k => k -> NEMap k a -> Maybe (These (NEMap k a) (NEMap k a))
    -- what's before k, and what's after it
    """  #549 (line in Coconut source)
    _coconut_where_parts_0 = _Map.split(k, m)  #551 (line in Coconut source)


    if any(_coconut_where_parts_0):  #550 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_these(_coconut_where_parts_0))  #550 (line in Coconut source)
    return nothing  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #545 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def splitLookup(k: T.Any, m: NEMap[T.Any, V]) -> These_[V, These_[NEMap[T.Any, V], NEMap[T.Any, V]]]:  #554 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> NEMap k a -> These a (These (NEMap k a) (NEMap k a))
    -- what k has, and what split gives
    """  #558 (line in Coconut source)
    _coconut_case_match_to_0 = (_Map.lookup(k, m), split(k, m))  #559 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #560 (line in Coconut source)
    if TYPE_CHECKING:  #560 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #560 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_sentinel  #560 (line in Coconut source)
        _coconut_match_set_name_parts = _coconut_sentinel  #560 (line in Coconut source)
        v = _coconut_sentinel  #560 (line in Coconut source)
        parts = _coconut_sentinel  #560 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #560 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_0[0]  #560 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_0[1]  #560 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_3, Just)) and (_coconut.isinstance(_coconut_match_temp_4, Just)):  #560 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #560 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #560 (line in Coconut source)
            if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #560 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_5[0]  #560 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_6[0]  #560 (line in Coconut source)
                _coconut_case_match_check_0 = True  #560 (line in Coconut source)
    if _coconut_case_match_check_0:  #560 (line in Coconut source)
        v = _coconut_match_set_name_v  #560 (line in Coconut source)
        parts = _coconut_match_set_name_parts  #560 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #560 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(v), Just(parts)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #560 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #560 (line in Coconut source)
        return _coconut_tail_call_of(These)(v, parts)  #561 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #562 (line in Coconut source)
        if not TYPE_CHECKING:  #562 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #562 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #562 (line in Coconut source)
            if TYPE_CHECKING:  #562 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #562 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #562 (line in Coconut source)
                v = _coconut_sentinel  #562 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #562 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0[0]  #562 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #562 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #562 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #562 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_8[0]  #562 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #562 (line in Coconut source)
            if _coconut_case_match_check_0:  #562 (line in Coconut source)
                v = _coconut_match_set_name_v  #562 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #562 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(v), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #562 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #562 (line in Coconut source)
            return _coconut_tail_call_of(This)(v)  #563 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #564 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #564 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #564 (line in Coconut source)
                parts = _coconut_sentinel  #564 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #564 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_case_match_to_0[1]  #564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just):  #564 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #564 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_10[0]  #564 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #564 (line in Coconut source)
            if _coconut_case_match_check_0:  #564 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #564 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #564 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(parts)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #564 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #564 (line in Coconut source)
            return _coconut_tail_call_of(That)(parts)  #565 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #566 (line in Coconut source)
        return _coconut_tail_call_of(error)("NEMap: empty map")  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #554 (line in Coconut source)


def splitRoot(m: NEMap[T.Any, V]) -> T.List[NEMap[T.Any, V]]:  #570 (line in Coconut source)
    """
    splitRoot :: NEMap k a -> NonEmpty (NEMap k a)
    """  #573 (line in Coconut source)
    return [NEMap(part) for part in _Map.splitRoot(m) if part]  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #570 (line in Coconut source)


__all__ = [  #577 (line in Coconut source)
    "NEMap",  #578 (line in Coconut source)
    "nonEmptyMap",  #579 (line in Coconut source)
    "toMap",  #580 (line in Coconut source)
    "withNonEmpty",  #581 (line in Coconut source)
    "unsafeFromMap",  #582 (line in Coconut source)
    "insertMap",  #583 (line in Coconut source)
    "insert",  #584 (line in Coconut source)
    "insertMapWith",  #585 (line in Coconut source)
    "insertWith",  #586 (line in Coconut source)
    "insertMapWithKey",  #587 (line in Coconut source)
    "insertWithKey",  #588 (line in Coconut source)
    "insertMapMin",  #589 (line in Coconut source)
    "insertMapMax",  #590 (line in Coconut source)
    "insertLookupWithKey",  #591 (line in Coconut source)
    "singleton",  #592 (line in Coconut source)
    "fromSet",  #593 (line in Coconut source)
    "fromList",  #594 (line in Coconut source)
    "fromListWith",  #595 (line in Coconut source)
    "fromListWithKey",  #596 (line in Coconut source)
    "fromAscList",  #597 (line in Coconut source)
    "foldr1",  #598 (line in Coconut source)
    "foldl1",  #599 (line in Coconut source)
    "fromDistinctAscList",  #600 (line in Coconut source)
    "fromDescList",  #601 (line in Coconut source)
    "fromDistinctDescList",  #602 (line in Coconut source)
    "fromAscListWith",  #603 (line in Coconut source)
    "fromDescListWith",  #604 (line in Coconut source)
    "fromAscListWithKey",  #605 (line in Coconut source)
    "fromDescListWithKey",  #606 (line in Coconut source)
    "adjust",  #607 (line in Coconut source)
    "adjustWithKey",  #608 (line in Coconut source)
    "adjustAt",  #609 (line in Coconut source)
    "adjustMin",  #610 (line in Coconut source)
    "adjustMinWithKey",  #611 (line in Coconut source)
    "adjustMax",  #612 (line in Coconut source)
    "adjustMaxWithKey",  #613 (line in Coconut source)
    "upsert",  #614 (line in Coconut source)
    "alter_",  #615 (line in Coconut source)
    "alterF_",  #616 (line in Coconut source)
    "union",  #617 (line in Coconut source)
    "unionWith",  #618 (line in Coconut source)
    "unionWithKey",  #619 (line in Coconut source)
    "unions",  #620 (line in Coconut source)
    "unionsWith",  #621 (line in Coconut source)
    "map",  #622 (line in Coconut source)
    "mapWithKey",  #623 (line in Coconut source)
    "traverseWithKey",  #624 (line in Coconut source)
    "traverseWithKey1",  #625 (line in Coconut source)
    "mapAccum",  #626 (line in Coconut source)
    "mapAccumWithKey",  #627 (line in Coconut source)
    "mapAccumRWithKey",  #628 (line in Coconut source)
    "mapKeys",  #629 (line in Coconut source)
    "mapKeysWith",  #630 (line in Coconut source)
    "mapKeysMonotonic",  #631 (line in Coconut source)
    "elems",  #632 (line in Coconut source)
    "keys",  #633 (line in Coconut source)
    "keysSet",  #634 (line in Coconut source)
    "toList",  #635 (line in Coconut source)
    "assocs",  #636 (line in Coconut source)
    "toAscList",  #637 (line in Coconut source)
    "toDescList",  #638 (line in Coconut source)
    "minView",  #639 (line in Coconut source)
    "maxView",  #640 (line in Coconut source)
    "partition",  #641 (line in Coconut source)
    "partitionWithKey",  #642 (line in Coconut source)
    "spanAntitone",  #643 (line in Coconut source)
    "splitAt",  #644 (line in Coconut source)
    "mapEither",  #645 (line in Coconut source)
    "mapEitherWithKey",  #646 (line in Coconut source)
    "split",  #647 (line in Coconut source)
    "splitLookup",  #648 (line in Coconut source)
    "splitRoot",  #649 (line in Coconut source)
    "alterF",  #650 (line in Coconut source)
    "lookup",  #651 (line in Coconut source)
    "findWithDefault",  #652 (line in Coconut source)
    "member",  #653 (line in Coconut source)
    "notMember",  #654 (line in Coconut source)
    "lookupLT",  #655 (line in Coconut source)
    "lookupGT",  #656 (line in Coconut source)
    "lookupLE",  #657 (line in Coconut source)
    "lookupGE",  #658 (line in Coconut source)
    "size",  #659 (line in Coconut source)
    "difference",  #660 (line in Coconut source)
    "differenceWith",  #661 (line in Coconut source)
    "differenceWithKey",  #662 (line in Coconut source)
    "intersection",  #663 (line in Coconut source)
    "intersectionWith",  #664 (line in Coconut source)
    "intersectionWithKey",  #665 (line in Coconut source)
    "traverseMaybeWithKey",  #666 (line in Coconut source)
    "foldr",  #667 (line in Coconut source)
    "foldl",  #668 (line in Coconut source)
    "foldr_",  #669 (line in Coconut source)
    "foldl_",  #670 (line in Coconut source)
    "foldrWithKey",  #671 (line in Coconut source)
    "foldlWithKey",  #672 (line in Coconut source)
    "foldrWithKey_",  #673 (line in Coconut source)
    "foldlWithKey_",  #674 (line in Coconut source)
    "foldMapWithKey",  #675 (line in Coconut source)
    "delete",  #676 (line in Coconut source)
    "update",  #677 (line in Coconut source)
    "updateWithKey",  #678 (line in Coconut source)
    "updateLookupWithKey",  #679 (line in Coconut source)
    "alter",  #680 (line in Coconut source)
    "filter",  #681 (line in Coconut source)
    "filterWithKey",  #682 (line in Coconut source)
    "restrictKeys",  #683 (line in Coconut source)
    "withoutKeys",  #684 (line in Coconut source)
    "takeWhileAntitone",  #685 (line in Coconut source)
    "dropWhileAntitone",  #686 (line in Coconut source)
    "mapMaybe",  #687 (line in Coconut source)
    "mapMaybeWithKey",  #688 (line in Coconut source)
    "isSubmapOf",  #689 (line in Coconut source)
    "isSubmapOfBy",  #690 (line in Coconut source)
    "isProperSubmapOf",  #691 (line in Coconut source)
    "isProperSubmapOfBy",  #692 (line in Coconut source)
    "lookupIndex",  #693 (line in Coconut source)
    "findIndex",  #694 (line in Coconut source)
    "elemAt",  #695 (line in Coconut source)
    "updateAt",  #696 (line in Coconut source)
    "deleteAt",  #697 (line in Coconut source)
    "take",  #698 (line in Coconut source)
    "drop",  #699 (line in Coconut source)
    "findMin",  #700 (line in Coconut source)
    "findMax",  #701 (line in Coconut source)
    "deleteMin",  #702 (line in Coconut source)
    "deleteMax",  #703 (line in Coconut source)
    "deleteFindMin",  #704 (line in Coconut source)
    "deleteFindMax",  #705 (line in Coconut source)
    "updateMin",  #706 (line in Coconut source)
    "updateMax",  #707 (line in Coconut source)
    "updateMinWithKey",  #708 (line in Coconut source)
    "updateMaxWithKey",  #709 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f"]  #710 (line in Coconut source)
