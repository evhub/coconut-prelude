#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4ac7b1d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Traversable/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Traversable: the Traversable class (data structures that can be
traversed from left to right, performing an action on each element).

Traversable instances: Python sequences, tuples, mappings, and anything
with a __traverse__ method (Maybe, Either, the newtypes in Data.Monoid,
etc.); the result is rebuilt with the same type as the input.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #11 (line in Coconut source)

from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import mempty  #13 (line in Coconut source)
from prelude.base.classes import rebuild  #13 (line in Coconut source)
from prelude.base.foldable import Traversable  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #14 (line in Coconut source)
from prelude.base.foldable import sequenceA  #14 (line in Coconut source)
from prelude.base.foldable import mapM  #14 (line in Coconut source)
from prelude.base.foldable import sequence  #14 (line in Coconut source)
from prelude.base.foldable import forM  #14 (line in Coconut source)


import prelude.base.foldable as _foldable  #24 (line in Coconut source)
from prelude.base.instances import defines  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def _refill(xs: T.Any, ys: _coconut.typing.Sequence[T.Any]) -> T.Any:  #28 (line in Coconut source)
        # (the structure of xs, with ys as its elements)
        _coconut_case_xs_0 = xs  #31 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__traverse__") or (isinstance)(_coconut_case_xs_0, _Mapping):  #31 (line in Coconut source)
            from prelude.Control.Monad.State import evalState  #32 (line in Coconut source)
            from prelude.Control.Monad.State import state  #32 (line in Coconut source)
            return evalState(traverse(lambda _: state(lambda i: (ys[i], i + 1)), _coconut_case_xs_0), 0)  #33 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #34 (line in Coconut source)
        return rebuild(_coconut_case_xs_1, ys)  #34 (line in Coconut source)


else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #28 (line in Coconut source)
    def _refill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #31 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #31 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_1  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #31 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #31 (line in Coconut source)
                if (defines)(xs, "__traverse__") or (isinstance)(xs, _Mapping):  #31 (line in Coconut source)

                    from prelude.Control.Monad.State import evalState  #32 (line in Coconut source)
                    from prelude.Control.Monad.State import state  #32 (line in Coconut source)
                    return _coconut_tail_call_of(evalState)(traverse(lambda _: state(lambda i: (ys[i], i + 1)), xs), 0)  #33 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #34 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2  #34 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_3  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #34 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #34 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, ys)  #34 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refill', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #37 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_S_0, T.Any], (_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any])], init: _coconut_typevar_S_0, xs: T.Any) -> (_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]):  #37 (line in Coconut source)
    """
    mapAccumL :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    -- maps over the elements from left to right, passing along a state
    """  #41 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_ys_0 = _foldable.mapAccumL(func, init, _foldable.toList(xs))  #43 (line in Coconut source)


    return (_coconut_where_acc_0, _refill(xs, _coconut_where_ys_0))  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #37 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #46 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_S_1, T.Any], (_coconut.typing.Tuple[_coconut_typevar_S_1, T.Any])], init: _coconut_typevar_S_1, xs: T.Any) -> (_coconut.typing.Tuple[_coconut_typevar_S_1, T.Any]):  #46 (line in Coconut source)
    """
    mapAccumR :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    -- mapAccumL, but from right to left
    """  #50 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_ys_1 = _foldable.mapAccumR(func, init, _foldable.toList(xs))  #52 (line in Coconut source)


    return (_coconut_where_acc_1, _refill(xs, _coconut_where_ys_1))  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #46 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def forA(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #55 (line in Coconut source)
    """
    for :: (Traversable t, Applicative f) => t a -> (a -> f b) -> f (t b)
    -- Haskell's for (renamed to avoid both the Python keyword and
    --  Foldable's for_)
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forA)  #55 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def mapAccumM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, xs: T.Any) -> T.Any:  #64 (line in Coconut source)
    """
    mapAccumM :: (Monad m, Traversable t) => (s -> a -> m (s, b)) -> s -> t a -> m (s, t b)
    -- as in base: a traversal in StateT s m
    """  #68 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import StateT  #69 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import runStateT  #69 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((s, ys)) for [ys, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #78 (line in Coconut source)
    else:  #70 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #70 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut.unmatched  #70 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #70 (line in Coconut source)
                ys = _coconut.unmatched  #78 (line in Coconut source)
                s = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ys, s))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #70 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ys, s))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_match_temp_4[0]  #70 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_4[1]  #70 (line in Coconut source)
            if _coconut_match_kwargs:  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ys, s))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
            ys = _coconut_match_set_name_ys  #70 (line in Coconut source)
            s = _coconut_match_set_name_s  #70 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #70 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ys, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
            return (s, ys)  #78 (line in Coconut source)

    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            s = x = _coconut.typing.cast(_coconut.typing.Any, None)  #70 (line in Coconut source)
        else:  #70 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #70 (line in Coconut source)
            except _coconut.NameError: pass  #70 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #70 (line in Coconut source)
            except _coconut.NameError: pass  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((y, s2)) for [s2, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #73 (line in Coconut source)
        else:  #70 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #70 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut.unmatched  #70 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #70 (line in Coconut source)
                    s2 = _coconut.unmatched  #73 (line in Coconut source)
                    y = _coconut.unmatched  #73 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #70 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((s2, y))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #70 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #70 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((s2, y))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_match_temp_5[0]  #70 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5[1]  #70 (line in Coconut source)
                if _coconut_match_kwargs:  #70 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((s2, y))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #70 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((s2, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
                return (y, s2)  #73 (line in Coconut source)

        return _coconut_lambda_1  #70 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((s, ys)) for [ys, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #78 (line in Coconut source)
        (runStateT)(  #77 (line in Coconut source)
        traverse(  #71 (line in Coconut source)
            lambda x: StateT(  #72 (line in Coconut source)
                lambda s: (fmap)(((lambda _coconut_lambda_arg_0: ([((y, s2)) for [s2, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, lambda: x, )))), func(s, x))),  #73 (line in Coconut source)
            xs),  #75 (line in Coconut source)
        init))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumM)  #64 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def forAccumM(init: T.Any, xs: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #82 (line in Coconut source)
    """
    forAccumM :: (Monad m, Traversable t) => s -> t a -> (s -> a -> m (s, b)) -> m (s, t b)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumM)(func, init, xs)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAccumM)  #82 (line in Coconut source)


def fmapDefault(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    fmapDefault :: Traversable t => (a -> b) -> t a -> t b
    -- fmap defined from traverse, in the Identity applicative
    """  #93 (line in Coconut source)
    from prelude.Data.Functor.Identity import Identity  #94 (line in Coconut source)
    return asTypeOf(traverse(_coconut_base_compose(func, (Identity, 0, False)), xs), Identity(None)).runIdentity  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapDefault)  #89 (line in Coconut source)


def foldMapDefault(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    foldMapDefault :: (Traversable t, Monoid m) => (a -> m) -> t a -> m
    -- foldMap defined from traverse, in the Const applicative
    """  #102 (line in Coconut source)
    from prelude.Data.Functor.Const import Const  #103 (line in Coconut source)
    return asTypeOf(traverse(_coconut_base_compose(func, (Const, 0, False)), xs), Const(mempty)).getConst  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapDefault)  #98 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "Traversable",  #108 (line in Coconut source)
    "traverse",  #109 (line in Coconut source)
    "sequenceA",  #110 (line in Coconut source)
    "mapM",  #111 (line in Coconut source)
    "sequence",  #112 (line in Coconut source)
    "forM",  #113 (line in Coconut source)
    "mapAccumL",  #114 (line in Coconut source)
    "mapAccumR",  #115 (line in Coconut source)
    "forA",  #116 (line in Coconut source)
    "mapAccumM",  #117 (line in Coconut source)
    "forAccumM",  #118 (line in Coconut source)
    "fmapDefault",  #119 (line in Coconut source)
    "foldMapDefault"]  #120 (line in Coconut source)
