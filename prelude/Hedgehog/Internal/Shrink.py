#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5546adf

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Shrink.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Shrink: ways to make a value smaller, best first.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import math as _math  #6 (line in Coconut source)

from prelude.base.num import quot  #8 (line in Coconut source)


def halves(n: int) -> _coconut.typing.Iterable[int]:  #11 (line in Coconut source)
    """
    halves :: Integral a => a -> [a]
    -- n, half of it, and so on, until 0
    """  #15 (line in Coconut source)
    return (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_coconut_complex_partial(quot, {1: 2}, 2, ()), n))  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(halves)  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)

def consNub(x: _coconut_typevar_A_0, ys: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  #19 (line in Coconut source)
    """
    consNub :: Eq a => a -> [a] -> [a]
    -- puts x in front, unless it's there already
    """  #23 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ([] if (list)(_coconut_iter_getitem(ys, _coconut.slice(None, 1))) == [x,] else [x,]), _coconut_eager_thunk(lambda: ys))))  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consNub)  #19 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def towards(destination: int, x: int) -> _coconut.typing.Iterable[int]:  #27 (line in Coconut source)
        """
    towards :: Integral a => a -> a -> [a]
    -- values that get closer to x from the destination:
    --  towards(0, 100) == [0, 50, 75, 88, 94, 97, 99]
    """  #27 (line in Coconut source)

        if destination == x:  #34 (line in Coconut source)
            return []  #34 (line in Coconut source)
        # (so that a bool or a bit only has one thing to try)
        if destination == 0 and x == 1:  #36 (line in Coconut source)
            return [0,]  #36 (line in Coconut source)
        return consNub(  #37 (line in Coconut source)
            destination, [x - h for h in halves(quot(x, 2) - quot(destination, 2))])  #38 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 destination, x', {"destination": 'int', "x": 'int', "return": '_coconut.typing.Iterable[int]'})  #27 (line in Coconut source)
    def towards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """
    towards :: Integral a => a -> a -> [a]
    -- values that get closer to x from the destination:
    --  towards(0, 100) == [0, 50, 75, 88, 94, 97, 99]
    """  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("destination" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("destination")  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_set_name_destination = _coconut_match_temp_0  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                destination = _coconut_match_set_name_destination  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)
                if destination == x:  #34 (line in Coconut source)

                    return []  #34 (line in Coconut source)

                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and (_coconut_match_args[1] == 1):  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)

                return [0,]  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("destination" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("destination")  #37 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_set_name_destination = _coconut_match_temp_2  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                destination = _coconut_match_set_name_destination  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)

                return _coconut_tail_call_of(consNub)(  #37 (line in Coconut source)
                    destination, [x - h for h in halves(quot(x, 2) - quot(destination, 2))])  #38 (line in Coconut source)



        if _coconut_match_check_0 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def towards', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




def towardsFloat(destination: float, x: float) -> _coconut.typing.Iterable[float]:  #42 (line in Coconut source)
    """
    towardsFloat :: RealFloat a => a -> a -> [a]
    """  #45 (line in Coconut source)
    return [] if destination == x else (  #46 (line in Coconut source)
        (takewhile)(lambda y: y != x and _math.isfinite(y),  #49 (line in Coconut source)
        (map)(lambda d: x - d,  #48 (line in Coconut source)
        iterate((_coconut_complex_partial(_coconut.operator.truediv, {1: 2}, 2, ())), x - destination))))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(towardsFloat)  #42 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)

def removes(k: int, xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[T.List[_coconut_typevar_A_1]]:  #53 (line in Coconut source)
    """
    removes :: Int -> [a] -> [[a]]
    -- every way to take out k elements in a row, counting in steps of k
    """  #57 (line in Coconut source)
    return (list(xs[:i]) + list(xs[i + k:]) for i in range(0, len(xs) - k + 1, k))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removes)  #53 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #61 (line in Coconut source)

def list_(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[T.List[_coconut_typevar_A_2]]:  #61 (line in Coconut source)
    """
    list :: [a] -> [[a]]
    -- shorter lists: the empty one, both halves, and so on
    """  #65 (line in Coconut source)
    return flatten((removes(k, xs) for k in halves(len(xs))))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #61 (line in Coconut source)


__all__ = [  #69 (line in Coconut source)
    "towards",  #70 (line in Coconut source)
    "towardsFloat",  #71 (line in Coconut source)
    "list_",  #72 (line in Coconut source)
    "halves",  #73 (line in Coconut source)
    "removes",  #74 (line in Coconut source)
    "consNub"]  #75 (line in Coconut source)
