#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe31351b4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Functor/Bind.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Bind (the semigroupoids package): >>= without needing a pure.

What's at a key of a mapping goes on with what's at the same key of the mapping
that a function gives for it:

    {"a": 1, "b": 2} >>- (x => {"a": x + 1}) == {"a": 2}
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import rebuild  #13 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    @_coconut_tco  #16 (line in Coconut source)
    def bind1(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #16 (line in Coconut source)
        """
    (>>-) :: Bind m => m a -> (a -> m b) -> m b
    """  #16 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #21 (line in Coconut source)
            _coconut_case_m_0 = m  #21 (line in Coconut source)
            return rebuild(  #22 (line in Coconut source)
                _coconut_case_m_0, ((k, ys[k]) for k, ys in ((k, func(x)) for k, x in _coconut_case_m_0.items()) if k in ys))  #23 (line in Coconut source)
        return bind(m, func)  #25 (line in Coconut source)


else:  #16 (line in Coconut source)
    @_coconut_tco  #16 (line in Coconut source)
    @_coconut_match_params('0 m, func', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #16 (line in Coconut source)
    def bind1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #16 (line in Coconut source)
        """
    (>>-) :: Bind m => m a -> (a -> m b) -> m b
    """  #16 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #16 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #16 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #16 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #16 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #21 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #21 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, _Mapping):  #21 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_0  #21 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #21 (line in Coconut source)
                    if not _coconut_match_kwargs:  #21 (line in Coconut source)
                        _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                m = _coconut_match_set_name_m  #21 (line in Coconut source)
                func = _coconut_match_set_name_func  #21 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #22 (line in Coconut source)
                    m, ((k, ys[k]) for k, ys in ((k, func(x)) for k, x in m.items()) if k in ys))  #23 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #25 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #25 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #25 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #25 (line in Coconut source)
                if not _coconut_match_kwargs:  #25 (line in Coconut source)
                    _coconut_match_check_0 = True  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                m = _coconut_match_set_name_m  #25 (line in Coconut source)
                func = _coconut_match_set_name_func  #25 (line in Coconut source)

                return _coconut_tail_call_of(bind)(m, func)  #25 (line in Coconut source)



        if _coconut_match_check_0 is False:  #16 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind1', _coconut_match_args, _coconut_match_kwargs)  #16 (line in Coconut source)




@_coconut_tco  #28 (line in Coconut source)
def join1(m: T.Any) -> T.Any:  #28 (line in Coconut source)
    """
    join :: Bind m => m (m a) -> m a
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(bind1)(m, ident)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join1)  #28 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def bind1Flipped(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #35 (line in Coconut source)
    """
    (-<<) :: Bind m => (a -> m b) -> m a -> m b
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(bind1)(m, func)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind1Flipped)  #35 (line in Coconut source)


def kleisli1(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #42 (line in Coconut source)
    """
    (->-) :: Bind m => (a -> m b) -> (b -> m c) -> a -> m c
    """  #45 (line in Coconut source)
    return lambda x: bind1(f(x), g)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli1)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def kleisli1Flipped(g: _coconut.typing.Callable[[T.Any], T.Any], f: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #49 (line in Coconut source)
    """
    (-<-) :: Bind m => (b -> m c) -> (a -> m b) -> a -> m c
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(kleisli1)(f, g)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli1Flipped)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def apDefault(fs: T.Any, xs: T.Any) -> T.Any:  #56 (line in Coconut source)
    """
    apDefault :: Bind f => f (a -> b) -> f a -> f b
    -- ap1, from bind1
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(bind1)(fs, lambda func: fmap(func, xs))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apDefault)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def returning(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #64 (line in Coconut source)
    """
    returning :: Functor f => f a -> (a -> b) -> f b
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returning)  #64 (line in Coconut source)


_coconut_op_U3e_U3e_U2d = bind1  #75 (line in Coconut source)
_coconut_op_U2d_U3c_U3c = bind1Flipped  #76 (line in Coconut source)
_coconut_op_U2d_U3e_U2d = kleisli1  #77 (line in Coconut source)
_coconut_op_U2d_U3c_U2d = kleisli1Flipped  #78 (line in Coconut source)


__all__ = [  #81 (line in Coconut source)
    "bind1",  #82 (line in Coconut source)
    "join1",  #83 (line in Coconut source)
    "bind1Flipped",  #84 (line in Coconut source)
    "kleisli1",  #85 (line in Coconut source)
    "kleisli1Flipped",  #86 (line in Coconut source)
    "apDefault",  #87 (line in Coconut source)
    "returning", "_coconut_op_U3e_U3e_U2d", "_coconut_op_U2d_U3c_U3c", "_coconut_op_U2d_U3e_U2d", "_coconut_op_U2d_U3c_U2d"]  #88 (line in Coconut source)
