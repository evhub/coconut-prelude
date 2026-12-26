#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7bf1038a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_marray.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Array.MArray, Data.Array.ST, Data.Array.IO, and Data.Array.Unboxed."""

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



import pytest  #3 (line in Coconut source)

from prelude import bind  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import mapM_  #5 (line in Coconut source)
from prelude.base.io import unIO  #6 (line in Coconut source)
from prelude.Control.Monad import forM_  #7 (line in Coconut source)
from prelude.Control.Monad import when  #7 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #8 (line in Coconut source)
from prelude.Data.Array import elems  #9 (line in Coconut source)
from prelude.Data.Array import assocs  #9 (line in Coconut source)
from prelude.Data.Array import listArray  #9 (line in Coconut source)
from prelude.Data.Array import Array  #9 (line in Coconut source)
from prelude.Data.Array.ST import runSTArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import newArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import newArray_  #10 (line in Coconut source)
from prelude.Data.Array.ST import readArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import writeArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import modifyArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import getElems  #10 (line in Coconut source)
from prelude.Data.Array.ST import getBounds  #10 (line in Coconut source)
from prelude.Data.Array.ST import getNumElements  #10 (line in Coconut source)
from prelude.Data.Array.ST import freeze  #10 (line in Coconut source)
from prelude.Data.Array.ST import thaw  #10 (line in Coconut source)
from prelude.Data.Array.ST import mapArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import mapIndices  #10 (line in Coconut source)
from prelude.Data.Array.ST import newListArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import newGenArray  #10 (line in Coconut source)
from prelude.Data.Array.ST import getAssocs  #10 (line in Coconut source)
from prelude.Data.Array.ST import STArray  #10 (line in Coconut source)
from prelude.Data.Array.IO import IOArray  #29 (line in Coconut source)
from prelude.Data.Array.Unboxed import UArray  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def sieve(n: int) -> Array:  #33 (line in Coconut source)
    return _coconut_tail_call_of(runSTArray)((bind)(newArray((2, n), True), (lambda arr:  #34 (line in Coconut source)
        (seqM)(  #38 (line in Coconut source)
        forM_(range(2, n + 1), lambda i:  #35 (line in Coconut source)
            (bind)(readArray(arr, i), (lambda prime:  #36 (line in Coconut source)
                when(prime, forM_(range(i * i, n + 1, i), lambda j: writeArray(arr, j, False)))))),  #37 (line in Coconut source)
        pure(arr)))))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sieve)  #33 (line in Coconut source)


def test_st_arrays() -> None:  #41 (line in Coconut source)
    assert [i for i, p in assocs(sieve(30)) if p] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]  #42 (line in Coconut source)
    counts = runSTArray(  #43 (line in Coconut source)
        (bind)(  #45 (line in Coconut source)
        newArray((0, 3), 0),  #44 (line in Coconut source)
            (lambda arr: (seqM)(mapM_(lambda i: modifyArray(arr, i % 4, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), range(10)), pure(arr)))))  #46 (line in Coconut source)
    assert elems(counts) == [3, 3, 2, 2]  #49 (line in Coconut source)
    assert STArray is IOArray, TYPE_CHECKING or _coconut_assert_msg('STArray is IOArray', 'STArray', STArray, 'IOArray', IOArray)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_st_arrays)  #41 (line in Coconut source)


def test_array_construction_and_queries() -> None:  #53 (line in Coconut source)
    assert unIO((bind)(newListArray((1, 3), "abc"), getAssocs)) == [  #54 (line in Coconut source)
        (1, "a"), (2, "b"), (3, "c")]  #55 (line in Coconut source)
    assert unIO((bind)(newGenArray((1, 3), lambda i: pure(i * 10)), getElems)) == [10, 20, 30]  #57 (line in Coconut source)
    assert unIO((bind)(newArray(((0, 0), (1, 2)), 0), getNumElements)) == 6  #58 (line in Coconut source)
    assert unIO((bind)(newArray((0, 1), 0), getBounds)) == (0, 1)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_array_construction_and_queries)  #53 (line in Coconut source)


def test_freeze_thaw_and_maps() -> None:  #62 (line in Coconut source)
    frozen = unIO(  #63 (line in Coconut source)
        (bind)(  #66 (line in Coconut source)
        (bind)(  #65 (line in Coconut source)
        thaw(listArray((0, 2), [1, 2, 3])),  #64 (line in Coconut source)
        (lambda m: mapArray(lambda x: -x, m))),  #65 (line in Coconut source)
        freeze))  #66 (line in Coconut source)
    assert elems(frozen) == [-1, -2, -3]  #68 (line in Coconut source)
    original = listArray((0, 1), [1, 2])  #69 (line in Coconut source)
    unIO((bind)(thaw(original), _coconut_complex_partial(writeArray, {1: 0, 2: 9}, 3, ())))  #70 (line in Coconut source)
    assert elems(original) == [1, 2]  #71 (line in Coconut source)
    assert (  #72 (line in Coconut source)
        unIO(  #73 (line in Coconut source)
            (bind)(  #76 (line in Coconut source)
            (bind)(  #75 (line in Coconut source)
            newListArray((0, 2), [1, 2, 3]),  #74 (line in Coconut source)
            _coconut_lambda_partial(mapIndices, (0, 2), lambda i: 2 - i)),  #75 (line in Coconut source)
            getElems))  #76 (line in Coconut source)
        == [3, 2, 1])  #78 (line in Coconut source)
    assert UArray is Array, TYPE_CHECKING or _coconut_assert_msg('UArray is Array', 'UArray', UArray, 'Array', Array)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_freeze_thaw_and_maps)  #62 (line in Coconut source)


def test_errors() -> None:  #83 (line in Coconut source)
    with pytest.raises(ErrorCall):  #84 (line in Coconut source)
        unIO((bind)(newArray_((0, 1)), _coconut_complex_partial(readArray, {1: 0}, 2, ())))  #85 (line in Coconut source)
    with pytest.raises(IndexError):  #86 (line in Coconut source)
        unIO((bind)(newArray((0, 1), 0), _coconut_complex_partial(readArray, {1: 5}, 2, ())))  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #83 (line in Coconut source)
