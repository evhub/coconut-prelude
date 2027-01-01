#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c1e6946

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_rtree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.RTree, whose answers are compared with going through every key."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Just  #8 (line in Coconut source)
from prelude import fmap  #8 (line in Coconut source)
from prelude import mapM  #8 (line in Coconut source)
from prelude import mempty  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.Data.Binary import decode  #9 (line in Coconut source)
from prelude.Data.Binary import encode  #9 (line in Coconut source)
from prelude.Data.RTree.Base import depth  #10 (line in Coconut source)
from prelude.Data.RTree.Base import foldWithMBB  #10 (line in Coconut source)
from prelude.Data.RTree.Base import isValid  #10 (line in Coconut source)
from prelude.Data.RTree.Base import unionDistinct  #10 (line in Coconut source)
from prelude.Data.RTree.MBB import area  #11 (line in Coconut source)
from prelude.Data.RTree.MBB import containsMBB  #11 (line in Coconut source)
from prelude.Data.RTree.MBB import intersectMBB  #11 (line in Coconut source)
from prelude.Data.RTree.MBB import isPointMBB  #11 (line in Coconut source)
from prelude.Data.RTree.MBB import isValidMBB  #11 (line in Coconut source)
from prelude.Data.RTree.MBB import unionMBB  #11 (line in Coconut source)
from prelude.Data.RTree.MBB import unionsMBB  #11 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #20 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #20 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #20 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)
import prelude.Data.RTree as R  #22 (line in Coconut source)
import prelude.Data.RTree.Strict as Strict  #23 (line in Coconut source)
from prelude.Data.RTree import mbb  #24 (line in Coconut source)
from prelude.Data.RTree import MBB  #24 (line in Coconut source)

# (the package's own examples)
A, B, C, D = mbb(0, 0, 1, 1), mbb(5, 0, 6, 1), mbb(1, 2, 2, 3), mbb(6, 2, 7, 3)  #27 (line in Coconut source)
E, F, G, H = mbb(3, 3, 4, 4), mbb(0, 0, 0, 0), mbb(1, 2, 5, 4), mbb(4, 0, 6, 3)  #28 (line in Coconut source)
FEW = dict(zip([A, B, C, D], "abcd"))  #29 (line in Coconut source)
MORE = {**FEW, E: "e", F: "f"}  #30 (line in Coconut source)
ALL = {**MORE, G: "g", H: "h"}  #31 (line in Coconut source)


def boxes(seed: int, n: int, top: int, size: int) -> T.List[MBB]:  #34 (line in Coconut source)
    """Rectangles with corners at whole numbers, some of which are the same."""  #35 (line in Coconut source)
    _coconut_where_gen_0 = random.Random(seed)  #40 (line in Coconut source)


    return [  #36 (line in Coconut source)
        mbb(x, y, x + _coconut_where_gen_0.randint(0, size), y + _coconut_where_gen_0.randint(0, size))  #37 (line in Coconut source)
        for x, y in [(_coconut_where_gen_0.randint(0, top), _coconut_where_gen_0.randint(0, top)) for _ in range(n)]]  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxes)  #34 (line in Coconut source)


def grown(keys: _coconut.typing.Iterable[MBB]) -> T.Any:  #43 (line in Coconut source)
    """A tree made by inserting one key at a time, with its position."""  #44 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_lambda_0 = (lambda t, _coconut_lambda_arg_1: ([(R.insert(k, i, t)) for [i, k] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #46 (line in Coconut source)
    else:  #45 (line in Coconut source)
        @_coconut_tco  #45 (line in Coconut source)
        @_coconut_match_params('2 t, _coconut_match_arg_1')  #45 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_set_name_t = _coconut.unmatched  #45 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #45 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #45 (line in Coconut source)
                t = _coconut.unmatched  #46 (line in Coconut source)
                i = _coconut.unmatched  #46 (line in Coconut source)
                k = _coconut.unmatched  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("t" not in _coconut_match_kwargs)):  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (t, (i, k))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_match_args[0]  #45 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #45 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (t, (i, k))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #45 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_0[1]  #45 (line in Coconut source)
            if _coconut_match_kwargs:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (t, (i, k))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            t = _coconut_match_set_name_t  #45 (line in Coconut source)
            i = _coconut_match_set_name_i  #45 (line in Coconut source)
            k = _coconut_match_set_name_k  #45 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #45 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (t, (i, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)
            return _coconut_tail_call_of(R.insert)(k, i, t)  #46 (line in Coconut source)

    return reduce(  #45 (line in Coconut source)
        (((lambda t, _coconut_lambda_arg_1: ([(R.insert(k, i, t)) for [i, k] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), enumerate(keys), T.cast(T.Any, R.empty()))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grown)  #43 (line in Coconut source)


SHAPES = [(60, 30, 5), (60, 3, 2), (60, 20, 0), (60, 1, 20), (7, 10, 10)]  #50 (line in Coconut source)


def same(t: T.Any, expected: T.Mapping[MBB, T.Any]) -> bool:  #53 (line in Coconut source)
    """Whether a tree is valid, and has just these keys and values, each of them once."""  #54 (line in Coconut source)
    return isValid(t) and R.length(t) == len(expected) and dict(R.toList(t)) == expected  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(same)  #53 (line in Coconut source)


def test_boxes() -> None:  #58 (line in Coconut source)
    assert area(mbb(1, 2, 4, 6)) == 12 and unionMBB(A, D) == mbb(0, 0, 7, 3)  #59 (line in Coconut source)
    assert unionsMBB([B, C, F]) == mbb(0, 0, 6, 3)  #60 (line in Coconut source)
    assert containsMBB(G, E) and containsMBB(G, G) and not containsMBB(E, G)  #61 (line in Coconut source)
    assert intersectMBB(G, H) == Just(mbb(4, 2, 5, 3))  #62 (line in Coconut source)
    assert intersectMBB(mbb(0, 0, 1, 1), mbb(1, 1, 2, 2)) == Just(mbb(1, 1, 1, 1))  #63 (line in Coconut source)
    assert intersectMBB(A, D) == nothing  #64 (line in Coconut source)
    assert isPointMBB(F) and not isPointMBB(A)  #65 (line in Coconut source)
    assert isValidMBB(A) and not isValidMBB(mbb(1, 0, 0, 0))  #66 (line in Coconut source)
    assert show(mbb(0, -1, 1, 2)) == "mbb 0.0 (-1.0) 1.0 2.0"  #67 (line in Coconut source)
    assert str(raised(lambda: unionsMBB([]))) == "unionsMBB: []"  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boxes)  #58 (line in Coconut source)


def test_the_packages_examples() -> None:  #71 (line in Coconut source)
    few, more, everything = map(lambda ks: R.fromList(ks.items()), [FEW, MORE, ALL])  #72 (line in Coconut source)
    assert R.null(R.empty()) and not R.null(few)  #73 (line in Coconut source)
    assert all((R.lookup(k, everything) == Just(x) for k, x in ALL.items()))  #74 (line in Coconut source)
    assert R.lookup(F, few) == nothing == R.lookup(A, R.empty())  #75 (line in Coconut source)
    assert [sorted(R.lookupRange(k, everything)) for k in (G, H)] == [  #76 (line in Coconut source)
        ["c", "e", "g"], ["b", "h"]]  #77 (line in Coconut source)
    assert sorted(R.lookupRange(mbb(0, 0, 7, 4), more)) == [*"abcdef",]  #79 (line in Coconut source)
    assert R.lookupContainsRange(mbb(0.5, 0.5, 0.5, 0.5), more) == ["a",]  #80 (line in Coconut source)
    assert sorted(R.lookupContainsRange(mbb(4.5, 2.5, 4.5, 2.5), everything)) == [  #81 (line in Coconut source)
        "g",  #82 (line in Coconut source)
        "h"]  #83 (line in Coconut source)
    assert sorted(R.keys(more)) == sorted(MORE) and sorted(R.values(more)) == [*"abcdef",]  #85 (line in Coconut source)
    assert same(R.union(more, few), MORE)  #86 (line in Coconut source)
    assert R.unionWith((_coconut.operator.add), more, few) == R.fromList(  #87 (line in Coconut source)
        {**MORE, **{k: x * 2 for k, x in FEW.items()}}.items())  #88 (line in Coconut source)
    assert same(R.delete(E, more), {k: x for k, x in MORE.items() if k != E})  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_packages_examples)  #71 (line in Coconut source)


def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        ks = _coconut.typing.cast(_coconut.typing.Any, None)  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        try: ks = _coconut_lambda_locals_0['ks'] if 'ks' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #94 (line in Coconut source)
        except _coconut.NameError: pass  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((k, i)) for [i, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
    else:  #94 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #94 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #94 (line in Coconut source)
                i = _coconut.unmatched  #99 (line in Coconut source)
                k = _coconut.unmatched  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, k))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #94 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, k))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_1[0]  #94 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_1[1]  #94 (line in Coconut source)
            if _coconut_match_kwargs:  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, k))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            i = _coconut_match_set_name_i  #94 (line in Coconut source)
            k = _coconut_match_set_name_k  #94 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #94 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
            return (k, i)  #99 (line in Coconut source)

    return _coconut_lambda_1  #94 (line in Coconut source)
@pytest.mark.parametrize("n, top, size", SHAPES)  #93 (line in Coconut source)
@pytest.mark.parametrize(  #94 (line in Coconut source)
    "make", [  #95 (line in Coconut source)
        grown,  #97 (line in Coconut source)
        lambda ks: R.fromList(  #98 (line in Coconut source)
            reversed((list)((_coconut.map)(((lambda _coconut_lambda_arg_0: ([((k, i)) for [i, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: ks, )))), [*enumerate(ks),]))))])  #99 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
def test_finding(make, n: int, top: int, size: int) -> None:  #103 (line in Coconut source)
    keys = boxes(n * top, n, top, size)  #104 (line in Coconut source)
    t = make(keys)  #105 (line in Coconut source)
    there = {k: i for i, k in enumerate(keys)}  #106 (line in Coconut source)
    assert same(t, there)  #107 (line in Coconut source)
    questions = [*boxes(1, 40, top, 6), *keys[:10]]  #108 (line in Coconut source)
    assert [R.lookup(q, t) for q in questions] == [  #109 (line in Coconut source)
        Just(there[q]) if q in there else nothing for q in questions]  #110 (line in Coconut source)
    assert [  #112 (line in Coconut source)
        [dict(f(q, t)) for q in questions]  #113 (line in Coconut source)
        for f in (  #114 (line in Coconut source)
            R.intersectWithKey, R.lookupRangeWithKey, R.lookupContainsRangeWithKey)  #115 (line in Coconut source)
        ] == [  #117 (line in Coconut source)
        [{k: i for k, i in there.items() if wanted(q, k)} for q in questions]  #118 (line in Coconut source)
        for wanted in (  #119 (line in Coconut source)
            lambda q, k: intersectMBB(q, k) != nothing,  #120 (line in Coconut source)
            containsMBB,  #121 (line in Coconut source)
            lambda q, k: containsMBB(k, q))]  #122 (line in Coconut source)



@pytest.mark.parametrize("n, top, size", SHAPES)  #127 (line in Coconut source)
@_coconut_lazy_annotated  #128 (line in Coconut source)
def test_every_step_of_growing_and_shrinking(n: int, top: int, size: int) -> None:  #128 (line in Coconut source)
    keys = boxes(n + top, n, top, size)  #129 (line in Coconut source)
    growing = [grown(keys[:i]) for i in range(n + 1)]  #130 (line in Coconut source)
    assert all(  #131 (line in Coconut source)
        (same(t, {k: j for j, k in enumerate(keys[:i])}) for i, t in enumerate(growing)))  #132 (line in Coconut source)
    gone = random.Random(n).sample(keys, n)  #134 (line in Coconut source)
    shrinking = list(scan(lambda t, k: R.delete(k, t), gone, growing[-1]))  #135 (line in Coconut source)
    there = {k: j for j, k in enumerate(keys)}  #136 (line in Coconut source)
    assert all(  #137 (line in Coconut source)
        (same(t, {k: j for k, j in there.items() if k not in gone[:i]})  #138 (line in Coconut source)
        for i, t in enumerate(shrinking)))  #139 (line in Coconut source)
    assert R.null(shrinking[-1])  #141 (line in Coconut source)



@pytest.mark.parametrize("n, m", [(40, 40), (3, 60), (60, 3), (0, 5), (5, 0)])  #144 (line in Coconut source)
@_coconut_lazy_annotated  #145 (line in Coconut source)
def test_union(n: int, m: int) -> None:  #145 (line in Coconut source)
    left, right = (  #146 (line in Coconut source)
        {k: f"{name}{i}" for i, k in enumerate(boxes(size, size, 4, 2))}  #147 (line in Coconut source)
        for name, size in (("l", n), ("r", m)))  #148 (line in Coconut source)
    t = R.unionWith((_coconut.operator.add), R.fromList(left.items()), R.fromList(right.items()))  #150 (line in Coconut source)
    both = [*left, *(k for k in right if k not in left)]  #151 (line in Coconut source)
    assert same(t, {k: left.get(k, "") + right.get(k, "") for k in both})  #152 (line in Coconut source)
    assert same(  #153 (line in Coconut source)
        R.union(R.fromList(left.items()), R.fromList(right.items())), {**right, **left})  #154 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(R.fromList(left.items()), R.fromList(right.items())) == t  #156 (line in Coconut source)



def test_joining_trees_of_any_depth() -> None:  #159 (line in Coconut source)
    far = mbb(100, 100, 101, 101)  #160 (line in Coconut source)
    sizes = [1, 2, 4, 5, 16, 17, 64, 70]  #161 (line in Coconut source)
    trees = [  #162 (line in Coconut source)
        R.fromList(((mbb(i, 0, i + 1, 1), i) for i in range(size))) for size in sizes]  #163 (line in Coconut source)
    assert [depth(t) for t in trees] == [1, 2, 2, 3, 3, 4, 4, 5]  #165 (line in Coconut source)
    joined = [unionDistinct(t, R.singleton(far, 0)) for t in trees]  #166 (line in Coconut source)
    assert all((isValid(t) for t in joined))  #167 (line in Coconut source)
    assert [R.length(t) for t in joined] == [size + 1 for size in sizes]  #168 (line in Coconut source)
    assert all(  #169 (line in Coconut source)
        (isValid(unionDistinct(t, fmap(_coconut_partial((_coconut.operator.add), 1), u))) for t in trees for u in trees))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joining_trees_of_any_depth)  #159 (line in Coconut source)


def test_instances() -> None:  #174 (line in Coconut source)
    t = R.fromList(ALL.items())  #175 (line in Coconut source)
    assert fmap(str.upper, t) == R.fromList(((k, x.upper()) for k, x in ALL.items()))  #176 (line in Coconut source)
    assert mapM(lambda x: Just(x * 2), t) == Just(fmap(lambda x: x * 2, t))  #177 (line in Coconut source)
    assert mapM(lambda x: nothing if x == "c" else Just(x), t) == nothing  #178 (line in Coconut source)
    assert R.mapMaybe(lambda x: Just(ord(x)) if x < "c" else nothing, t) == R.fromList([  #179 (line in Coconut source)
        (A, 97), (B, 98)])  #180 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(t, mempty) == t and hash(grown(ALL)) == hash(R.fromList(zip(ALL, range(8))))  #182 (line in Coconut source)
    assert t != R.fromList(MORE.items()) and t != 1  #183 (line in Coconut source)
    assert show(R.singleton(A, "a")) == 'fromList [(mbb 0.0 0.0 1.0 1.0,"a")]'  #184 (line in Coconut source)
    assert show(Just(R.empty())) == "Just (fromList [])"  #185 (line in Coconut source)
    assert foldWithMBB(lambda k, x: 1, lambda k, ns: sum(ns), 0, t) == 8  #186 (line in Coconut source)
    assert Strict.toLazy(Strict.toStrict(t)) == t == Strict.map(ident, t)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #174 (line in Coconut source)


def test_binary() -> None:  #190 (line in Coconut source)
    t = R.fromList(MORE.items())  #191 (line in Coconut source)
    assert decode(R.RTree[str], encode(t)) == t  #192 (line in Coconut source)
    # (as in Haskell: which constructor it is, and then its fields)
    assert encode(R.empty()) == b"\0"  #194 (line in Coconut source)
    assert encode(R.singleton(F, ())) == b"\1" + encode(F)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary)  #190 (line in Coconut source)


def test_quickcheck() -> None:  #198 (line in Coconut source)
    def law(t: R.RTree[int], box: MBB) -> bool:  #199 (line in Coconut source)
        return (isValid(t)  #200 (line in Coconut source)
            and isValidMBB(box)  #201 (line in Coconut source)
            and R.delete(box, R.insert(box, 1, t)) == R.delete(box, t))  #202 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(law, None, lambda: {"R": lambda: R, "int": lambda: int, "MBB": lambda: MBB, "bool": lambda: bool})  #199 (line in Coconut source)


    assert isSuccess(  #205 (line in Coconut source)
        unIO(quickCheckWithResult(stdArgs._replace(chatty=False), law)))  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quickcheck)  #198 (line in Coconut source)
