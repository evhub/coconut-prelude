#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x930a7cca

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Apecs/Experimental/Util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Experimental.Util: spatial hashing, for finding what's near by.

A spatial hash goes by two vectors: the size of a cell, which quantize divides
a place in the world by, and the size of the table, in cells, by which flatten
turns a cell into a number. A vector is any functor with an Applicative that
goes element by element, such as Linear's V2.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from math import floor  #11 (line in Coconut source)

from prelude.base.classes import liftA2  #13 (line in Coconut source)
from prelude.base.foldable import foldr  #14 (line in Coconut source)
from prelude.base.foldable import sequenceA  #14 (line in Coconut source)
from prelude.base.foldable import toList  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def quantize(cell: T.Any, vec: T.Any) -> T.Any:  #18 (line in Coconut source)
    """
    quantize :: (Fractional (v a), Integral b, RealFrac a, Functor v) => v a -> v a -> v b
    -- the cell that a place is in: quantize(V2(10, 10), V2(25, -5)) == V2(2, -1)
    """  #22 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def _coconut_lambda_0(size: T.Any, x: T.Any):  #23 (line in Coconut source)
        return _coconut_tail_call_of(floor)(x / size)  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #23 (line in Coconut source)



    return _coconut_tail_call_of(liftA2)((_coconut_lambda_0), cell, vec)  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantize)  #18 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def flatten(size: T.Any, vec: T.Any) -> Maybe[int]:  #26 (line in Coconut source)
    """
    flatten :: (Applicative v, Integral a, Foldable v) => v a -> v a -> Maybe a
    -- the number of a cell in a table of some size, if it's in it
    """  #30 (line in Coconut source)
    if inbounds(size, vec):  #31 (line in Coconut source)
        return _coconut_tail_call_of(Just)(flatten_(size, vec))  #31 (line in Coconut source)
    return nothing  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #26 (line in Coconut source)


def inbounds(size: T.Any, vec: T.Any) -> bool:  #34 (line in Coconut source)
    """
    inbounds :: (Num a, Ord a, Applicative v, Foldable v) => v a -> v a -> Bool
    -- whether a vector is between 0 and size, which it can be equal to
    """  #38 (line in Coconut source)
    def _coconut_lambda_1(v: T.Any, s: T.Any):  #39 (line in Coconut source)
        return 0 <= v <= s  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"T": lambda: T})  #39 (line in Coconut source)



    return all(toList(liftA2((_coconut_lambda_1), vec, size)))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inbounds)  #34 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def region(low: T.Any, high: T.Any) -> T.List[T.Any]:  #42 (line in Coconut source)
    """
    region :: (Enum a, Applicative v, Traversable v) => v a -> v a -> [v a]
    -- all the vectors from one to another
    """  #46 (line in Coconut source)
    def _coconut_lambda_2(a: int, b: int):  #47 (line in Coconut source)
        return [*range(a, b + 1),]  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #47 (line in Coconut source)



    return _coconut_tail_call_of(sequenceA)(liftA2((_coconut_lambda_2), low, high))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(region)  #42 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def flatten_(size: T.Any, vec: T.Any) -> int:  #50 (line in Coconut source)
    """
    flatten' :: (Applicative v, Integral a, Foldable v) => v a -> v a -> a
    -- flatten for a vector that's known to be in bounds
    """  #54 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0, acc: ([(n * acc + x) for [n, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, acc')  #55 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #55 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #55 (line in Coconut source)
                n = _coconut.unmatched  #55 (line in Coconut source)
                x = _coconut.unmatched  #55 (line in Coconut source)
                acc = _coconut.unmatched  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs))):  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, x), acc)', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #55 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, x), acc)', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_0[0]  #55 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #55 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_temp_1  #55 (line in Coconut source)
            if _coconut_match_kwargs:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, x), acc)', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            n = _coconut_match_set_name_n  #55 (line in Coconut source)
            x = _coconut_match_set_name_x  #55 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #55 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #55 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, x), acc)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
            return n * acc + x  #55 (line in Coconut source)

    return _coconut_tail_call_of(foldr)((((lambda _coconut_lambda_arg_0, acc: ([(n * acc + x) for [n, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), 0, liftA2((_coconut_comma_op), size, vec))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten_)  #50 (line in Coconut source)


__all__ = ["quantize", "flatten", "inbounds", "region", "flatten_"]  #58 (line in Coconut source)
