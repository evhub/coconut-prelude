#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6306940e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Math/NumberTheory/Roots.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Roots (the integer-roots package): the whole parts of the roots of
ints of any size, and whether they're exact:

    integerSquareRoot(10 ** 40 + 1) == 10 ** 20
    exactRoot(5, 7 ** 500) == Just(7 ** 100)
    highestPower(46656) == (6, 6)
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



from math import isqrt as _isqrt  #10 (line in Coconut source)

from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)


@_coconut_tco  #15 (line in Coconut source)
def integerSquareRoot(n: int) -> int:  #15 (line in Coconut source)
    """
    integerSquareRoot :: Integral a => a -> a
    -- the largest int whose square isn't more than n
    """  #19 (line in Coconut source)
    if n >= 0:  #20 (line in Coconut source)
        return _coconut_tail_call_of(_isqrt)(n)  #20 (line in Coconut source)
    return _coconut_tail_call_of(error)("integerSquareRoot: negative argument")  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integerSquareRoot)  #15 (line in Coconut source)


def isSquare(n: int) -> bool:  #23 (line in Coconut source)
    """
    isSquare :: Integral a => a -> Bool
    """  #26 (line in Coconut source)
    # (most ints that aren't squares are told apart by their last bits)
    return n >= 0 and 0x202021202030213 >> (n & 63) & 1 == 1 and _isqrt(n)**2 == n  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSquare)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def exactSquareRoot(n: int) -> Maybe[int]:  #31 (line in Coconut source)
    """
    exactSquareRoot :: Integral a => a -> Maybe a
    """  #34 (line in Coconut source)
    if isSquare(n):  #35 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_isqrt(n))  #35 (line in Coconut source)
    return nothing  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exactSquareRoot)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _root(k: int, n: int, x: int) -> int:  #38 (line in Coconut source)
    """The k'th root of a positive n, by Newton's method, from an x that isn't less than it."""  #39 (line in Coconut source)
    while True:  #38 (line in Coconut source)
        y = ((k - 1) * x + n // x**(k - 1)) // k  #40 (line in Coconut source)
        if y >= x:  #41 (line in Coconut source)
            return x  #41 (line in Coconut source)
        try:  #41 (line in Coconut source)
            _coconut_tre_check_0 = _root is _coconut_recursive_func_0  #41 (line in Coconut source)
        except _coconut.NameError:  #41 (line in Coconut source)
            _coconut_tre_check_0 = False  #41 (line in Coconut source)
        if _coconut_tre_check_0:  #41 (line in Coconut source)
            (k, n, x,) = (k, n, y,)  #41 (line in Coconut source)
            continue  #41 (line in Coconut source)
        else:  #41 (line in Coconut source)
            return _coconut_tail_call_of(_root)(k, n, y)  #41 (line in Coconut source)
        return None  #38 (line in Coconut source)


_coconut_recursive_func_0 = _root  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #38 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def integerRoot(k: int, n: int) -> int:  #44 (line in Coconut source)
        """
    integerRoot :: (Integral a, Integral b) => b -> a -> a
    -- the largest int whose k'th power isn't more than n; n can be negative if k is odd
    """  #44 (line in Coconut source)

        if k < 1:  #50 (line in Coconut source)
            return error("integerRoot: exponent must be positive")  #50 (line in Coconut source)
        if k == 1:  #51 (line in Coconut source)
            return n  #51 (line in Coconut source)
        if n < 0 and k % 2 == 0:  #52 (line in Coconut source)
            return error(  #52 (line in Coconut source)
                "integerRoot: negative radicand for even exponent")  #53 (line in Coconut source)
        if n < 0:  #55 (line in Coconut source)
            root = -integerRoot(k, -n)  #56 (line in Coconut source)
            return root if root**k == n else root - 1  #57 (line in Coconut source)
        if k == 2:  #58 (line in Coconut source)
            return _isqrt(n)  #58 (line in Coconut source)
        if n < 1 << k:  #59 (line in Coconut source)
            return min(n, 1)  #59 (line in Coconut source)
        return _root(k, n, 1 << -(-n.bit_length() // k))  #60 (line in Coconut source)


else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 k, n', {"k": 'int', "n": 'int', "return": 'int'})  #44 (line in Coconut source)
    def integerRoot(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    integerRoot :: (Integral a, Integral b) => b -> a -> a
    -- the largest int whose k'th power isn't more than n; n can be negative if k is odd
    """  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                k = _coconut_match_set_name_k  #50 (line in Coconut source)
                if k < 1:  #50 (line in Coconut source)

                    return _coconut_tail_call_of(error)("integerRoot: exponent must be positive")  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #51 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                n = _coconut_match_set_name_n  #51 (line in Coconut source)

                return n  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #52 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_1  #52 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                k = _coconut_match_set_name_k  #52 (line in Coconut source)
                n = _coconut_match_set_name_n  #52 (line in Coconut source)
                if n < 0 and k % 2 == 0:  #52 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #52 (line in Coconut source)
                        "integerRoot: negative radicand for even exponent")  #53 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #55 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #55 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_3  #55 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                k = _coconut_match_set_name_k  #55 (line in Coconut source)
                n = _coconut_match_set_name_n  #55 (line in Coconut source)
                if n < 0:  #55 (line in Coconut source)

                    root = -integerRoot(k, -n)  #56 (line in Coconut source)
                    return root if root**k == n else root - 1  #57 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut_match_check_0 = False  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #58 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #58 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_5  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                n = _coconut_match_set_name_n  #58 (line in Coconut source)

                return _coconut_tail_call_of(_isqrt)(n)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #59 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #59 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_6  #59 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                k = _coconut_match_set_name_k  #59 (line in Coconut source)
                n = _coconut_match_set_name_n  #59 (line in Coconut source)
                if n < 1 << k:  #59 (line in Coconut source)

                    return min(n, 1)  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_0 = False  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #60 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #60 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_8  #60 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_9  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                k = _coconut_match_set_name_k  #60 (line in Coconut source)
                n = _coconut_match_set_name_n  #60 (line in Coconut source)

                return _coconut_tail_call_of(_root)(k, n, 1 << -(-n.bit_length() // k))  #60 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def integerRoot', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




@_coconut_tco  #63 (line in Coconut source)
def exactRoot(k: int, n: int) -> Maybe[int]:  #63 (line in Coconut source)
    """
    exactRoot :: (Integral a, Integral b) => b -> a -> Maybe a
    -- the k'th root of n, if it's an int
    """  #67 (line in Coconut source)
    if k < 1 or n < 0 and k % 2 == 0:  #68 (line in Coconut source)
        return nothing  #69 (line in Coconut source)
    root = integerRoot(k, n)  #70 (line in Coconut source)
    if root**k == n:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Just)(root)  #71 (line in Coconut source)
    return nothing  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exactRoot)  #63 (line in Coconut source)


def isKthPower(k: int, n: int) -> bool:  #74 (line in Coconut source)
    """
    isKthPower :: (Integral a, Integral b) => b -> a -> Bool
    """  #77 (line in Coconut source)
    return (isinstance)(exactRoot(k, n), Just)  #78 (line in Coconut source)


#: integerCubeRoot :: Integral a => a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isKthPower)  #74 (line in Coconut source)


integerCubeRoot: _coconut.typing.Callable[[int], int] = _coconut_partial(integerRoot, 3)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

#: exactCubeRoot :: Integral a => a -> Maybe a
exactCubeRoot: _coconut.typing.Callable[[int], Maybe[int]] = _coconut_partial(exactRoot, 3)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: isCube :: Integral a => a -> Bool
isCube: _coconut.typing.Callable[[int], bool] = _coconut_partial(isKthPower, 3)  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

#: integerFourthRoot :: Integral a => a -> a
integerFourthRoot: _coconut.typing.Callable[[int], int] = _coconut_partial(integerRoot, 4)  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: exactFourthRoot :: Integral a => a -> Maybe a
exactFourthRoot: _coconut.typing.Callable[[int], Maybe[int]] = _coconut_partial(exactRoot, 4)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

#: isFourthPower :: Integral a => a -> Bool
isFourthPower: _coconut.typing.Callable[[int], bool] = _coconut_partial(isKthPower, 4)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def highestPower(n: int) -> (_coconut.typing.Tuple[int, int]):  #100 (line in Coconut source)
    """
    highestPower :: Integral a => a -> (a, Word)
    -- (b, k) with b ** k == n, for the largest possible k (which is 3 for 0, 1, and -1, as in
    --  Haskell, since any power would do)
    """  #105 (line in Coconut source)
    if abs(n) < 2:  #106 (line in Coconut source)
        return n, 3  #107 (line in Coconut source)
    return _coconut_tail_call_of(_highest)(n, 1, 3 if n < 0 else 2)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(highestPower)  #100 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _highest(n: int, power: int, k: int) -> (_coconut.typing.Tuple[int, int]):  #111 (line in Coconut source)
    """The highest power, trying roots from the k'th on; a k that isn't prime never has one left."""  #112 (line in Coconut source)
    while True:  #111 (line in Coconut source)
        if 1 << k > abs(n):  #113 (line in Coconut source)
            return n, power  #114 (line in Coconut source)
        root = integerRoot(k, n)  #115 (line in Coconut source)
        if root**k == n:  #116 (line in Coconut source)
            try:  #116 (line in Coconut source)
                _coconut_tre_check_0 = _highest is _coconut_recursive_func_1  #116 (line in Coconut source)
            except _coconut.NameError:  #116 (line in Coconut source)
                _coconut_tre_check_0 = False  #116 (line in Coconut source)
            if _coconut_tre_check_0:  #116 (line in Coconut source)
                (n, power, k,) = (root, power * k, k,)  #116 (line in Coconut source)
                continue  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                return _coconut_tail_call_of(_highest)(root, power * k, k)  #116 (line in Coconut source)
        try:  #116 (line in Coconut source)
            _coconut_tre_check_0 = _highest is _coconut_recursive_func_1  #116 (line in Coconut source)
        except _coconut.NameError:  #116 (line in Coconut source)
            _coconut_tre_check_0 = False  #116 (line in Coconut source)
        if _coconut_tre_check_0:  #116 (line in Coconut source)
            (n, power, k,) = (n, power, k + 1,)  #116 (line in Coconut source)
            continue  #116 (line in Coconut source)
        else:  #116 (line in Coconut source)
            return _coconut_tail_call_of(_highest)(n, power, k + 1)  #116 (line in Coconut source)
        return None  #111 (line in Coconut source)


_coconut_recursive_func_1 = _highest  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_highest)  #111 (line in Coconut source)


def isPerfectPower(n: int) -> bool:  #119 (line in Coconut source)
    """
    isPerfectPower :: Integral a => a -> Bool
    -- whether n is some int to a power of at least 2
    """  #123 (line in Coconut source)
    return highestPower(n)[1] > 1  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPerfectPower)  #119 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "integerCubeRoot",  #128 (line in Coconut source)
    "exactCubeRoot",  #129 (line in Coconut source)
    "isCube",  #130 (line in Coconut source)
    "integerFourthRoot",  #131 (line in Coconut source)
    "exactFourthRoot",  #132 (line in Coconut source)
    "isFourthPower",  #133 (line in Coconut source)
    "integerSquareRoot",  #134 (line in Coconut source)
    "isSquare",  #135 (line in Coconut source)
    "exactSquareRoot",  #136 (line in Coconut source)
    "integerRoot",  #137 (line in Coconut source)
    "exactRoot",  #138 (line in Coconut source)
    "isKthPower",  #139 (line in Coconut source)
    "highestPower",  #140 (line in Coconut source)
    "isPerfectPower"]  #141 (line in Coconut source)
