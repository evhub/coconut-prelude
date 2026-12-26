#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17029823

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Set/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Set.NonEmpty (from the nonempty-containers package): sets that have
something in them.

An NESet is a frozenset that can't be empty; see Data.Map.NonEmpty for how
these functions differ from Data.Set's, which work on NESets too.

    letters = fromList("hello")
    findMin(letters) == "e"
    insertSet("x", frozenset()) == singleton("x")
    partition((.>"k"), letters) == These(NESet("lo"), NESet("eh"))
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

import prelude.Data.Set as _Set  #16 (line in Coconut source)

from prelude.base.foldable import toList as _toList  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #20 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _nonempty  #20 (line in Coconut source)
from prelude.Data.Set import delete  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import member  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import notMember  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import lookupLT  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import lookupGT  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import lookupLE  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import lookupGE  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import size  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import isSubsetOf  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import isProperSubsetOf  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import disjoint  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import difference  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import intersection  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import filter  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import takeWhileAntitone  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import dropWhileAntitone  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import lookupIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import findIndex  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import elemAt  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import deleteAt  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import take  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import drop  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import foldr  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import foldl  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import findMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import findMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import deleteMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import deleteMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import deleteFindMin  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import deleteFindMax  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import valid  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Set import Set  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.These import That  #55 (line in Coconut source)
from prelude.Data.These import These  #55 (line in Coconut source)
from prelude.Data.These import These_  #55 (line in Coconut source)
from prelude.Data.These import This  #55 (line in Coconut source)

A = T.TypeVar("A")  #57 (line in Coconut source)
B = T.TypeVar("B")  #58 (line in Coconut source)

# (of a NonEmpty or a list, which are too alike for pyright to tell apart)
_elements: _coconut.typing.Callable[[T.Any], T.Any] = _toList  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #64 (line in Coconut source)
class NESet(T.FrozenSet[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
    """
    data NESet a
    -- NESet(xs) throws an error if xs is empty; see nonEmptySet
    """  #68 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def __new__(cls, xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.Self:  #70 (line in Coconut source)
        s = super().__new__(cls, xs)  #71 (line in Coconut source)
        if s:  #72 (line in Coconut source)
            return s  #72 (line in Coconut source)
        return _coconut_tail_call_of(error)("NESet: empty set")  #72 (line in Coconut source)


    # From and to sets:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #72 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def nonEmptySet(s: T.AbstractSet[A]) -> Maybe[NESet[A]]:  #78 (line in Coconut source)
    """
    nonEmptySet :: Set a -> Maybe (NESet a)
    """  #81 (line in Coconut source)
    if s:  #82 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NESet(s))  #82 (line in Coconut source)
    return nothing  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmptySet)  #78 (line in Coconut source)


def toSet(s: NESet[A]) -> T.FrozenSet[A]:  #85 (line in Coconut source)
    """
    toSet :: NESet a -> Set a
    """  #88 (line in Coconut source)
    return frozenset(s)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSet)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def withNonEmpty(default: B, func: _coconut.typing.Callable[[NESet[A]], B], s: T.AbstractSet[A]) -> B:  #92 (line in Coconut source)
    """
    withNonEmpty :: r -> (NESet a -> r) -> Set a -> r
    """  #95 (line in Coconut source)
    if s:  #96 (line in Coconut source)
        return _coconut_tail_call_of(func)(NESet(s))  #96 (line in Coconut source)
    return default  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNonEmpty)  #92 (line in Coconut source)


def unsafeFromSet(s: T.AbstractSet[A]) -> NESet[A]:  #99 (line in Coconut source)
    """
    unsafeFromSet :: Set a -> NESet a
    -- an error if it's empty
    """  #103 (line in Coconut source)
    return NESet(s)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromSet)  #99 (line in Coconut source)


def insertSet(x: A, s: T.AbstractSet[A]) -> NESet[A]:  #107 (line in Coconut source)
    """
    insertSet :: Ord a => a -> Set a -> NESet a
    """  #110 (line in Coconut source)
    return NESet(_Set.insert(x, s))  #111 (line in Coconut source)


#: insertSetMin, insertSetMax :: a -> Set a -> NESet a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSet)  #107 (line in Coconut source)


insertSetMin = insertSet  #115 (line in Coconut source)
insertSetMax = insertSet  #116 (line in Coconut source)


# Construction:


def singleton(x: A) -> NESet[A]:  #122 (line in Coconut source)
    """
    singleton :: a -> NESet a
    """  #125 (line in Coconut source)
    return NESet([x,])  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #122 (line in Coconut source)


def fromList(xs: _coconut.typing.Union[NonEmpty[A], _coconut.typing.Iterable[A]]) -> NESet[A]:  #129 (line in Coconut source)
    """
    fromList :: Ord a => NonEmpty a -> NESet a
    -- xs can also be a list, if it isn't empty
    """  #133 (line in Coconut source)
    return NESet(_elements(xs))  #134 (line in Coconut source)


#: fromAscList, fromDescList, fromDistinctAscList, fromDistinctDescList :: NonEmpty a -> NESet a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #129 (line in Coconut source)


fromAscList = fromList  #138 (line in Coconut source)
fromDescList = fromList  #139 (line in Coconut source)
fromDistinctAscList = fromList  #140 (line in Coconut source)
fromDistinctDescList = fromList  #141 (line in Coconut source)


def powerSet(s: NESet[A]) -> NESet[NESet[A]]:  #144 (line in Coconut source)
    """
    powerSet :: NESet a -> NESet (NESet a)
    -- every subset but the empty one
    """  #148 (line in Coconut source)
    return NESet([NESet(part) for part in _Set.powerSet(s) if part])  #149 (line in Coconut source)


# Combining:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powerSet)  #144 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def insert(x: A, s: NESet[A]) -> NESet[A]:  #155 (line in Coconut source)
    """
    insert :: Ord a => a -> NESet a -> NESet a
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(insertSet)(x, s)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #155 (line in Coconut source)


def union(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> NESet[A]:  #162 (line in Coconut source)
    """
    union :: Ord a => NESet a -> NESet a -> NESet a
    -- only one of them has to be an NESet
    """  #166 (line in Coconut source)
    return NESet(_Set.union(s1, s2))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def unionSetLeft(s1: T.AbstractSet[A], s2: NESet[A]) -> NESet[A]:  #170 (line in Coconut source)
    """
    unionSetLeft :: Ord a => Set a -> NESet a -> NESet a
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(union)(s1, s2)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionSetLeft)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def unionSetRight(s1: NESet[A], s2: T.AbstractSet[A]) -> NESet[A]:  #177 (line in Coconut source)
    """
    unionSetRight :: Ord a => NESet a -> Set a -> NESet a
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(union)(s1, s2)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionSetRight)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def deleteMaybe(x: A, s: NESet[A]) -> Maybe[NESet[A]]:  #184 (line in Coconut source)
    """
    deleteMaybe :: Ord a => a -> NESet a -> Maybe (NESet a)
    -- Nothing if that leaves nothing in it
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(nonEmptySet)(_Set.delete(x, s))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMaybe)  #184 (line in Coconut source)


def unions(ss: _coconut.typing.Union[NonEmpty[NESet[A]], _coconut.typing.Iterable[NESet[A]]]) -> NESet[A]:  #192 (line in Coconut source)
    """
    unions :: (Foldable1 f, Ord a) => f (NESet a) -> NESet a
    """  #195 (line in Coconut source)
    return NESet(_Set.unions(_elements(ss)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #192 (line in Coconut source)


def cartesianProduct(s1: NESet[A], s2: NESet[B]) -> NESet[(_coconut.typing.Tuple[A, B])]:  #199 (line in Coconut source)
    """
    cartesianProduct :: NESet a -> NESet b -> NESet (a, b)
    """  #202 (line in Coconut source)
    return NESet(_Set.cartesianProduct(s1, s2))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cartesianProduct)  #199 (line in Coconut source)


def disjointUnion(s1: NESet[A], s2: NESet[B]) -> NESet[Either[A, B]]:  #206 (line in Coconut source)
    """
    disjointUnion :: NESet a -> NESet b -> NESet (Either a b)
    """  #209 (line in Coconut source)
    return NESet(_Set.disjointUnion(s1, s2))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointUnion)  #206 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], s: NESet[A]) -> NESet[B]:  #213 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> NESet a -> NESet b
    """  #216 (line in Coconut source)
    return NESet(_Set.map(func, s))  #217 (line in Coconut source)


#: mapMonotonic :: (a -> b) -> NESet a -> NESet b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #213 (line in Coconut source)


mapMonotonic = map  #221 (line in Coconut source)


# As lists:


@_coconut_tco  #227 (line in Coconut source)
def toList(s: NESet[A]) -> NonEmpty[A]:  #227 (line in Coconut source)
    """
    toList :: NESet a -> NonEmpty a
    -- in ascending order
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Set.toList(s))  #232 (line in Coconut source)


#: elems, toAscList :: NESet a -> NonEmpty a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #227 (line in Coconut source)


elems = toList  #236 (line in Coconut source)
toAscList = toList  #237 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def toDescList(s: NESet[A]) -> NonEmpty[A]:  #240 (line in Coconut source)
    """
    toDescList :: NESet a -> NonEmpty a
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Set.toDescList(s))  #244 (line in Coconut source)


# Splitting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #240 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def _these(parts: (_coconut.typing.Tuple[T.AbstractSet[A], T.AbstractSet[A]])) -> These_[NESet[A], NESet[A]]:  #250 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #250 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #250 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #250 (line in Coconut source)
                pass  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #250 (line in Coconut source)
        _coconut_case_item_0 = parts  #253 (line in Coconut source)
        if _coconut.bool():  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #253 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #253 (line in Coconut source)
            _coconut_case_left_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #253 (line in Coconut source)
            _coconut_case_right_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #253 (line in Coconut source)
            if not _coconut_case_right_0:  #253 (line in Coconut source)
                return This(NESet(_coconut_case_left_0))  #253 (line in Coconut source)
        _coconut_case_item_1 = parts  #254 (line in Coconut source)
        if _coconut.bool():  #254 (line in Coconut source)
            _coconut_case_right_1 = _coconut_sentinel  #254 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #254 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #254 (line in Coconut source)
            _coconut_case_left_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)
            if not _coconut_case_left_1:  #254 (line in Coconut source)
                return That(NESet(_coconut_case_right_1))  #254 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #255 (line in Coconut source)
            _coconut_case_left_2 = _coconut_case_right_2 = _coconut_sentinel  #255 (line in Coconut source)
            return These(NESet(_coconut_case_left_2), NESet(_coconut_case_right_2))  #255 (line in Coconut source)


        raise _coconut.NotImplementedError  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[T.AbstractSet[A], T.AbstractSet[A]])', "return": 'These_[NESet[A], NESet[A]]'})  #250 (line in Coconut source)
    def _these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #250 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_0:  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #253 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #253 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_0[0]  #253 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_0[1]  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                left = _coconut_match_set_name_left  #253 (line in Coconut source)
                right = _coconut_match_set_name_right  #253 (line in Coconut source)
                if not right:  #253 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #253 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((left, right) if not right)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                    return _coconut_tail_call_of(This)(NESet(left))  #253 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _coconut_match_check_0 = False  #253 (line in Coconut source)

        if not _coconut_match_check_0:  #254 (line in Coconut source)
            if _coconut_match_args_len == 1:  #254 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #254 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #254 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[0]  #254 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_1[1]  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_0 = True  #254 (line in Coconut source)
            if _coconut_match_check_0:  #254 (line in Coconut source)
                left = _coconut_match_set_name_left  #254 (line in Coconut source)
                right = _coconut_match_set_name_right  #254 (line in Coconut source)
                if not left:  #254 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #254 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((left, right) if not left)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #254 (line in Coconut source)

                    return _coconut_tail_call_of(That)(NESet(right))  #254 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    _coconut_match_check_0 = False  #254 (line in Coconut source)

        if not _coconut_match_check_0:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #255 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #255 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_2[0]  #255 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_2[1]  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_0 = True  #255 (line in Coconut source)
            if _coconut_match_check_0:  #255 (line in Coconut source)
                left = _coconut_match_set_name_left  #255 (line in Coconut source)
                right = _coconut_match_set_name_right  #255 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #255 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((left, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)

                return _coconut_tail_call_of(These)(NESet(left), NESet(right))  #255 (line in Coconut source)



        if _coconut_match_check_0 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _these', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




@_coconut_tco  #258 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[A], bool], s: NESet[A]) -> These_[NESet[A], NESet[A]]:  #258 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NESet a -> These (NESet a) (NESet a)
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Set.partition(pred, s))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def spanAntitone(pred: _coconut.typing.Callable[[A], bool], s: NESet[A]) -> These_[NESet[A], NESet[A]]:  #265 (line in Coconut source)
    """
    spanAntitone :: (a -> Bool) -> NESet a -> These (NESet a) (NESet a)
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Set.spanAntitone(pred, s))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def splitAt(n: int, s: NESet[A]) -> These_[NESet[A], NESet[A]]:  #272 (line in Coconut source)
    """
    splitAt :: Int -> NESet a -> These (NESet a) (NESet a)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Set.splitAt(n, s))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def split(x: A, s: NESet[A]) -> Maybe[These_[NESet[A], NESet[A]]]:  #279 (line in Coconut source)
    """
    split :: Ord a => a -> NESet a -> Maybe (These (NESet a) (NESet a))
    -- what's less than x, and what's greater
    """  #283 (line in Coconut source)
    _coconut_where_parts_0 = _Set.split(x, s)  #285 (line in Coconut source)


    if any(_coconut_where_parts_0):  #284 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_these(_coconut_where_parts_0))  #284 (line in Coconut source)
    return nothing  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #279 (line in Coconut source)


def splitMember(x: A, s: NESet[A]) -> (_coconut.typing.Tuple[bool, Maybe[These_[NESet[A], NESet[A]]]]):  #288 (line in Coconut source)
    """
    splitMember :: Ord a => a -> NESet a -> (Bool, Maybe (These (NESet a) (NESet a)))
    """  #291 (line in Coconut source)
    return (x in s, split(x, s))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMember)  #288 (line in Coconut source)


def splitRoot(s: NESet[A]) -> T.List[NESet[A]]:  #295 (line in Coconut source)
    """
    splitRoot :: NESet a -> NonEmpty (NESet a)
    """  #298 (line in Coconut source)
    return [NESet(part) for part in _Set.splitRoot(s) if part]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #295 (line in Coconut source)


__all__ = [  #302 (line in Coconut source)
    "NESet",  #303 (line in Coconut source)
    "nonEmptySet",  #304 (line in Coconut source)
    "toSet",  #305 (line in Coconut source)
    "withNonEmpty",  #306 (line in Coconut source)
    "unsafeFromSet",  #307 (line in Coconut source)
    "insertSet",  #308 (line in Coconut source)
    "insertSetMin",  #309 (line in Coconut source)
    "insertSetMax",  #310 (line in Coconut source)
    "singleton",  #311 (line in Coconut source)
    "fromList",  #312 (line in Coconut source)
    "fromAscList",  #313 (line in Coconut source)
    "fromDescList",  #314 (line in Coconut source)
    "fromDistinctAscList",  #315 (line in Coconut source)
    "fromDistinctDescList",  #316 (line in Coconut source)
    "powerSet",  #317 (line in Coconut source)
    "insert",  #318 (line in Coconut source)
    "union",  #319 (line in Coconut source)
    "unions",  #320 (line in Coconut source)
    "unionSetLeft",  #321 (line in Coconut source)
    "unionSetRight",  #322 (line in Coconut source)
    "deleteMaybe",  #323 (line in Coconut source)
    "cartesianProduct",  #324 (line in Coconut source)
    "disjointUnion",  #325 (line in Coconut source)
    "map",  #326 (line in Coconut source)
    "mapMonotonic",  #327 (line in Coconut source)
    "toList",  #328 (line in Coconut source)
    "elems",  #329 (line in Coconut source)
    "toAscList",  #330 (line in Coconut source)
    "toDescList",  #331 (line in Coconut source)
    "partition",  #332 (line in Coconut source)
    "spanAntitone",  #333 (line in Coconut source)
    "splitAt",  #334 (line in Coconut source)
    "split",  #335 (line in Coconut source)
    "splitMember",  #336 (line in Coconut source)
    "splitRoot",  #337 (line in Coconut source)
    "delete",  #338 (line in Coconut source)
    "member",  #339 (line in Coconut source)
    "notMember",  #340 (line in Coconut source)
    "lookupLT",  #341 (line in Coconut source)
    "lookupGT",  #342 (line in Coconut source)
    "lookupLE",  #343 (line in Coconut source)
    "lookupGE",  #344 (line in Coconut source)
    "size",  #345 (line in Coconut source)
    "isSubsetOf",  #346 (line in Coconut source)
    "isProperSubsetOf",  #347 (line in Coconut source)
    "disjoint",  #348 (line in Coconut source)
    "difference",  #349 (line in Coconut source)
    "intersection",  #350 (line in Coconut source)
    "filter",  #351 (line in Coconut source)
    "takeWhileAntitone",  #352 (line in Coconut source)
    "dropWhileAntitone",  #353 (line in Coconut source)
    "lookupIndex",  #354 (line in Coconut source)
    "findIndex",  #355 (line in Coconut source)
    "elemAt",  #356 (line in Coconut source)
    "deleteAt",  #357 (line in Coconut source)
    "take",  #358 (line in Coconut source)
    "drop",  #359 (line in Coconut source)
    "foldr",  #360 (line in Coconut source)
    "foldl",  #361 (line in Coconut source)
    "findMin",  #362 (line in Coconut source)
    "findMax",  #363 (line in Coconut source)
    "deleteMin",  #364 (line in Coconut source)
    "deleteMax",  #365 (line in Coconut source)
    "deleteFindMin",  #366 (line in Coconut source)
    "deleteFindMax",  #367 (line in Coconut source)
    "valid"]  #368 (line in Coconut source)
