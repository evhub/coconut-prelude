#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x345e3f34

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/FRP/Yampa/Integration.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa.Integration: how things add up over time.

What's integrated can be a number, a vector (Linear's), or a tuple of them.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Control.Arrow import split  #9 (line in Coconut source)
from prelude.Control.Category import andThen  #10 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  #11 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumBy  #12 (line in Coconut source)
from prelude.FRP.Yampa.Hybrid import accumHoldBy  #12 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #13 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    def plus(x: T.Any, y: T.Any) -> T.Any:  #16 (line in Coconut source)
        """
    (^+^) :: VectorSpace v a => v -> v -> v
    """  #16 (line in Coconut source)

        _coconut_case_x_0 = x  #21 (line in Coconut source)
        _coconut_case_y_0 = y  #21 (line in Coconut source)
        if type(_coconut_case_x_0) is tuple and type(_coconut_case_y_0) is tuple:  #21 (line in Coconut source)
            return (*map(plus, _coconut_case_x_0, _coconut_case_y_0),)  #21 (line in Coconut source)
        # (0 is what zero is until it's known what it should be like)
        _coconut_case_item_0 = x  #23 (line in Coconut source)
        if _coconut.bool():  #23 (line in Coconut source)
            assert _coconut_case_item_0 == 0  #23 (line in Coconut source)
            _coconut_case_y_1 = y  #23 (line in Coconut source)
            if type(_coconut_case_y_1) is tuple:  #23 (line in Coconut source)
                return _coconut_case_y_1  #23 (line in Coconut source)
        return x + y  #24 (line in Coconut source)


else:  #16 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #16 (line in Coconut source)
    def plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #16 (line in Coconut source)
        """
    (^+^) :: VectorSpace v a => v -> v -> v
    """  #16 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #16 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #16 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #16 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #16 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #21 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #21 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #21 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #21 (line in Coconut source)
                if not _coconut_match_kwargs:  #21 (line in Coconut source)
                    _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                x = _coconut_match_set_name_x  #21 (line in Coconut source)
                y = _coconut_match_set_name_y  #21 (line in Coconut source)
                if type(x) is tuple and type(y) is tuple:  #21 (line in Coconut source)

                    return (*map(plus, x, y),)  #21 (line in Coconut source)

                else:  #21 (line in Coconut source)
                    _coconut_match_check_0 = False  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #23 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #23 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #23 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_2  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                y = _coconut_match_set_name_y  #23 (line in Coconut source)
                if type(y) is tuple:  #23 (line in Coconut source)

                    return y  #23 (line in Coconut source)
                else:  #23 (line in Coconut source)
                    _coconut_match_check_0 = False  #23 (line in Coconut source)

        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #24 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #24 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #24 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #24 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                x = _coconut_match_set_name_x  #24 (line in Coconut source)
                y = _coconut_match_set_name_y  #24 (line in Coconut source)

                return x + y  #24 (line in Coconut source)



        if _coconut_match_check_0 is False:  #16 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plus', _coconut_match_args, _coconut_match_kwargs)  #16 (line in Coconut source)




if TYPE_CHECKING:  #27 (line in Coconut source)
    def times(n: float, x: T.Any) -> T.Any:  #27 (line in Coconut source)
        """
    (*^) :: VectorSpace v a => a -> v -> v
    """  #27 (line in Coconut source)

        _coconut_case_x_1 = x  #32 (line in Coconut source)
        if type(_coconut_case_x_1) is tuple:  #32 (line in Coconut source)
            return (*map(_coconut_partial(times, n), _coconut_case_x_1),)  #32 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #33 (line in Coconut source)
        return _coconut_case_x_2 * n  #33 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_match_params('0 n, x', {"n": 'float', "x": 'T.Any', "return": 'T.Any'})  #27 (line in Coconut source)
    def times(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """
    (*^) :: VectorSpace v a => a -> v -> v
    """  #27 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_1:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #32 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_1 = True  #32 (line in Coconut source)
            if _coconut_match_check_1:  #32 (line in Coconut source)
                n = _coconut_match_set_name_n  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)
                if type(x) is tuple:  #32 (line in Coconut source)

                    return (*map(_coconut_partial(times, n), x),)  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut_match_check_1 = False  #32 (line in Coconut source)

        if not _coconut_match_check_1:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #33 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_1 = True  #33 (line in Coconut source)
            if _coconut_match_check_1:  #33 (line in Coconut source)
                n = _coconut_match_set_name_n  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)

                return x * n  #33 (line in Coconut source)



        if _coconut_match_check_1 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def times', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def iterFrom(func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0, float, _coconut_typevar_B_0], _coconut_typevar_B_0], x: _coconut_typevar_B_0) -> SF[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #36 (line in Coconut source)
    """
    iterFrom :: (a -> a -> DTime -> b -> b) -> b -> SF a b
    -- from a function of the last input, this one, the time between them, and
    --  the last output
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(SF)(lambda a: (x, _coconut_partial(_iterated, func, a, x)))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterFrom)  #36 (line in Coconut source)


def _iterated(  #45 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #46 (line in Coconut source)
    before: T.Any,  #47 (line in Coconut source)
    y: T.Any,  #48 (line in Coconut source)
    dt: float,  #49 (line in Coconut source)
    x: T.Any  #50 (line in Coconut source)
    ) -> T.Any:  #51 (line in Coconut source)
    after = func(before, x, dt, y)  #52 (line in Coconut source)
    return (after, _coconut_partial(_iterated, func, x, after))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterated)  #45 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _from_zero(func: _coconut.typing.Callable[[T.Any, T.Any, float, T.Any], T.Any]) -> SF[T.Any, T.Any]:  #56 (line in Coconut source)
    """iterFrom a zero that's like the input."""  #57 (line in Coconut source)
    return _coconut_tail_call_of(SF)(lambda x: iterFrom(func, times(0, x)).sfTF(x))  #58 (line in Coconut source)


#: integral :: (Fractional s, VectorSpace a s) => SF a a
#: -- with the rectangle rule, from 0
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_zero)  #56 (line in Coconut source)


integral: SF[T.Any, T.Any] = _from_zero(lambda before, _, dt, y: plus(y, times(dt, before)))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)

#: trapezoidIntegral :: (Fractional s, VectorSpace a s) => SF a a
#: -- with the trapezoid rule
trapezoidIntegral: SF[T.Any, T.Any] = _from_zero(  #67 (line in Coconut source)
    lambda before, x, dt, y: plus(y, times(dt / 2, plus(before, x))))  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)

#: derivative :: (Fractional s, VectorSpace a s) => SF a a
#: -- how fast the input is changing (0 at first)
derivative: SF[T.Any, T.Any] = _from_zero(  #73 (line in Coconut source)
    lambda before, x, dt, _: times(1 / dt, plus(x, times(-1, before))))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def imIntegral(x: _coconut_typevar_A_1) -> SF[_coconut_typevar_A_1, _coconut_typevar_A_1]:  #78 (line in Coconut source)
    """
    imIntegral :: (Fractional s, VectorSpace a s) => a -> SF a a
    -- an integral from x that uses each input for the time before it
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(iterFrom)((lambda _, new, dt, y: plus(y, times(dt, new))), x)  #83 (line in Coconut source)


#: impulseIntegral :: (Fractional k, VectorSpace a k) => SF (a, Event a) a
#: -- the integral, to which events add what's in them at once
if not TYPE_CHECKING: _coconut_lazy_annotate_def(imIntegral)  #78 (line in Coconut source)


impulseIntegral: SF[(_coconut.typing.Tuple[T.Any, MaybeEvent[T.Any]]), T.Any] = (  #88 (line in Coconut source)
    (andThen)(split(integral, accumHoldBy(plus, 0)), (lambda pair: plus(pair[1], pair[0]))))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

#: count :: Integral b => SF (Event a) (Event b)
#: -- how many events there have been, in each one
count: SF[MaybeEvent[T.Any], MaybeEvent[int]] = accumBy(lambda n, _: n + 1, 0)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "iterFrom",  #98 (line in Coconut source)
    "integral",  #99 (line in Coconut source)
    "trapezoidIntegral",  #100 (line in Coconut source)
    "derivative",  #101 (line in Coconut source)
    "imIntegral",  #102 (line in Coconut source)
    "impulseIntegral",  #103 (line in Coconut source)
    "count"]  #104 (line in Coconut source)
