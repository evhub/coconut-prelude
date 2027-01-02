#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa72bcafa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_massiv.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Data.Massiv. CASES has the examples of the massiv package's documentation.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import contextlib  #5 (line in Coconut source)
import io  #6 (line in Coconut source)
import math  #7 (line in Coconut source)
import threading  #8 (line in Coconut source)
import time  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

import pytest  #12 (line in Coconut source)

import prelude.Data.Massiv.Array as A  #14 (line in Coconut source)
import prelude.Data.Massiv.Vector as V  #15 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import print  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.show import show  #19 (line in Coconut source)
from prelude.base.types import compare  #20 (line in Coconut source)
from prelude.base.types import EQ  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import LT  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U2b_U21  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U2d_U21  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U2a_U21  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U2e_U2a  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U2a_U2e  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U2e_U5e  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U2e_U2b_U2e  #21 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U3e_U3c_U21  #30 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U3e_U3c  #30 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U3e_U3c_U21  #30 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U2e_U21  #30 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U2f_U21  #36 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U2f_U2e  #36 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U2e_U2f  #36 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U3e  #37 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U21_U3f_U3e  #37 (line in Coconut source)
from prelude.Data.Massiv.Array import _coconut_op_U3c_U21_U3e  #37 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import fromFunction  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import fromFunctionMidpoint  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import integralApprox  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import midpointRule  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import simpsonsRule  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import simpsonsStencil  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import trapezoidRule  #38 (line in Coconut source)
from prelude.Data.Massiv.Array.Numeric.Integral import trapezoidStencil  #38 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #48 (line in Coconut source)
from prelude.Data.IORef import newIORef  #48 (line in Coconut source)
from prelude.Data.IORef import readIORef  #48 (line in Coconut source)
from prelude.Data.Monoid import Product  #49 (line in Coconut source)
from prelude.System.Random import mkStdGen  #50 (line in Coconut source)
from prelude.System.Random import random  #50 (line in Coconut source)
from prelude.System.Random import split  #50 (line in Coconut source)
from prelude.tests.helpers import raised  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def counted(sz: T.Any, start: T.Any) -> A.Array[T.Any, T.Any]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(A.computeAs)(A.P, A.iterateN(sz, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), start))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted)  #54 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def named(name: str, columns: int) -> A.Array[T.Any, T.Any]:  #58 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((name, i, j)) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #59 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #59 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #59 (line in Coconut source)
                i = _coconut.unmatched  #59 (line in Coconut source)
                j = _coconut.unmatched  #59 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #59 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_0[1]  #59 (line in Coconut source)
            if _coconut_match_kwargs:  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            i = _coconut_match_set_name_i  #59 (line in Coconut source)
            j = _coconut_match_set_name_j  #59 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #59 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
            return (name, i, j)  #59 (line in Coconut source)

    return _coconut_tail_call_of(A.makeArrayR)(A.U, A.Seq(), (2, columns), ((lambda _coconut_lambda_arg_0: ([((name, i, j)) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #58 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def maybe_(x: T.Any) -> T.Any:  #62 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(x, nothing)  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_)  #62 (line in Coconut source)


def just(x: T.Any) -> T.Any:  #63 (line in Coconut source)
    return maybe_(x).x  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def divided(stop: int, i: int) -> T.Any:  #66 (line in Coconut source)
    if i == 0:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Zero denominator")  #67 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #67 (line in Coconut source)
        Just((100 // i, i + 1)) if i < stop else nothing)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divided)  #66 (line in Coconut source)


def printed(xs: _coconut.typing.Iterable[T.Any]) -> str:  #72 (line in Coconut source)
    return "\n".join(map(show, xs))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printed)  #72 (line in Coconut source)


TEN: T.Any = A.makeArrayR(A.U, A.Seq(), 6, (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
UP: T.Any = A.rangeInclusive(A.Seq(), 0, 10)  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
DOWN: T.Any = A.rangeInclusive(A.Seq(), 20, 30)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
TWENTY: T.Any = A.range(A.Seq(), 20, 25)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(i + j * k) for [i, j, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #79 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #79 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #79 (line in Coconut source)
            _coconut_match_set_name_k = _coconut.unmatched  #79 (line in Coconut source)
            i = _coconut.unmatched  #79 (line in Coconut source)
            j = _coconut.unmatched  #79 (line in Coconut source)
            k = _coconut.unmatched  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #79 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_1[0]  #79 (line in Coconut source)
        _coconut_match_set_name_j = _coconut_match_temp_1[1]  #79 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_match_temp_1[2]  #79 (line in Coconut source)
        if _coconut_match_kwargs:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
        i = _coconut_match_set_name_i  #79 (line in Coconut source)
        j = _coconut_match_set_name_j  #79 (line in Coconut source)
        k = _coconut_match_set_name_k  #79 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #79 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
        return i + j * k  #79 (line in Coconut source)

CUBE: T.Any = A.makeArrayR(A.P, A.Seq(), (4, 5, 6), ((lambda _coconut_lambda_arg_0: ([(i + j * k) for [i, j, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
SIX: T.Any = counted((2, 3), 0)  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
NINE: T.Any = counted((9, 9), 9)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
INDICES: T.Any = A.makeArrayR(A.U, A.Seq(), (3, 2, 4), ident)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
FROM_ELEVEN: T.Any = A.resize_((3, 2, 4), A.rangeInclusive(A.Seq(), 11, 34))  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
LINEAR: T.Any = A.makeArrayLinearR(A.U, A.Seq(), (2, 3, 4), ident)  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
BOX: T.Any = A.makeArrayR(A.U, A.Seq(), (3, 4, 5), ident)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((i * 100, j * 100, k * 100)) for [i, j, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #87 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #86 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #86 (line in Coconut source)
            _coconut_match_set_name_k = _coconut.unmatched  #86 (line in Coconut source)
            i = _coconut.unmatched  #87 (line in Coconut source)
            j = _coconut.unmatched  #87 (line in Coconut source)
            k = _coconut.unmatched  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3)):  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_2[0]  #86 (line in Coconut source)
        _coconut_match_set_name_j = _coconut_match_temp_2[1]  #86 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_match_temp_2[2]  #86 (line in Coconut source)
        if _coconut_match_kwargs:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
        i = _coconut_match_set_name_i  #86 (line in Coconut source)
        j = _coconut_match_set_name_j  #86 (line in Coconut source)
        k = _coconut_match_set_name_k  #86 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #86 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
        return (i * 100, j * 100, k * 100)  #87 (line in Coconut source)

HUNDREDS: T.Any = A.makeArrayR(  #86 (line in Coconut source)
    A.U, A.Seq(), (3, 4, 5), ((lambda _coconut_lambda_arg_0: ([((i * 100, j * 100, k * 100)) for [i, j, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
LONG: T.Any = A.rangeInclusive(A.Seq(), 0, 10000000000000)  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
DIGITS: T.Any = A.range(A.Seq(), 0, 10)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
NUMBERS: T.Any = V.sfromList([10, 3, 70, 5])  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
FEW: T.Any = V.sfromList([10, 5, 70, 3])  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
PASCAL: T.Any = A.makeStencil(  #93 (line in Coconut source)
    (2, 2), (1, 1), lambda get: get((0, 0)) if get((0, 0)) else get((-1, -1)) + get((-1, 0)))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


def _coconut_lambda_builder_0():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(i * i + j * j == k * k) for [i, j, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #110 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #110 (line in Coconut source)
                j = _coconut.unmatched  #110 (line in Coconut source)
                k = _coconut.unmatched  #110 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 3)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_3[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_3[1]  #98 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_3[2]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j, k))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            k = _coconut_match_set_name_k  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return i * i + j * j == k * k  #110 (line in Coconut source)

    return _coconut_lambda_3  #98 (line in Coconut source)
def _coconut_lambda_builder_1():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(i + j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_4[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_4[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return i + j  #98 (line in Coconut source)

    return _coconut_lambda_4  #98 (line in Coconut source)
def _coconut_lambda_builder_2():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(i - j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #231 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_5[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_5[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return i - j  #231 (line in Coconut source)

    return _coconut_lambda_5  #98 (line in Coconut source)
def _coconut_lambda_builder_3():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(i + j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_6[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_6[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return i + j  #98 (line in Coconut source)

    return _coconut_lambda_6  #98 (line in Coconut source)
def _coconut_lambda_builder_4():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(i + j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_7[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_7[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return i + j  #98 (line in Coconut source)

    return _coconut_lambda_7  #98 (line in Coconut source)
def _coconut_lambda_builder_5():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_8 = (lambda scale, _coconut_lambda_arg_1: ([(scale(i) + scale(j)) for [i, j] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('2 scale, _coconut_match_arg_1')  #98 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_scale = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                scale = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scale" not in _coconut_match_kwargs)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_scale = _coconut_match_args[0]  #98 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[1]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_8[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_8[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            scale = _coconut_match_set_name_scale  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (scale, (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return scale(i) + scale(j)  #98 (line in Coconut source)

    return _coconut_lambda_8  #98 (line in Coconut source)
def _coconut_lambda_builder_6():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_9 = (lambda scale, _coconut_lambda_arg_1: ([(scale(i) + scale(j)) for [i, j] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('2 scale, _coconut_match_arg_1')  #98 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_scale = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                scale = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scale" not in _coconut_match_kwargs)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_scale = _coconut_match_args[0]  #98 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[1]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_9[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_9[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            scale = _coconut_match_set_name_scale  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (scale, (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return scale(i) + scale(j)  #98 (line in Coconut source)

    return _coconut_lambda_9  #98 (line in Coconut source)
def _coconut_lambda_builder_7():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([((j, j, i)) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #612 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #612 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_10[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_10[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return (j, j, i)  #612 (line in Coconut source)

    return _coconut_lambda_10  #98 (line in Coconut source)
def _coconut_lambda_builder_8():  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([(i if i == j else 0) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #831 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #98 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                j = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #831 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #98 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_11[0]  #98 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_11[1]  #98 (line in Coconut source)
            if _coconut_match_kwargs:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            i = _coconut_match_set_name_i  #98 (line in Coconut source)
            j = _coconut_match_set_name_j  #98 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            return i if i == j else 0  #831 (line in Coconut source)

    return _coconut_lambda_11  #98 (line in Coconut source)
CASES: T.List[(_coconut.typing.Tuple[_coconut.typing.Callable[[], str], str])] = [  #98 (line in Coconut source)
    (lambda: show(A.makeArrayR(A.U, A.Par, (2, 3, 4), ((lambda _coconut_lambda_arg_0: ([(i * i + j * j == k * k) for [i, j, k] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0()))), """
Array U Par (Sz (2 :> 3 :. 4))
  [ [ [ True, False, False, False ]
    , [ False, True, False, False ]
    , [ False, False, True, False ]
    ]
  , [ [ False, True, False, False ]
    , [ False, False, False, False ]
    , [ False, False, False, False ]
    ]
  ]
"""),  #110 (line in Coconut source)
    (lambda: show(A.iterateN((2, 10), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 10)), """
Array DL Seq (Sz (2 :. 10))
  [ [ 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 ]
  , [ 21, 22, 23, 24, 25, 26, 27, 28, 29, 30 ]
  ]
"""),  #116 (line in Coconut source)
    (lambda: show(A.unfoldrS_(10, lambda x: (x, x + 1), 10)), """
Array DL Seq (Sz1 10)
  [ 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 ]
"""),  #120 (line in Coconut source)
    (lambda: show(A.randomArray(mkStdGen(217), split, _coconut_partial(random, float), A.ParN(2), (2, 3))), """
Array DL (ParN 2) (Sz (2 :. 3))
  [ [ 0.2616843941380331, 0.600959468331641, 0.4382415961606372 ]
  , [ 0.27812817813217605, 0.2993277194932741, 0.2774105268603957 ]
  ]
"""),  #126 (line in Coconut source)
    (lambda: show(A.rangeInclusive(A.Seq(), 4, 10)), """
Array D Seq (Sz1 7)
  [ 4, 5, 6, 7, 8, 9, 10 ]
"""),  #130 (line in Coconut source)
    (lambda: show(A.range(A.Seq(), 4, 10)), """
Array D Seq (Sz1 6)
  [ 4, 5, 6, 7, 8, 9 ]
"""),  #134 (line in Coconut source)
    (lambda: show(A.range(A.Seq(), 1, 6)), """
Array D Seq (Sz1 5)
  [ 1, 2, 3, 4, 5 ]
"""),  #138 (line in Coconut source)
    (lambda: show(A.range(A.Seq(), (-1, -1), (2, 2))), """
Array D Seq (Sz (3 :. 3))
  [ [ (-1,-1), (-1,0), (-1,1) ]
  , [ (0,-1), (0,0), (0,1) ]
  , [ (1,-1), (1,0), (1,1) ]
  ]
"""),  #145 (line in Coconut source)
    (lambda: show(just(A.rangeStepM(A.Seq(), 1, 2, 8))), """
Array D Seq (Sz1 4)
  [ 1, 3, 5, 7 ]
"""),  #149 (line in Coconut source)
    (lambda: show(A.rangeStep_(A.Seq(), 1, 2, 6)), """
Array D Seq (Sz1 3)
  [ 1, 3, 5 ]
"""),  #153 (line in Coconut source)
    (lambda: show(A.enumFromN(A.Seq(), 5.0, 3)), """
Array D Seq (Sz1 3)
  [ 5.0, 6.0, 7.0 ]
"""),  #157 (line in Coconut source)
    (lambda: show(A.enumFromStepN(A.Seq(), 1, 0.1, 5)), """
Array D Seq (Sz1 5)
  [ 1.0, 1.1, 1.2, 1.3, 1.4 ]
"""),  #161 (line in Coconut source)
    (lambda: show(A.expandWithin(1, 5, lambda e, j: (j + 1) * 100 + e, TEN)), """
Array D Seq (Sz (6 :. 5))
  [ [ 110, 210, 310, 410, 510 ]
  , [ 111, 211, 311, 411, 511 ]
  , [ 112, 212, 312, 412, 512 ]
  , [ 113, 213, 313, 413, 513 ]
  , [ 114, 214, 314, 414, 514 ]
  , [ 115, 215, 315, 415, 515 ]
  ]
"""),  #171 (line in Coconut source)
    (lambda: show(A.expandWithin(2, 5, lambda e, j: (j + 1) * 100 + e, TEN)), """
Array D Seq (Sz (5 :. 6))
  [ [ 110, 111, 112, 113, 114, 115 ]
  , [ 210, 211, 212, 213, 214, 215 ]
  , [ 310, 311, 312, 313, 314, 315 ]
  , [ 410, 411, 412, 413, 414, 415 ]
  , [ 510, 511, 512, 513, 514, 515 ]
  ]
"""),  #180 (line in Coconut source)
    (lambda: show(A.foldlWithin(1, lambda acc, x: [x, *acc], T.cast(T.Any, []), A.makeArrayLinearR(A.U, A.Seq(), (2, 5), ident))), """
Array D Seq (Sz1 2)
  [ [4,3,2,1,0], [9,8,7,6,5] ]
"""),  #184 (line in Coconut source)
    (lambda: show(A.foldlWithin(2, lambda acc, x: [x, *acc], T.cast(T.Any, []), A.makeArrayLinearR(A.U, A.Seq(), (2, 5), ident))), """
Array D Seq (Sz1 5)
  [ [5,0], [6,1], [7,2], [8,3], [9,4] ]
"""),  #188 (line in Coconut source)
    (lambda: show(A.foldOuterSlice(lambda row: Product(A.sum(row)), counted((2, 3), 10)).getProduct), """
1620
"""),  #191 (line in Coconut source)
    (lambda: show(A.foldInnerSlice(lambda column: Product(A.sum(column)), counted((2, 3), 10)).getProduct), """
19575
"""),  #194 (line in Coconut source)
    (lambda: show(unIO(A.createArrayS_(2, lambda marr: (seqM)(A.write(marr, 0, 10), A.write(marr, 1, 12)), A.P))), """
Array P Seq (Sz1 2)
  [ 10, 12 ]
"""),  #198 (line in Coconut source)
    (lambda: show((_coconut_op_U21_U2b_U21)(UP, DOWN)), """
Array D Seq (Sz1 11)
  [ 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40 ]
"""),  #202 (line in Coconut source)
    (lambda: show((_coconut_op_U21_U2d_U21)(UP, DOWN)), """
Array D Seq (Sz1 11)
  [ -20, -20, -20, -20, -20, -20, -20, -20, -20, -20, -20 ]
"""),  #206 (line in Coconut source)
    (lambda: show((_coconut_op_U21_U2a_U21)(UP, DOWN)), """
Array D Seq (Sz1 11)
  [ 0, 21, 44, 69, 96, 125, 156, 189, 224, 261, 300 ]
"""),  #210 (line in Coconut source)
    (lambda: show((_coconut_op_U2e_U2a)(TWENTY, 10)), """
Array D Seq (Sz1 5)
  [ 200, 210, 220, 230, 240 ]
"""),  #214 (line in Coconut source)
    (lambda: show((_coconut_op_U2a_U2e)(10, TWENTY)), """
Array D Seq (Sz1 5)
  [ 200, 210, 220, 230, 240 ]
"""),  #218 (line in Coconut source)
    (lambda: show((_coconut_op_U2e_U5e)(TWENTY, 3)), """
Array D Seq (Sz1 5)
  [ 8000, 9261, 10648, 12167, 13824 ]
"""),  #222 (line in Coconut source)
    (lambda: show((_coconut_op_U21_U3e_U3c_U21)(A.makeArrayR(A.P, A.Seq(), (5, 6), ((lambda _coconut_lambda_arg_0: ([(i + j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1())), A.makeArrayR(A.P, A.Seq(), (6, 5), ((lambda _coconut_lambda_arg_0: ([(i - j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2())))), """
Array P Seq (Sz (5 :. 5))
  [ [ 55, 40, 25, 10, -5 ]
  , [ 70, 49, 28, 7, -14 ]
  , [ 85, 58, 31, 4, -23 ]
  , [ 100, 67, 34, 1, -32 ]
  , [ 115, 76, 37, -2, -41 ]
  ]
"""),  #231 (line in Coconut source)
    (lambda: show(A.identityMatrix(5)), """
Array DL Seq (Sz (5 :. 5))
  [ [ 1, 0, 0, 0, 0 ]
  , [ 0, 1, 0, 0, 0 ]
  , [ 0, 0, 1, 0, 0 ]
  , [ 0, 0, 0, 1, 0 ]
  , [ 0, 0, 0, 0, 1 ]
  ]
"""),  #240 (line in Coconut source)
    (lambda: show(A.lowerTriangular(A.Seq(), 5, ((lambda _coconut_lambda_arg_0: ([(i + j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3()))), """
Array DL Seq (Sz (5 :. 5))
  [ [ 0, 0, 0, 0, 0 ]
  , [ 1, 2, 0, 0, 0 ]
  , [ 2, 3, 4, 0, 0 ]
  , [ 3, 4, 5, 6, 0 ]
  , [ 4, 5, 6, 7, 8 ]
  ]
"""),  #249 (line in Coconut source)
    (lambda: show(A.upperTriangular(A.Par, 5, ((lambda _coconut_lambda_arg_0: ([(i + j) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_4()))), """
Array DL Par (Sz (5 :. 5))
  [ [ 0, 1, 2, 3, 4 ]
  , [ 0, 2, 3, 4, 5 ]
  , [ 0, 0, 4, 5, 6 ]
  , [ 0, 0, 0, 6, 7 ]
  , [ 0, 0, 0, 0, 8 ]
  ]
"""),  #258 (line in Coconut source)
    (lambda: show(A.sumArrays_([], dimensions=3)), """
Array P Seq (Sz (0 :> 0 :. 0))
  [  ]
"""),  #262 (line in Coconut source)
    (lambda: show(A.sumArrays_(A.outerSlices(CUBE))), """
Array P Seq (Sz (5 :. 6))
  [ [ 6, 6, 6, 6, 6, 6 ]
  , [ 6, 10, 14, 18, 22, 26 ]
  , [ 6, 14, 22, 30, 38, 46 ]
  , [ 6, 18, 30, 42, 54, 66 ]
  , [ 6, 22, 38, 54, 70, 86 ]
  ]
"""),  #271 (line in Coconut source)
    (lambda: show(A.sumArrays_(A.innerSlices(CUBE))), """
Array D Seq (Sz (4 :. 5))
  [ [ 0, 15, 30, 45, 60 ]
  , [ 6, 21, 36, 51, 66 ]
  , [ 12, 27, 42, 57, 72 ]
  , [ 18, 33, 48, 63, 78 ]
  ]
"""),  #279 (line in Coconut source)
    (lambda: show(A.productArrays_(A.outerSlices(CUBE))), """
Array P Seq (Sz (5 :. 6))
  [ [ 0, 0, 0, 0, 0, 0 ]
  , [ 0, 24, 120, 360, 840, 1680 ]
  , [ 0, 120, 840, 3024, 7920, 17160 ]
  , [ 0, 360, 3024, 11880, 32760, 73440 ]
  , [ 0, 840, 7920, 32760, 93024, 212520 ]
  ]
"""),  #288 (line in Coconut source)
    (lambda: show(A.productArrays_(A.innerSlices(CUBE))), """
Array D Seq (Sz (4 :. 5))
  [ [ 0, 0, 0, 0, 0 ]
  , [ 1, 720, 10395, 58240, 208845 ]
  , [ 64, 5040, 46080, 209440, 665280 ]
  , [ 729, 20160, 135135, 524880, 1514205 ]
  ]
"""),  #296 (line in Coconut source)
    (lambda: show(A.iterateUntil(lambda _, _a, new: new[7, 7] != 0, lambda _, arr: A.mapStencil(A.Fill(0), PASCAL, arr), A.computeAs(A.P, A.makeLoadArrayS((8, 8), 0, lambda write: write((0, 0), 1))))), """
Array P Seq (Sz (8 :. 8))
  [ [ 1, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 1, 1, 0, 0, 0, 0, 0, 0 ]
  , [ 1, 2, 1, 0, 0, 0, 0, 0 ]
  , [ 1, 3, 3, 1, 0, 0, 0, 0 ]
  , [ 1, 4, 6, 4, 1, 0, 0, 0 ]
  , [ 1, 5, 10, 10, 5, 1, 0, 0 ]
  , [ 1, 6, 15, 20, 15, 6, 1, 0 ]
  , [ 1, 7, 21, 35, 35, 21, 7, 1 ]
  ]
"""),  #308 (line in Coconut source)
    (lambda: show(maybe_(A.fromListsM(A.Seq(), [[1, 2, 3], [4, 5, 6]]))), """
Just (Array B Seq (Sz (2 :. 3))
  [ [ 1, 2, 3 ]
  , [ 4, 5, 6 ]
  ]
)
"""),  #315 (line in Coconut source)
    (lambda: show(maybe_(A.fromListsM(A.Par, [[[1, 2, 3],], [[4, 5, 6],]], 3))), """
Just (Array B Par (Sz (2 :> 1 :. 3))
  [ [ [ 1, 2, 3 ]
    ]
  , [ [ 4, 5, 6 ]
    ]
  ]
)
"""),  #324 (line in Coconut source)
    (lambda: show(maybe_(A.fromListsM(A.Seq(), [[[1, 2, 3],], [[4, 5],]]))), """
Just (Array B Seq (Sz (2 :. 1))
  [ [ [1,2,3] ]
  , [ [4,5] ]
  ]
)
"""),  #331 (line in Coconut source)
    (lambda: show(maybe_(A.fromListsM(A.Seq(), [[[1, 2, 3],], [[4, 5],]], 3))), """
Nothing
"""),  #334 (line in Coconut source)
    (lambda: show(A.toList(A.makeArrayR(A.U, A.Seq(), (2, 3), ident))), """
[(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)]
"""),  #337 (line in Coconut source)
    (lambda: show(A.toLists2(A.makeArrayR(A.U, A.Seq(), (2, 3), ident))), """
[[(0,0),(0,1),(0,2)],[(1,0),(1,1),(1,2)]]
"""),  #340 (line in Coconut source)
    (lambda: show(A.toLists2(A.makeArrayR(A.U, A.Seq(), (2, 1, 3), ident))), """
[[(0,0,0),(0,0,1),(0,0,2)],[(1,0,0),(1,0,1),(1,0,2)]]
"""),  #343 (line in Coconut source)
    (lambda: show(A.applyStencil(A.noPadding, A.idStencil(), SIX)), """
Array DW Seq (Sz (2 :. 3))
  [ [ 1, 2, 3 ]
  , [ 4, 5, 6 ]
  ]
"""),  #349 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding((1, 2), (3, 4), A.Fill(0)), A.idStencil(), SIX)), """
Array DW Seq (Sz (6 :. 9))
  [ [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 0, 0, 1, 2, 3, 0, 0, 0, 0 ]
  , [ 0, 0, 4, 5, 6, 0, 0, 0, 0 ]
  , [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  ]
"""),  #359 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding((2, 3), (2, 3), A.Wrap()), A.idStencil(), SIX)), """
Array DW Seq (Sz (6 :. 9))
  [ [ 1, 2, 3, 1, 2, 3, 1, 2, 3 ]
  , [ 4, 5, 6, 4, 5, 6, 4, 5, 6 ]
  , [ 1, 2, 3, 1, 2, 3, 1, 2, 3 ]
  , [ 4, 5, 6, 4, 5, 6, 4, 5, 6 ]
  , [ 1, 2, 3, 1, 2, 3, 1, 2, 3 ]
  , [ 4, 5, 6, 4, 5, 6, 4, 5, 6 ]
  ]
"""),  #369 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding((2, 3), (2, 3), A.Edge()), A.idStencil(), SIX)), """
Array DW Seq (Sz (6 :. 9))
  [ [ 1, 1, 1, 1, 2, 3, 3, 3, 3 ]
  , [ 1, 1, 1, 1, 2, 3, 3, 3, 3 ]
  , [ 1, 1, 1, 1, 2, 3, 3, 3, 3 ]
  , [ 4, 4, 4, 4, 5, 6, 6, 6, 6 ]
  , [ 4, 4, 4, 4, 5, 6, 6, 6, 6 ]
  , [ 4, 4, 4, 4, 5, 6, 6, 6, 6 ]
  ]
"""),  #379 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding((2, 3), (2, 3), A.Reflect()), A.idStencil(), SIX)), """
Array DW Seq (Sz (6 :. 9))
  [ [ 6, 5, 4, 4, 5, 6, 6, 5, 4 ]
  , [ 3, 2, 1, 1, 2, 3, 3, 2, 1 ]
  , [ 3, 2, 1, 1, 2, 3, 3, 2, 1 ]
  , [ 6, 5, 4, 4, 5, 6, 6, 5, 4 ]
  , [ 6, 5, 4, 4, 5, 6, 6, 5, 4 ]
  , [ 3, 2, 1, 1, 2, 3, 3, 2, 1 ]
  ]
"""),  #389 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding((2, 3), (2, 3), A.Continue()), A.idStencil(), SIX)), """
Array DW Seq (Sz (6 :. 9))
  [ [ 1, 3, 2, 1, 2, 3, 2, 1, 3 ]
  , [ 4, 6, 5, 4, 5, 6, 5, 4, 6 ]
  , [ 1, 3, 2, 1, 2, 3, 2, 1, 3 ]
  , [ 4, 6, 5, 4, 5, 6, 5, 4, 6 ]
  , [ 1, 3, 2, 1, 2, 3, 2, 1, 3 ]
  , [ 4, 6, 5, 4, 5, 6, 5, 4, 6 ]
  ]
"""),  #399 (line in Coconut source)
    (lambda: show(A.applyStencil(A.noPadding, A.foldlStencil(lambda acc, x: [x, *acc], T.cast(T.Any, []), (3, 2)), counted((3, 4), 10))), """
Array DW Seq (Sz (1 :. 3))
  [ [ [20,19,16,15,12,11], [21,20,17,16,13,12], [22,21,18,17,14,13] ]
  ]
"""),  #404 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding((1, 0), 0, A.Fill(10)), A.foldlStencil(lambda acc, x: [x, *acc], T.cast(T.Any, []), (3, 2)), counted((3, 4), 10))), """
Array DW Seq (Sz (2 :. 3))
  [ [ [16,15,12,11,10,10], [17,16,13,12,10,10], [18,17,14,13,10,10] ]
  , [ [20,19,16,15,12,11], [21,20,17,16,13,12], [22,21,18,17,14,13] ]
  ]
"""),  #410 (line in Coconut source)
    (lambda: show(A.applyStencil(A.noPadding, A.foldrStencil(lambda x, acc: [x, *acc], T.cast(T.Any, []), (2, 3)), counted((3, 4), 10))), """
Array DW Seq (Sz (2 :. 2))
  [ [ [11,12,13,15,16,17], [12,13,14,16,17,18] ]
  , [ [15,16,17,19,20,21], [16,17,18,20,21,22] ]
  ]
"""),  #416 (line in Coconut source)
    (lambda: show(A.computeWithStrideAs(A.P, 3, A.mapStencil(A.Edge(), A.maxStencil((3, 3)), NINE))), """
Array P Seq (Sz (3 :. 3))
  [ [ 30, 33, 36 ]
  , [ 57, 60, 63 ]
  , [ 84, 87, 90 ]
  ]
"""),  #423 (line in Coconut source)
    (lambda: show(A.computeWithStrideAs(A.P, 3, A.mapStencil(A.Edge(), A.minStencil((3, 3)), NINE))), """
Array P Seq (Sz (3 :. 3))
  [ [ 10, 13, 16 ]
  , [ 37, 40, 43 ]
  , [ 64, 67, 70 ]
  ]
"""),  #430 (line in Coconut source)
    (lambda: show(A.applyStencil(A.noPadding, A.sumStencil((1, 2)), A.computeAs(A.P, A.iterateN((2, 5), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1)))), """
Array DW Seq (Sz (2 :. 4))
  [ [ 6, 12, 24, 48 ]
  , [ 192, 384, 768, 1536 ]
  ]
"""),  #436 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding(0, (2, 2), A.Fill(0)), A.productStencil((2, 2)), counted((2, 2), 0))), """
Array DW Seq (Sz (3 :. 3))
  [ [ 24, 0, 0 ]
  , [ 0, 0, 0 ]
  , [ 0, 0, 0 ]
  ]
"""),  #443 (line in Coconut source)
    (lambda: show(A.applyStencil(A.Padding(0, (2, 2), A.Reflect()), A.productStencil((2, 2)), counted((2, 2), 0))), """
Array DW Seq (Sz (3 :. 3))
  [ [ 24, 64, 24 ]
  , [ 144, 256, 144 ]
  , [ 24, 64, 24 ]
  ]
"""),  #450 (line in Coconut source)
    (lambda: show(A.applyStencil(A.noPadding, A.avgStencil((2, 3)), counted((3, 4), 10.0))), """
Array DW Seq (Sz (2 :. 2))
  [ [ 14.0, 15.0 ]
  , [ 18.0, 19.0 ]
  ]
"""),  #456 (line in Coconut source)
    (lambda: show(fromFunction(A.Seq(), (((lambda scale, _coconut_lambda_arg_1: ([(scale(i) + scale(j)) for [i, j] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_5())), -2, 1, (4, 4), 2)), """
Array D Seq (Sz (9 :. 9))
  [ [ -4.0, -3.5, -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0 ]
  , [ -3.5, -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5 ]
  , [ -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0 ]
  , [ -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5 ]
  , [ -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0 ]
  , [ -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5 ]
  , [ -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0 ]
  , [ -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5 ]
  , [ 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0 ]
  ]
"""),  #469 (line in Coconut source)
    (lambda: show(fromFunctionMidpoint(A.Seq(), (((lambda scale, _coconut_lambda_arg_1: ([(scale(i) + scale(j)) for [i, j] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_6())), -2, 1, (4, 4), 2)), """
Array D Seq (Sz (8 :. 8))
  [ [ -3.5, -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0 ]
  , [ -3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5 ]
  , [ -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0 ]
  , [ -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5 ]
  , [ -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0 ]
  , [ -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5 ]
  , [ -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0 ]
  , [ 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5 ]
  ]
"""),  #481 (line in Coconut source)
    (lambda: show(A.tally(A.computeAs(A.P, A.fromList(A.Seq(), [2, 4, 3, 2, 4, 5, 2, 1])))), """
Array DS Seq (Sz1 5)
  [ (1,1), (2,3), (3,1), (4,2), (5,1) ]
"""),  #485 (line in Coconut source)
    (lambda: show((_coconut_op_U21_U3e)(INDICES, 2)), """
Array U Seq (Sz (2 :. 4))
  [ [ (2,0,0), (2,0,1), (2,0,2), (2,0,3) ]
  , [ (2,1,0), (2,1,1), (2,1,2), (2,1,3) ]
  ]
"""),  #491 (line in Coconut source)
    (lambda: show(((_coconut_op_U21_U3e)((_coconut_op_U21_U3e)(INDICES, 2), 0))[3]), """
(2,0,3)
"""),  #494 (line in Coconut source)
    (lambda: printed(list(A.outerSlices(A.range(A.Seq(), (0, 0), (3, 2))))), """
Array D Seq (Sz1 2)
  [ (0,0), (0,1) ]
Array D Seq (Sz1 2)
  [ (1,0), (1,1) ]
Array D Seq (Sz1 2)
  [ (2,0), (2,1) ]
"""),  #502 (line in Coconut source)
    (lambda: printed(list(A.innerSlices(A.range(A.Seq(), (0, 0), (3, 2))))), """
Array D Seq (Sz1 3)
  [ (0,0), (1,0), (2,0) ]
Array D Seq (Sz1 3)
  [ (0,1), (1,1), (2,1) ]
"""),  #508 (line in Coconut source)
    (lambda: printed(list(A.withinSlices(2, A.range(A.Seq(), (0, 0, 0), (4, 3, 2))))), """
Array D Seq (Sz (4 :. 2))
  [ [ (0,0,0), (0,0,1) ]
  , [ (1,0,0), (1,0,1) ]
  , [ (2,0,0), (2,0,1) ]
  , [ (3,0,0), (3,0,1) ]
  ]
Array D Seq (Sz (4 :. 2))
  [ [ (0,1,0), (0,1,1) ]
  , [ (1,1,0), (1,1,1) ]
  , [ (2,1,0), (2,1,1) ]
  , [ (3,1,0), (3,1,1) ]
  ]
Array D Seq (Sz (4 :. 2))
  [ [ (0,2,0), (0,2,1) ]
  , [ (1,2,0), (1,2,1) ]
  , [ (2,2,0), (2,2,1) ]
  , [ (3,2,0), (3,2,1) ]
  ]
"""),  #528 (line in Coconut source)
    (lambda: show(just(A.extractM((0, 1), (2, 2), A.resize_((3, 3), A.rangeInclusive(A.Seq(), 1, 9))))), """
Array D Seq (Sz (2 :. 2))
  [ [ 2, 3 ]
  , [ 5, 6 ]
  ]
"""),  #534 (line in Coconut source)
    (lambda: show(A.extract_((0, 1, 1), (3, 1, 2), FROM_ELEVEN)), """
Array D Seq (Sz (3 :> 1 :. 2))
  [ [ [ 16, 17 ]
    ]
  , [ [ 24, 25 ]
    ]
  , [ [ 32, 33 ]
    ]
  ]
"""),  #544 (line in Coconut source)
    (lambda: show(A.extractFromTo_((1, 0, 1), (3, 2, 4), FROM_ELEVEN)), """
Array D Seq (Sz (2 :> 2 :. 3))
  [ [ [ 20, 21, 22 ]
    , [ 24, 25, 26 ]
    ]
  , [ [ 28, 29, 30 ]
    , [ 32, 33, 34 ]
    ]
  ]
"""),  #554 (line in Coconut source)
    (lambda: show(A.transpose(A.makeArrayLinearR(A.D, A.Seq(), (2, 3), ident))), """
Array D Seq (Sz (3 :. 2))
  [ [ 0, 3 ]
  , [ 1, 4 ]
  , [ 2, 5 ]
  ]
"""),  #561 (line in Coconut source)
    (lambda: show(A.transposeInner(LINEAR)), """
Array D Seq (Sz (3 :> 2 :. 4))
  [ [ [ 0, 1, 2, 3 ]
    , [ 12, 13, 14, 15 ]
    ]
  , [ [ 4, 5, 6, 7 ]
    , [ 16, 17, 18, 19 ]
    ]
  , [ [ 8, 9, 10, 11 ]
    , [ 20, 21, 22, 23 ]
    ]
  ]
"""),  #574 (line in Coconut source)
    (lambda: show(A.transposeOuter(LINEAR)), """
Array D Seq (Sz (2 :> 4 :. 3))
  [ [ [ 0, 4, 8 ]
    , [ 1, 5, 9 ]
    , [ 2, 6, 10 ]
    , [ 3, 7, 11 ]
    ]
  , [ [ 12, 16, 20 ]
    , [ 13, 17, 21 ]
    , [ 14, 18, 22 ]
    , [ 15, 19, 23 ]
    ]
  ]
"""),  #588 (line in Coconut source)
    (lambda: show(A.reverse(1, A.makeArrayLinear(A.Seq(), (4, 5), (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))))), """
Array D Seq (Sz (4 :. 5))
  [ [ 14, 13, 12, 11, 10 ]
  , [ 19, 18, 17, 16, 15 ]
  , [ 24, 23, 22, 21, 20 ]
  , [ 29, 28, 27, 26, 25 ]
  ]
"""),  #596 (line in Coconut source)
    (lambda: show(A.reverse(2, A.makeArrayLinear(A.Seq(), (4, 5), (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))))), """
Array D Seq (Sz (4 :. 5))
  [ [ 25, 26, 27, 28, 29 ]
  , [ 20, 21, 22, 23, 24 ]
  , [ 15, 16, 17, 18, 19 ]
  , [ 10, 11, 12, 13, 14 ]
  ]
"""),  #604 (line in Coconut source)
    (lambda: show(A.computeAs(A.U, just(A.backpermuteM((4, 2), (((lambda _coconut_lambda_arg_0: ([((j, j, i)) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_7())), LINEAR)))), """
Array U Seq (Sz (4 :. 2))
  [ [ 0, 16 ]
  , [ 1, 17 ]
  , [ 2, 18 ]
  , [ 3, 19 ]
  ]
"""),  #612 (line in Coconut source)
    (lambda: show(A.append_(1, named("A", 3), named("B", 3))), """
Array DL Seq (Sz (2 :. 6))
  [ [ ("A",0,0), ("A",0,1), ("A",0,2), ("B",0,0), ("B",0,1), ("B",0,2) ]
  , [ ("A",1,0), ("A",1,1), ("A",1,2), ("B",1,0), ("B",1,1), ("B",1,2) ]
  ]
"""),  #618 (line in Coconut source)
    (lambda: show(A.append_(2, named("A", 3), named("B", 3))), """
Array DL Seq (Sz (4 :. 3))
  [ [ ("A",0,0), ("A",0,1), ("A",0,2) ]
  , [ ("A",1,0), ("A",1,1), ("A",1,2) ]
  , [ ("B",0,0), ("B",0,1), ("B",0,2) ]
  , [ ("B",1,0), ("B",1,1), ("B",1,2) ]
  ]
"""),  #626 (line in Coconut source)
    (lambda: show(A.append_(1, named("A", 3), named("C", 4))), """
Array DL Seq (Sz (2 :. 7))
  [ [ ("A",0,0), ("A",0,1), ("A",0,2), ("C",0,0), ("C",0,1), ("C",0,2), ("C",0,3) ]
  , [ ("A",1,0), ("A",1,1), ("A",1,2), ("C",1,0), ("C",1,1), ("C",1,2), ("C",1,3) ]
  ]
"""),  #632 (line in Coconut source)
    (lambda: show(A.stackSlices_(1, [counted((3, 3), 0), counted((3, 3), 9)])), """
Array DL Seq (Sz (3 :> 3 :. 2))
  [ [ [ 1, 10 ]
    , [ 2, 11 ]
    , [ 3, 12 ]
    ]
  , [ [ 4, 13 ]
    , [ 5, 14 ]
    , [ 6, 15 ]
    ]
  , [ [ 7, 16 ]
    , [ 8, 17 ]
    , [ 9, 18 ]
    ]
  ]
"""),  #648 (line in Coconut source)
    (lambda: show(A.stackSlices_(2, [counted((3, 3), 0), counted((3, 3), 9)])), """
Array DL Seq (Sz (3 :> 2 :. 3))
  [ [ [ 1, 2, 3 ]
    , [ 10, 11, 12 ]
    ]
  , [ [ 4, 5, 6 ]
    , [ 13, 14, 15 ]
    ]
  , [ [ 7, 8, 9 ]
    , [ 16, 17, 18 ]
    ]
  ]
"""),  #661 (line in Coconut source)
    (lambda: show(A.stackSlices_(3, [counted((3, 3), 0), counted((3, 3), 9)])), """
Array DL Seq (Sz (2 :> 3 :. 3))
  [ [ [ 1, 2, 3 ]
    , [ 4, 5, 6 ]
    , [ 7, 8, 9 ]
    ]
  , [ [ 10, 11, 12 ]
    , [ 13, 14, 15 ]
    , [ 16, 17, 18 ]
    ]
  ]
"""),  #673 (line in Coconut source)
    (lambda: printed(list(A.outerSlices(counted((3, 3), 0)))), """
Array P Seq (Sz1 3)
  [ 1, 2, 3 ]
Array P Seq (Sz1 3)
  [ 4, 5, 6 ]
Array P Seq (Sz1 3)
  [ 7, 8, 9 ]
"""),  #681 (line in Coconut source)
    (lambda: show(A.stackOuterSlices_(A.outerSlices(counted((3, 3), 0)))), """
Array DL Seq (Sz (3 :. 3))
  [ [ 1, 2, 3 ]
  , [ 4, 5, 6 ]
  , [ 7, 8, 9 ]
  ]
"""),  #688 (line in Coconut source)
    (lambda: printed(list(A.innerSlices(counted((3, 3), 0)))), """
Array D Seq (Sz1 3)
  [ 1, 4, 7 ]
Array D Seq (Sz1 3)
  [ 2, 5, 8 ]
Array D Seq (Sz1 3)
  [ 3, 6, 9 ]
"""),  #696 (line in Coconut source)
    (lambda: show(A.stackInnerSlices_(A.innerSlices(counted((3, 3), 0)))), """
Array DL Seq (Sz (3 :. 3))
  [ [ 1, 2, 3 ]
  , [ 4, 5, 6 ]
  , [ 7, 8, 9 ]
  ]
"""),  #703 (line in Coconut source)
    (lambda: show(A.replaceSlice_(2, 1, (_coconut_op_U3c_U21_U3e)(HUNDREDS, (2, 3)), BOX)), """
Array DL Seq (Sz (3 :> 4 :. 5))
  [ [ [ (0,0,0), (0,0,1), (0,0,2), (0,0,3), (0,0,4) ]
    , [ (0,300,0), (0,300,100), (0,300,200), (0,300,300), (0,300,400) ]
    , [ (0,2,0), (0,2,1), (0,2,2), (0,2,3), (0,2,4) ]
    , [ (0,3,0), (0,3,1), (0,3,2), (0,3,3), (0,3,4) ]
    ]
  , [ [ (1,0,0), (1,0,1), (1,0,2), (1,0,3), (1,0,4) ]
    , [ (100,300,0), (100,300,100), (100,300,200), (100,300,300), (100,300,400) ]
    , [ (1,2,0), (1,2,1), (1,2,2), (1,2,3), (1,2,4) ]
    , [ (1,3,0), (1,3,1), (1,3,2), (1,3,3), (1,3,4) ]
    ]
  , [ [ (2,0,0), (2,0,1), (2,0,2), (2,0,3), (2,0,4) ]
    , [ (200,300,0), (200,300,100), (200,300,200), (200,300,300), (200,300,400) ]
    , [ (2,2,0), (2,2,1), (2,2,2), (2,2,3), (2,2,4) ]
    , [ (2,3,0), (2,3,1), (2,3,2), (2,3,3), (2,3,4) ]
    ]
  ]
"""),  #722 (line in Coconut source)
    (lambda: show(just(A.replaceOuterSlice(1, (_coconut_op_U21_U3e)(HUNDREDS, 2), BOX))), """
Array DL Seq (Sz (3 :> 4 :. 5))
  [ [ [ (0,0,0), (0,0,1), (0,0,2), (0,0,3), (0,0,4) ]
    , [ (0,1,0), (0,1,1), (0,1,2), (0,1,3), (0,1,4) ]
    , [ (0,2,0), (0,2,1), (0,2,2), (0,2,3), (0,2,4) ]
    , [ (0,3,0), (0,3,1), (0,3,2), (0,3,3), (0,3,4) ]
    ]
  , [ [ (200,0,0), (200,0,100), (200,0,200), (200,0,300), (200,0,400) ]
    , [ (200,100,0), (200,100,100), (200,100,200), (200,100,300), (200,100,400) ]
    , [ (200,200,0), (200,200,100), (200,200,200), (200,200,300), (200,200,400) ]
    , [ (200,300,0), (200,300,100), (200,300,200), (200,300,300), (200,300,400) ]
    ]
  , [ [ (2,0,0), (2,0,1), (2,0,2), (2,0,3), (2,0,4) ]
    , [ (2,1,0), (2,1,1), (2,1,2), (2,1,3), (2,1,4) ]
    , [ (2,2,0), (2,2,1), (2,2,2), (2,2,3), (2,2,4) ]
    , [ (2,3,0), (2,3,1), (2,3,2), (2,3,3), (2,3,4) ]
    ]
  ]
"""),  #741 (line in Coconut source)
    (lambda: show(A.deleteRegion_(1, 2, 3, A.range(A.Seq(), (0, 0, 0), (3, 2, 6)))), """
Array DL Seq (Sz (3 :> 2 :. 3))
  [ [ [ (0,0,0), (0,0,1), (0,0,5) ]
    , [ (0,1,0), (0,1,1), (0,1,5) ]
    ]
  , [ [ (1,0,0), (1,0,1), (1,0,5) ]
    , [ (1,1,0), (1,1,1), (1,1,5) ]
    ]
  , [ [ (2,0,0), (2,0,1), (2,0,5) ]
    , [ (2,1,0), (2,1,1), (2,1,5) ]
    ]
  ]
"""),  #754 (line in Coconut source)
    (lambda: show(A.deleteRegion_(1, 3, 5, UP)), """
Array DL Seq (Sz1 6)
  [ 0, 1, 2, 8, 9, 10 ]
"""),  #758 (line in Coconut source)
    (lambda: show(A.deleteRows_(1, 1, A.range(A.Seq(), (0, 0), (3, 6)))), """
Array DL Seq (Sz (2 :. 6))
  [ [ (0,0), (0,1), (0,2), (0,3), (0,4), (0,5) ]
  , [ (2,0), (2,1), (2,2), (2,3), (2,4), (2,5) ]
  ]
"""),  #764 (line in Coconut source)
    (lambda: show(A.deleteColumns_(2, 3, A.range(A.Seq(), (0, 0), (3, 6)))), """
Array DL Seq (Sz (3 :. 3))
  [ [ (0,0), (0,1), (0,5) ]
  , [ (1,0), (1,1), (1,5) ]
  , [ (2,0), (2,1), (2,5) ]
  ]
"""),  #771 (line in Coconut source)
    (lambda: show(A.upsample(0, (2, 3), counted((3, 2), 0))), """
Array DL Seq (Sz (6 :. 6))
  [ [ 1, 0, 0, 2, 0, 0 ]
  , [ 0, 0, 0, 0, 0, 0 ]
  , [ 3, 0, 0, 4, 0, 0 ]
  , [ 0, 0, 0, 0, 0, 0 ]
  , [ 5, 0, 0, 6, 0, 0 ]
  , [ 0, 0, 0, 0, 0, 0 ]
  ]
"""),  #781 (line in Coconut source)
    (lambda: show(A.upsample(9, (1, 2), counted((3, 2), 0))), """
Array DL Seq (Sz (3 :. 4))
  [ [ 1, 9, 2, 9 ]
  , [ 3, 9, 4, 9 ]
  , [ 5, 9, 6, 9 ]
  ]
"""),  #788 (line in Coconut source)
    (lambda: show(A.zoomWithGrid(0, (2, 3), counted((3, 2), 0))), """
Array DL Seq (Sz (10 :. 9))
  [ [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 0, 1, 1, 1, 0, 2, 2, 2, 0 ]
  , [ 0, 1, 1, 1, 0, 2, 2, 2, 0 ]
  , [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 0, 3, 3, 3, 0, 4, 4, 4, 0 ]
  , [ 0, 3, 3, 3, 0, 4, 4, 4, 0 ]
  , [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  , [ 0, 5, 5, 5, 0, 6, 6, 6, 0 ]
  , [ 0, 5, 5, 5, 0, 6, 6, 6, 0 ]
  , [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  ]
"""),  #802 (line in Coconut source)
    (lambda: show(A.zoom((2, 2, 3), counted((1, 3, 2), 0))), """
Array DL Seq (Sz (2 :> 6 :. 6))
  [ [ [ 1, 1, 1, 2, 2, 2 ]
    , [ 1, 1, 1, 2, 2, 2 ]
    , [ 3, 3, 3, 4, 4, 4 ]
    , [ 3, 3, 3, 4, 4, 4 ]
    , [ 5, 5, 5, 6, 6, 6 ]
    , [ 5, 5, 5, 6, 6, 6 ]
    ]
  , [ [ 1, 1, 1, 2, 2, 2 ]
    , [ 1, 1, 1, 2, 2, 2 ]
    , [ 3, 3, 3, 4, 4, 4 ]
    , [ 3, 3, 3, 4, 4, 4 ]
    , [ 5, 5, 5, 6, 6, 6 ]
    , [ 5, 5, 5, 6, 6, 6 ]
    ]
  ]
"""),  #820 (line in Coconut source)
    (lambda: show(A.setComp(A.ParN(6), A.singleton(0))), """
Array DL (ParN 6) (Sz1 1)
  [ 0 ]
"""),  #824 (line in Coconut source)
    (lambda: show(A.makeArray(A.Seq(), (3, 4), ((lambda _coconut_lambda_arg_0: ([(i if i == j else 0) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_8()))), """
Array D Seq (Sz (3 :. 4))
  [ [ 0, 0, 0, 0 ]
  , [ 0, 1, 0, 0 ]
  , [ 0, 0, 2, 0 ]
  ]
"""),  #831 (line in Coconut source)
    (lambda: show(A.makeArrayLinear(A.Seq(), (2, 4), ident)), """
Array D Seq (Sz (2 :. 4))
  [ [ 0, 1, 2, 3 ]
  , [ 4, 5, 6, 7 ]
  ]
"""),  #837 (line in Coconut source)
    (lambda: show(V.snoc(V.cons(4.0, V.cons(5.0, A.empty())), 22.0)), """
Array DL Seq (Sz1 3)
  [ 4.0, 5.0, 22.0 ]
"""),  #841 (line in Coconut source)
    (lambda: show(A.computeAs(A.U, A.singleton(7.0, 4))), """
Array U Seq (Sz (1 :> 1 :> 1 :. 1))
  [ [ [ [ 7.0 ]
      ]
    ]
  ]
"""),  #848 (line in Coconut source)
    (lambda: show(A.map(_coconut_partial(A.borderIndex, A.Wrap(), A.makeVectorR(A.U, A.Seq(), 101, ident)), A.range(A.Seq(), 99, 104))), """
Array D Seq (Sz1 5)
  [ 99, 100, 0, 1, 2 ]
"""),  #852 (line in Coconut source)
    (lambda: show(V.slength(V.sfromList([]))), """
Nothing
"""),  #855 (line in Coconut source)
    (lambda: show(V.slength(V.sreplicate(5, ()))), """
Just (Sz1 5)
"""),  #858 (line in Coconut source)
    (lambda: show(V.slength(A.makeArrayLinear(A.Seq(), 5, ident))), """
Just (Sz1 5)
"""),  #861 (line in Coconut source)
    (lambda: show(V.slength(V.sunfoldr(lambda x: Just((x, x)), 0))), """
Nothing
"""),  #864 (line in Coconut source)
    (lambda: show(V.slength(V.sunfoldrN(10, lambda x: Just((x, x)), 0))), """
Nothing
"""),  #867 (line in Coconut source)
    (lambda: show(V.slength(V.sunfoldrExactN(10, lambda x: (x, x), 0))), """
Just (Sz1 10)
"""),  #870 (line in Coconut source)
    (lambda: show(maybe_(V.headM(A.range(A.Seq(), 10, 10000000000000)))), """
Just 10
"""),  #873 (line in Coconut source)
    (lambda: show(maybe_(V.headM(A.empty()))), """
Nothing
"""),  #876 (line in Coconut source)
    (lambda: show(V.shead_(V.sunfoldr(lambda x: Just((x, x)), 0))), """
0
"""),  #879 (line in Coconut source)
    (lambda: show(V.last_(A.rangeInclusive(A.Seq(), 10, 10000000000000))), """
10000000000000
"""),  #882 (line in Coconut source)
    (lambda: show(V.slice(10, 5, LONG)), """
Array D Seq (Sz1 5)
  [ 10, 11, 12, 13, 14 ]
"""),  #886 (line in Coconut source)
    (lambda: show(V.slice(-10, 5, LONG)), """
Array D Seq (Sz1 5)
  [ 0, 1, 2, 3, 4 ]
"""),  #890 (line in Coconut source)
    (lambda: show(V.slice(9999999999998, 50, LONG)), """
Array D Seq (Sz1 3)
  [ 9999999999998, 9999999999999, 10000000000000 ]
"""),  #894 (line in Coconut source)
    (lambda: show(V.slice_(9999999999998, 3, LONG)), """
Array D Seq (Sz1 3)
  [ 9999999999998, 9999999999999, 10000000000000 ]
"""),  #898 (line in Coconut source)
    (lambda: show(V.sslice(10, 5, LONG)), """
Array DS Seq (Sz1 5)
  [ 10, 11, 12, 13, 14 ]
"""),  #902 (line in Coconut source)
    (lambda: show(V.sslice(10, 5, V.sfromList(count()))), """
Array DS Seq (Sz1 5)
  [ 10, 11, 12, 13, 14 ]
"""),  #906 (line in Coconut source)
    (lambda: show(V.sslice(-10, 5, LONG)), """
Array DS Seq (Sz1 5)
  [ 0, 1, 2, 3, 4 ]
"""),  #910 (line in Coconut source)
    (lambda: show(V.init(DIGITS)), """
Array D Seq (Sz1 9)
  [ 0, 1, 2, 3, 4, 5, 6, 7, 8 ]
"""),  #914 (line in Coconut source)
    (lambda: show(V.init(A.range(A.Seq(), 0, 0))), """
Array D Seq (Sz1 0)
  [  ]
"""),  #918 (line in Coconut source)
    (lambda: show(A.sum(just(V.initM(DIGITS)))), """
36
"""),  #921 (line in Coconut source)
    (lambda: show(V.tail(DIGITS)), """
Array D Seq (Sz1 9)
  [ 1, 2, 3, 4, 5, 6, 7, 8, 9 ]
"""),  #925 (line in Coconut source)
    (lambda: show(V.take(5, DIGITS)), """
Array D Seq (Sz1 5)
  [ 0, 1, 2, 3, 4 ]
"""),  #929 (line in Coconut source)
    (lambda: show(V.take(0, DIGITS)), """
Array D Seq (Sz1 0)
  [  ]
"""),  #933 (line in Coconut source)
    (lambda: show(V.take(100, DIGITS)), """
Array D Seq (Sz1 10)
  [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 ]
"""),  #937 (line in Coconut source)
    (lambda: show(V.drop(5, DIGITS)), """
Array D Seq (Sz1 5)
  [ 5, 6, 7, 8, 9 ]
"""),  #941 (line in Coconut source)
    (lambda: show(V.drop(25, DIGITS)), """
Array D Seq (Sz1 0)
  [  ]
"""),  #945 (line in Coconut source)
    (lambda: show(V.sunfoldr(lambda i: Just((i * i, i + 1)) if i < 9 else nothing, 0)), """
Array DS Seq (Sz1 9)
  [ 0, 1, 4, 9, 16, 25, 36, 49, 64 ]
"""),  #949 (line in Coconut source)
    (lambda: show(V.sunfoldrN(9, lambda i: Just((i * i, i + 1)), 0)), """
Array DS Seq (Sz1 9)
  [ 0, 1, 4, 9, 16, 25, 36, 49, 64 ]
"""),  #953 (line in Coconut source)
    (lambda: show(V.sunfoldrM(_coconut_partial(divided, 5), -10)), """
Left "Zero denominator"
"""),  #956 (line in Coconut source)
    (lambda: show(V.sunfoldrM(_coconut_partial(divided, -5), -10)), """
Right (Array DS Seq (Sz1 5)
  [ -10, -12, -13, -15, -17 ]
)
"""),  #961 (line in Coconut source)
    (lambda: show(V.sunfoldrExactN(10, lambda i: (i * i, i + 1), 10)), """
Array DS Seq (Sz1 10)
  [ 100, 121, 144, 169, 196, 225, 256, 289, 324, 361 ]
"""),  #965 (line in Coconut source)
    (lambda: show(V.senumFromN(10, 9)), """
Array DS Seq (Sz1 9)
  [ 10, 11, 12, 13, 14, 15, 16, 17, 18 ]
"""),  #969 (line in Coconut source)
    (lambda: show(V.senumFromStepN(5, 2, 10)), """
Array DS Seq (Sz1 10)
  [ 5, 7, 9, 11, 13, 15, 17, 19, 21, 23 ]
"""),  #973 (line in Coconut source)
    (lambda: show(V.sconcat([A.rangeInclusive(A.Seq(), 2, 6), A.empty(), A.singleton(1), V.generate(A.Seq(), 5, ident)])), """
Array DS Seq (Sz1 11)
  [ 2, 3, 4, 5, 6, 1, 0, 1, 2, 3, 4 ]
"""),  #977 (line in Coconut source)
    (lambda: show(V.sconcat([V.senumFromN(2, 5), V.sempty, V.ssingleton(1), V.sgenerate(5, ident)])), """
Array DS Seq (Sz1 11)
  [ 2, 3, 4, 5, 6, 1, 0, 1, 2, 3, 4 ]
"""),  #981 (line in Coconut source)
    (lambda: show(V.sfromList([])), """
Array DS Seq (Sz1 0)
  [  ]
"""),  #985 (line in Coconut source)
    (lambda: show(V.sfromListN(10, count(1))), """
Array DS Seq (Sz1 10)
  [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]
"""),  #989 (line in Coconut source)
    (lambda: show(V.sfromListN(10, [1, 2, 3, 4, 5])), """
Array DS Seq (Sz1 5)
  [ 1, 2, 3, 4, 5 ]
"""),  #993 (line in Coconut source)
    (lambda: show(V.sfilter(lambda ix: ix[0] % 2 == 0, A.range(A.Seq(), (0, 0), (3, 4)))), """
Array DS Seq (Sz1 8)
  [ (0,0), (0,1), (0,2), (0,3), (2,0), (2,1), (2,2), (2,3) ]
"""),  #997 (line in Coconut source)
    (lambda: show(V.sfilterM(lambda ix: Just(ix[0] % 2 == 1), A.range(A.Seq(), (0, 0), (3, 4)))), """
Just (Array DS Seq (Sz1 4)
  [ (1,0), (1,1), (1,2), (1,3) ]
)
"""),  #1002 (line in Coconut source)
    (lambda: show(V.ssum(NUMBERS)), """
88
"""),  #1005 (line in Coconut source)
    (lambda: show(V.sproduct(NUMBERS)), """
10500
"""),  #1008 (line in Coconut source)
    (lambda: show(V.smaximum_(NUMBERS)), """
70
"""),  #1011 (line in Coconut source)
    (lambda: show(maybe_(V.smaximumM(V.empty()))), """
Nothing
"""),  #1014 (line in Coconut source)
    (lambda: show(just(V.sminimumM(NUMBERS))), """
3
"""),  #1017 (line in Coconut source)
    (lambda: show(V.sprescanl(min, 6, FEW)), """
Array DS Seq (Sz1 4)
  [ 6, 6, 5, 5 ]
"""),  #1021 (line in Coconut source)
    (lambda: show(V.sprescanl((_coconut.operator.add), 0, FEW)), """
Array DS Seq (Sz1 4)
  [ 0, 10, 15, 85 ]
"""),  #1025 (line in Coconut source)
    (lambda: show(V.spostscanl(min, 6, FEW)), """
Array DS Seq (Sz1 4)
  [ 6, 5, 5, 3 ]
"""),  #1029 (line in Coconut source)
    (lambda: show(V.spostscanl((_coconut.operator.add), 0, FEW)), """
Array DS Seq (Sz1 4)
  [ 10, 15, 85, 88 ]
"""),  #1033 (line in Coconut source)
    (lambda: show(V.spostscanlAcc(lambda x, y: (True, x) if x < y else (False, y), 6, FEW)), """
Array DS Seq (Sz1 4)
  [ True, False, True, False ]
"""),  #1037 (line in Coconut source)
    (lambda: show(V.sscanl(min, 6, FEW)), """
Array DS Seq (Sz1 5)
  [ 6, 6, 5, 5, 3 ]
"""),  #1041 (line in Coconut source)
    (lambda: show(V.sscanl((_coconut.operator.add), 0, FEW)), """
Array DS Seq (Sz1 5)
  [ 0, 10, 15, 85, 88 ]
"""),  #1045 (line in Coconut source)
    (lambda: show(V.sscanl1(min, FEW)), """
Array DS Seq (Sz1 4)
  [ 10, 5, 5, 3 ]
"""),  #1049 (line in Coconut source)
    (lambda: show(V.sscanl1((_coconut.operator.add), FEW)), """
Array DS Seq (Sz1 4)
  [ 10, 15, 85, 88 ]
"""),  #1053 (line in Coconut source)
    (lambda: show(V.sscanl1((_coconut.operator.add), V.sfromList(T.cast(T.Any, [])))), """
Array DS Seq (Sz1 0)
  [  ]
""")]  #1057 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


@pytest.mark.parametrize("found, expected", CASES)  #1061 (line in Coconut source)
@_coconut_lazy_annotated  #1062 (line in Coconut source)
def test_documentation(found: _coconut.typing.Callable[[], str], expected: str):  #1062 (line in Coconut source)
    assert found() == expected.strip("\n")  #1063 (line in Coconut source)



PROBLEMS: T.List[(_coconut.typing.Tuple[_coconut.typing.Callable[[], T.Any], str])] = [  #1066 (line in Coconut source)
    (lambda: A.rangeStep_(A.Seq(), 1, 0, 8), "IndexZeroException: a step of 0"), (  #1067 (line in Coconut source)
        lambda: A.fromLists_(A.Seq(), [[[1, 2, 3],], [[4, 5, 6], [7, 8, 9]]], 3),  #1069 (line in Coconut source)
        "DimTooLongException: for (Dim 2): expected (Sz1 1), got (Sz1 2)"),  #1070 (line in Coconut source)
        (lambda: A.fromLists_(A.Seq(), [[1, 2, 3, 4], [5, 6, 7]]),  #1073 (line in Coconut source)
        "DimTooShortException: for (Dim 1): expected (Sz1 4), got (Sz1 3)"),  #1074 (line in Coconut source)
        (lambda: A.append_(2, named("A", 3), named("C", 4)),  #1077 (line in Coconut source)
        "SizeMismatchException: (Sz (2 :. 3)) vs (Sz (2 :. 4))"), (lambda: (_coconut_op_U21_U3e)((_coconut_op_U21_U3e)(  #1078 (line in Coconut source)
        INDICES, 2), -10),  #1081 (line in Coconut source)
        "IndexOutOfBoundsException: -10 is not safe for (Sz1 2)"),  #1082 (line in Coconut source)
    (lambda: SIX[0, 3], "IndexOutOfBoundsException: (0,3) is not safe for (Sz (2 :. 3))"), (  #1084 (line in Coconut source)
        lambda: V.shead_(V.sunfoldr(const(nothing), 0)),  #1086 (line in Coconut source)
        "SizeEmptyException: (Sz1 0) corresponds to an empty array"),  #1087 (line in Coconut source)
        (lambda: A.maximum_(A.empty()),  #1090 (line in Coconut source)
        "SizeEmptyException: (Sz1 0) corresponds to an empty array"),  #1091 (line in Coconut source)
        (lambda: V.slice_(-10, 5, UP),  #1094 (line in Coconut source)
        "SizeSubregionException: (Sz1 11) is too small for -10 (Sz1 5)"),  #1095 (line in Coconut source)
        (lambda: A.resize_((2, 4), UP),  #1098 (line in Coconut source)
        "SizeElementsMismatchException: (Sz1 11) vs (Sz (2 :. 4))"),  #1099 (line in Coconut source)
    (lambda: unIO((bind)(A.newMArray_((2, 6)), A.freezeS)), "Uninitialized: ")]  #1101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1066 (line in Coconut source)


@pytest.mark.parametrize("problem, message", PROBLEMS)  #1105 (line in Coconut source)
@_coconut_lazy_annotated  #1106 (line in Coconut source)
def test_exceptions(problem: _coconut.typing.Callable[[], T.Any], message: str):  #1106 (line in Coconut source)
    exc = raised(problem)  #1107 (line in Coconut source)
    assert f"{type(exc).__name__}: {exc}" == message, TYPE_CHECKING or _coconut_assert_msg('f"{type(exc).__name__}: {exc}" == message', 'message', message)  #1108 (line in Coconut source)



def test_functions_for_any_monad_throw():  #1111 (line in Coconut source)
    assert (asTypeOf)(A.rangeStepM(A.Seq(), 1, 0, 8), nothing) == nothing  #1112 (line in Coconut source)
    assert (asTypeOf)((bind)(((_coconut_op_U21_U3f_U3e)(INDICES, 2)), (_coconut_complex_partial(A.evaluateM, {1: (0, 3)}, 2, ()))), nothing) == Just(  #1113 (line in Coconut source)
        (2, 0, 3))  #1114 (line in Coconut source)
    assert (asTypeOf)((bind)(((_coconut_op_U21_U3f_U3e)(INDICES, 2)), (lambda rows: (_coconut_op_U21_U3f_U3e)(rows, -10))), nothing) == nothing  #1116 (line in Coconut source)
    assert (asTypeOf)(A.index(SIX, (0, 2)), nothing) == Just(3)  #1117 (line in Coconut source)
    assert (asTypeOf)(A.index(SIX, (0, 3)), nothing) == nothing  #1118 (line in Coconut source)
    assert (asTypeOf)(A.multiplyMatrices(SIX, SIX), nothing) == nothing  #1119 (line in Coconut source)
    assert (asTypeOf)((bind)(((_coconut_op_U2e_U2b_U2e)(SIX, SIX)), A.maximumM), nothing) == Just(12)  #1120 (line in Coconut source)
    assert (asTypeOf)(((_coconut_op_U2e_U2b_U2e)(SIX, NINE)), nothing) == nothing  #1121 (line in Coconut source)



def test_random_arrays():  #1124 (line in Coconut source)
    one = A.randomArrayS(mkStdGen(217), (2, 3), _coconut_partial(random, float))[1]  #1125 (line in Coconut source)
    assert A.toLists(one) == [  #1126 (line in Coconut source)
        [0.11217260506402493, 0.8870919238985904, 0.2616843941380331],  #1127 (line in Coconut source)
        [0.600959468331641, 0.4382415961606372, 0.8375162573397977]]  #1128 (line in Coconut source)
    several = A.randomArray(mkStdGen(1), split, _coconut_partial(random, int), A.ParN(3), 10)  #1130 (line in Coconut source)
    assert A.toList(several) == A.toList(several)  #1131 (line in Coconut source)
    assert len(set(several)) == 10  #1132 (line in Coconut source)



def test_floats():  #1135 (line in Coconut source)
    a, b = TWENTY, A.range(A.Seq(), 100, 105)  #1136 (line in Coconut source)
    assert list((_coconut_op_U21_U2f_U21)(a, b)) == pytest.approx(  #1137 (line in Coconut source)
        [0.2, 0.20792079, 0.21568628, 0.22330096, 0.23076923])  #1138 (line in Coconut source)
    assert list((_coconut_op_U2f_U2e)(100, a)) == pytest.approx(  #1140 (line in Coconut source)
        [5.0, 4.7619047, 4.5454545, 4.347826, 4.1666665])  #1141 (line in Coconut source)
    assert list((_coconut_op_U2e_U2f)(a, 100)) == pytest.approx([0.2, 0.21, 0.22, 0.23, 0.24])  #1143 (line in Coconut source)
    assert A.toList(A.sqrtA((_coconut_op_U2e_U5e)(a, 2))) == [20, 21, 22, 23, 24]  #1144 (line in Coconut source)
    assert A.toList(A.quotA(a, A.replicate(A.Seq(), 5, 7))) == [2, 3, 3, 3, 3]  #1145 (line in Coconut source)
    assert A.toList(A.floorA((_coconut_op_U2e_U2f)(a, 7))) == [2, 3, 3, 3, 3]  #1146 (line in Coconut source)
    assert A.normL2(A.fromList(A.Seq(), [3.0, 4.0])) == 5  #1147 (line in Coconut source)
    assert (_coconut_op_U21_U2e_U21)(a, a) == 20**2 + 21**2 + 22**2 + 23**2 + 24**2  #1148 (line in Coconut source)
    row = A.range(A.Seq(), 1, 3)  #1149 (line in Coconut source)
    assert A.toList((_coconut_op_U3e_U3c_U21)(row, SIX)) == [9, 12, 15]  #1150 (line in Coconut source)
    assert A.toList((_coconut_op_U21_U3e_U3c)(SIX, A.range(A.Seq(), 1, 4))) == [14, 32]  #1151 (line in Coconut source)



def test_integrals():  #1154 (line in Coconut source)
    f = lambda scale, x: math.exp(scale(x)**2)  #1155 (line in Coconut source)
    assert list(fromFunction(A.Seq(), f, 0, 2, 1, 4)) == pytest.approx(  #1156 (line in Coconut source)
        [1.0, 1.2840254, 2.7182817, 9.487736, 54.59815])  #1157 (line in Coconut source)
    assert list(simpsonsRule(A.Seq(), A.U, f, 0, 2, 1, 4)) == pytest.approx([17.353626,])  #1159 (line in Coconut source)
    samples = A.computeAs(A.U, fromFunction(A.Seq(), f, -2, 1, 4, 4))  #1160 (line in Coconut source)
    assert list(integralApprox(trapezoidStencil, 1, 4, 4, samples)) == pytest.approx(  #1161 (line in Coconut source)
        [16.074406, 1.4906789, 1.4906789, 16.074408])  #1162 (line in Coconut source)
    assert list(simpsonsRule(A.Seq(), A.U, f, -2, 1, 4, 128)) == pytest.approx(  #1164 (line in Coconut source)
        [14.989977, 1.4626511, 1.4626517, 14.989977], rel=1e-6)  #1165 (line in Coconut source)
    # Over two dimensions, x * y from 0 to 2 in each:
    @_coconut_match_params('2 scale, _coconut_match_arg_1')  #1168 (line in Coconut source)
    def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1168 (line in Coconut source)
        if TYPE_CHECKING:  #1168 (line in Coconut source)
            _coconut_match_set_name_scale = _coconut.unmatched  #1168 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #1168 (line in Coconut source)
            _coconut_match_set_name_j = _coconut.unmatched  #1168 (line in Coconut source)
            scale = _coconut.unmatched  #1168 (line in Coconut source)
            i = _coconut.unmatched  #1168 (line in Coconut source)
            j = _coconut.unmatched  #1168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1168 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scale" not in _coconut_match_kwargs)):  #1168 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #1168 (line in Coconut source)
        _coconut_match_set_name_scale = _coconut_match_args[0]  #1168 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[1]  #1168 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #1168 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #1168 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_12[0]  #1168 (line in Coconut source)
        _coconut_match_set_name_j = _coconut_match_temp_12[1]  #1168 (line in Coconut source)
        if _coconut_match_kwargs:  #1168 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (scale, (i, j))', _coconut_match_args, _coconut_match_kwargs)  #1168 (line in Coconut source)
        scale = _coconut_match_set_name_scale  #1168 (line in Coconut source)
        i = _coconut_match_set_name_i  #1168 (line in Coconut source)
        j = _coconut_match_set_name_j  #1168 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #1168 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (scale, (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1168 (line in Coconut source)
        return scale(i) * scale(j)  #1168 (line in Coconut source)

    plane = (_coconut_lambda_12)  #1168 (line in Coconut source)
    assert list(midpointRule(A.Seq(), A.P, plane, 0, 1, (2, 2), 4)) == pytest.approx(  #1169 (line in Coconut source)
        [0.25, 0.75, 0.75, 2.25])  #1170 (line in Coconut source)
    assert list(trapezoidRule(A.Seq(), A.P, plane, 0, 1, (2, 2), 4)) == pytest.approx(  #1172 (line in Coconut source)
        [0.25, 0.75, 0.75, 2.25])  #1173 (line in Coconut source)
    assert "should be even" in str(raised(lambda: simpsonsStencil(1, 1, 1, 3)))  #1175 (line in Coconut source)


# Stencils:



@_coconut_tco  #1181 (line in Coconut source)
def naive(border: T.Any, size: T.Any, center: T.Any, func: T.Any, arr: T.Any) -> T.Any:  #1181 (line in Coconut source)
    """What a stencil should give, from its definition."""  #1182 (line in Coconut source)
    return _coconut_tail_call_of(A.makeArray)(A.Seq(), arr.size, lambda ix: func(  #1183 (line in Coconut source)
        lambda step: A.borderIndex(border, arr, tuple(map((_coconut.operator.add), ix, step)))))  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(naive)  #1181 (line in Coconut source)


BORDERS: T.List[T.Any] = [A.Fill(7), A.Wrap(), A.Edge(), A.Reflect(), A.Continue()]  #1188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1188 (line in Coconut source)


@pytest.mark.parametrize("border", BORDERS)  #1191 (line in Coconut source)
@pytest.mark.parametrize("size, center", [  #1192 (line in Coconut source)
    ((3, 3), (1, 1)),  #1193 (line in Coconut source)
    ((1, 4), (0, 0)),  #1194 (line in Coconut source)
    ((2, 3), (1, 2)),  #1195 (line in Coconut source)
    ((5, 1), (4, 0)),  #1196 (line in Coconut source)
    ((4, 4), (2, 1))])  #1197 (line in Coconut source)
@_coconut_lazy_annotated  #1199 (line in Coconut source)
def test_stencils_near_borders(border: T.Any, size: T.Any, center: T.Any):  #1199 (line in Coconut source)
    if TYPE_CHECKING:  #1200 (line in Coconut source)
        _coconut_lambda_13 = (lambda _coconut_lambda_arg_0: ([((i * 31 + j * 17) % 23) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1200 (line in Coconut source)
    else:  #1200 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1200 (line in Coconut source)
        def _coconut_lambda_13(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1200 (line in Coconut source)
            if TYPE_CHECKING:  #1200 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #1200 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #1200 (line in Coconut source)
                i = _coconut.unmatched  #1200 (line in Coconut source)
                j = _coconut.unmatched  #1200 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1200 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1200 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1200 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #1200 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #1200 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #1200 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #1200 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_13[0]  #1200 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_13[1]  #1200 (line in Coconut source)
            if _coconut_match_kwargs:  #1200 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #1200 (line in Coconut source)
            i = _coconut_match_set_name_i  #1200 (line in Coconut source)
            j = _coconut_match_set_name_j  #1200 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #1200 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1200 (line in Coconut source)
            return (i * 31 + j * 17) % 23  #1200 (line in Coconut source)

    arr = A.makeArrayR(A.P, A.Seq(), (5, 6), ((lambda _coconut_lambda_arg_0: ([((i * 31 + j * 17) % 23) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_13))  #1200 (line in Coconut source)
    steps = [  #1201 (line in Coconut source)
        tuple(map((_coconut_minus), ix, center)) for ix in A.toList(A.range(A.Seq(), (0, 0), size))]  #1202 (line in Coconut source)
    weighted = lambda get: sum((k * get(step) for k, step in enumerate(steps, 1)))  #1204 (line in Coconut source)
    found = A.mapStencil(border, A.makeStencil(size, center, weighted), arr)  #1205 (line in Coconut source)
    expected = naive(border, size, center, weighted, arr)  #1206 (line in Coconut source)
    assert found == expected, TYPE_CHECKING or _coconut_assert_msg('found == expected', 'found', found, 'expected', expected)  #1207 (line in Coconut source)
    # In any order, and with strides:
    assert all(  #1209 (line in Coconut source)
        (found.at(ix) == expected.at(ix)  #1210 (line in Coconut source)
        for ix in A.toList(A.range(A.Seq(), (0, 0), (5, 6)))))  #1211 (line in Coconut source)
    assert A.computeWithStrideAs(A.P, (2, 3), found) == A.computeWithStrideAs(  #1213 (line in Coconut source)
        A.P, (2, 3), expected)  #1214 (line in Coconut source)



def test_convolution_and_correlation():  #1218 (line in Coconut source)
    if TYPE_CHECKING:  #1219 (line in Coconut source)
        _coconut_lambda_14 = (lambda _coconut_lambda_arg_0: ([(1 if i == j == 2 else 0) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1219 (line in Coconut source)
    else:  #1219 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1219 (line in Coconut source)
        def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1219 (line in Coconut source)
            if TYPE_CHECKING:  #1219 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #1219 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #1219 (line in Coconut source)
                i = _coconut.unmatched  #1219 (line in Coconut source)
                j = _coconut.unmatched  #1219 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1219 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1219 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1219 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #1219 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #1219 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #1219 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #1219 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_14[0]  #1219 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_14[1]  #1219 (line in Coconut source)
            if _coconut_match_kwargs:  #1219 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #1219 (line in Coconut source)
            i = _coconut_match_set_name_i  #1219 (line in Coconut source)
            j = _coconut_match_set_name_j  #1219 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #1219 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1219 (line in Coconut source)
            return 1 if i == j == 2 else 0  #1219 (line in Coconut source)

    arr = A.makeArrayR(A.P, A.Seq(), (5, 5), ((lambda _coconut_lambda_arg_0: ([(1 if i == j == 2 else 0) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_14))  #1219 (line in Coconut source)
    kernel = counted((3, 3), 0)  #1220 (line in Coconut source)
    convolved = A.mapStencil(A.Fill(0), A.makeConvolutionStencilFromKernel(kernel), arr)  #1221 (line in Coconut source)
    correlated = A.mapStencil(A.Fill(0), A.makeCorrelationStencilFromKernel(kernel), arr)  #1222 (line in Coconut source)
    # One 1 gives the kernel itself, and the kernel turned around:
    assert A.extract_((1, 1), (3, 3), convolved) == kernel  #1224 (line in Coconut source)
    assert A.extract_((1, 1), (3, 3), correlated) == A.reverse(1, A.reverse(2, kernel))  #1225 (line in Coconut source)
    assert A.sum(convolved) == 45 == A.sum(correlated)  #1226 (line in Coconut source)

    def steps(f: T.Any, acc: T.Any) -> T.Any:  #1228 (line in Coconut source)
        return reduce(  #1228 (line in Coconut source)
            (lambda found, ix: f(ix, kernel[ix[0] + 1, ix[1] + 1], found)),  #1229 (line in Coconut source)
            A.toList(A.range(A.Seq(), (-1, -1), (2, 2))),  #1230 (line in Coconut source)
            acc)  #1231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(steps, None, lambda: {"T": lambda: T})  #1228 (line in Coconut source)


    assert (  #1234 (line in Coconut source)
        A.mapStencil(A.Fill(0), A.makeConvolutionStencil((3, 3), (1, 1), steps), arr)  #1235 (line in Coconut source)
        == convolved)  #1236 (line in Coconut source)
    assert (  #1238 (line in Coconut source)
        A.mapStencil(A.Fill(0), A.makeCorrelationStencil((3, 3), (1, 1), steps), arr)  #1239 (line in Coconut source)
        == correlated)  #1240 (line in Coconut source)



def test_arithmetic_of_stencils():  #1244 (line in Coconut source)
    arr = A.makeArrayR(A.P, A.Seq(), 8, (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())))  #1245 (line in Coconut source)
    right, left = [  #1246 (line in Coconut source)
        A.makeStencil(size, center, (_coconut.operator.methodcaller("__call__", step)))  #1247 (line in Coconut source)
        for size, center, step in [(2, 0, 1), (2, 1, -1)]]  #1248 (line in Coconut source)
    slope = A.mapStencil(A.Edge(), (right - left) / 2, arr)  #1250 (line in Coconut source)
    assert A.toList(slope)[1:-1] == [2, 4, 6, 8, 10, 12]  #1251 (line in Coconut source)
    halved = A.mapStencil(A.Edge(), right.__fmap__((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ()))), arr)  #1252 (line in Coconut source)
    assert A.toList(halved) == [0, 2, 4, 8, 12, 18, 24, 24]  #1253 (line in Coconut source)



def test_iterating_until():  #1256 (line in Coconut source)
    _coconut_where_neighbours_0 = lambda get: sum(  #1260 (line in Coconut source)
        (get((i, j)) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)))  #1261 (line in Coconut source)
    life = A.makeStencil((3, 3), (1, 1), lambda get: (  #1257 (line in Coconut source)
        int(get((0, 0)) + 2 * _coconut_where_neighbours_0(get) in (5, 6, 7))))  #1258 (line in Coconut source)

    glider = A.computeAs(A.P, A.makeArray(  #1263 (line in Coconut source)
        A.Seq(), (8, 8), lambda ix: int(ix in [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)])))  #1264 (line in Coconut source)
    # After 32 steps, it's been around the whole board:
    found = A.iterateUntil(  #1267 (line in Coconut source)
        lambda n, _, _new: n == 31, lambda _, arr: A.mapStencil(A.Wrap(), life, arr), glider)  #1268 (line in Coconut source)
    assert found == glider, TYPE_CHECKING or _coconut_assert_msg('found == glider', 'found', found, 'glider', glider)  #1270 (line in Coconut source)
    assert A.sum(A.mapStencil(A.Wrap(), life, glider)) == 5  #1271 (line in Coconut source)


# Going over arrays:



def test_maps_and_folds():  #1277 (line in Coconut source)
    assert A.toLists(A.imap(lambda ix, x: x * 10 + ix[0], SIX)) == [  #1278 (line in Coconut source)
        [10, 20, 30],  #1279 (line in Coconut source)
        [41, 51, 61]]  #1280 (line in Coconut source)
    assert A.sum(A.map((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), SIX)) == 91  #1282 (line in Coconut source)
    pairs = A.zip(SIX, A.makeArray(A.Seq(), (4, 2), sum))  #1283 (line in Coconut source)
    assert A.toLists(pairs) == [[(1, 0), (2, 1)], [(4, 1), (5, 2)]]  #1284 (line in Coconut source)
    assert A.unzip(pairs)[0] == A.extract_((0, 0), (2, 2), SIX)  #1285 (line in Coconut source)
    assert A.toList(A.izipWith(lambda i, x, y: i + x * y, UP, DOWN))[:3] == [0, 22, 46]  #1286 (line in Coconut source)
    assert A.ifoldlS(lambda acc, ix, x: [*acc, (ix, x)], T.cast(T.Any, []), SIX)[-1] == (  #1287 (line in Coconut source)
        (1, 2),  #1288 (line in Coconut source)
        6)  #1289 (line in Coconut source)
    assert A.foldrS(lambda x, acc: [x, *acc], T.cast(T.Any, []), SIX) == [1, 2, 3, 4, 5, 6]  #1291 (line in Coconut source)
    assert A.foldrWithin(1, lambda x, acc: x - acc, 0, SIX).values == (2, 5)  #1292 (line in Coconut source)
    assert A.ifoldlInner(lambda ix, acc, x: acc + ix[1] * x, 0, SIX).values == (8, 17)  #1293 (line in Coconut source)
    assert A.fold(A.map(Product, SIX)) == Product(720)  #1294 (line in Coconut source)
    assert A.foldlP((_coconut.operator.add), 0, (_coconut.operator.add), 0, A.setComp(A.ParN(4), LINEAR)) == A.sum(LINEAR)  #1295 (line in Coconut source)
    joined = A.foldlP(  #1296 (line in Coconut source)
        (lambda acc, x: [*acc, x]),  #1297 (line in Coconut source)
        T.cast(T.Any, []),  #1298 (line in Coconut source)
        (_coconut.operator.add),  #1299 (line in Coconut source)
        T.cast(T.Any, []),  #1300 (line in Coconut source)
        A.setComp(A.ParN(3), UP))  #1301 (line in Coconut source)
    assert joined == list(range(11))  #1303 (line in Coconut source)
    assert A.foldrP(  #1304 (line in Coconut source)
        (lambda x, acc: [x, *acc]),  #1305 (line in Coconut source)
        T.cast(T.Any, []),  #1306 (line in Coconut source)
        (lambda xs, ys: xs + ys),  #1307 (line in Coconut source)
        T.cast(T.Any, []),  #1308 (line in Coconut source)
        A.setComp(A.ParN(3), UP)  #1309 (line in Coconut source)
        ) == joined  #1310 (line in Coconut source)
    assert A.foldlM(lambda acc, x: Just(acc + x) if x < 100 else nothing, 0, SIX) == Just(  #1311 (line in Coconut source)
        21)  #1312 (line in Coconut source)
    assert A.foldrM(lambda x, acc: Just([x, *acc]), T.cast(T.Any, []), SIX) == Just(  #1314 (line in Coconut source)
        [1, 2, 3, 4, 5, 6])  #1315 (line in Coconut source)
    assert A.compareArrays(compare, SIX, SIX) == EQ()  #1317 (line in Coconut source)
    assert A.compareArrays(compare, SIX, (_coconut_op_U21_U2b_U21)(SIX, SIX)) == LT()  #1318 (line in Coconut source)
    assert A.eqArrays(lambda x, y: x == str(y), A.map(str, SIX), SIX)  #1319 (line in Coconut source)
    assert A.any((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), SIX) and not A.all((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), SIX)  #1320 (line in Coconut source)
    assert A.minimum_(SIX) == 1 and A.product(SIX) == 720  #1321 (line in Coconut source)



def test_actions():  #1324 (line in Coconut source)
    with contextlib.redirect_stdout(io.StringIO()) as out:  #1325 (line in Coconut source)
        unIO(A.mapM_(print, A.rangeStep_(A.Par, 10, 12, 60)))  #1326 (line in Coconut source)
        unIO(A.imapM_(lambda i, x: print((i, x)), A.range(A.Seq(), 10, 12)))  #1327 (line in Coconut source)
    assert out.getvalue().split("\n") == [  #1328 (line in Coconut source)
        "10",  #1329 (line in Coconut source)
        "22",  #1330 (line in Coconut source)
        "34",  #1331 (line in Coconut source)
        "46",  #1332 (line in Coconut source)
        "58",  #1333 (line in Coconut source)
        "(0,10)",  #1334 (line in Coconut source)
        "(1,11)",  #1335 (line in Coconut source)
        ""]  #1336 (line in Coconut source)
    ref = unIO(newIORef(0))  #1338 (line in Coconut source)
    unIO(  #1339 (line in Coconut source)
        A.forIO_(A.range(A.Par, 0, 1000), lambda i: atomicModifyIORef(ref, lambda v: (v + i, ()))))  #1340 (line in Coconut source)
    assert unIO(readIORef(ref)) == 499500  #1342 (line in Coconut source)
    assert A.traverseA(lambda x: Just(x + 1), SIX) == Just(counted((2, 3), 1))  #1343 (line in Coconut source)
    assert A.traverseA(lambda x: Just(x) if x < 5 else nothing, SIX) == nothing  #1344 (line in Coconut source)
    doubled = unIO(A.mapIO(lambda x: IO(lambda: x * 2), A.setComp(A.ParN(2), SIX)))  #1345 (line in Coconut source)
    assert A.toList(doubled) == [2, 4, 6, 8, 10, 12]  #1346 (line in Coconut source)



def test_threads():  #1349 (line in Coconut source)
    seen = set()  #1350 (line in Coconut source)

    def slow(i: int) -> int:  #1352 (line in Coconut source)
        seen.add(threading.get_ident())  # NOQA (the threads that were used)  #1353 (line in Coconut source)
        time.sleep(0.005)  #1354 (line in Coconut source)
        return i  #1355 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(slow, None, lambda: {"int": lambda: int})  #1352 (line in Coconut source)


    assert A.toList(A.computeAs(A.P, A.makeArray(A.ParN(4), 20, slow))) == list(  #1357 (line in Coconut source)
        range(20))  #1358 (line in Coconut source)
    assert len(seen) > 1  #1360 (line in Coconut source)


# Arrays that can be changed:



def test_mutable_arrays():  #1366 (line in Coconut source)
    marr = unIO(A.thawS(A.resize_((4, 7), A.makeVectorR(A.P, A.Seq(), 28, (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))))))  #1367 (line in Coconut source)
    top, bottom = A.splitAt_(1, 2, A.outerSlicesMArray(A.Seq(), marr))  #1368 (line in Coconut source)
    unIO(V.szipWithM_(_coconut_partial(A.zipSwapM_, 0), top, bottom))  #1369 (line in Coconut source)
    assert [row[0] for row in A.toLists(unIO(A.freezeS(marr)))] == [24, 31, 10, 17]  #1370 (line in Coconut source)
    assert unIO(A.modify(marr, lambda x: pure(x + 10), (1, 0))) == Just(31)  #1371 (line in Coconut source)
    assert unIO(A.read(marr, (1, 0))) == Just(41)  #1372 (line in Coconut source)
    assert unIO(A.read(marr, (4, 0))) == nothing  #1373 (line in Coconut source)
    assert not unIO(A.write(marr, (4, 0), 1))  #1374 (line in Coconut source)
    assert unIO(A.swap(marr, (0, 0), (1, 0))) == Just((24, 41))  #1375 (line in Coconut source)
    assert "not safe" in str(raised(lambda: unIO(A.writeM(marr, (0, 7), 1))))  #1376 (line in Coconut source)
    squares = unIO(A.generateArrayS(6, lambda i: IO(lambda: i**2)))  #1377 (line in Coconut source)
    assert A.toList(squares) == [0, 1, 4, 9, 16, 25]  #1378 (line in Coconut source)
    changed = unIO(  #1379 (line in Coconut source)
        A.withMArrayS_(  #1380 (line in Coconut source)
            squares,  #1381 (line in Coconut source)
            lambda marr: A.forPrimM(  #1382 (line in Coconut source)
                marr, lambda x: IO(lambda: x + 1))))  #1383 (line in Coconut source)
    assert A.toList(changed) == [1, 2, 5, 10, 17, 26]  #1387 (line in Coconut source)
    assert A.toList(squares) == [0, 1, 4, 9, 16, 25]  #1388 (line in Coconut source)
    if TYPE_CHECKING:  #1389 (line in Coconut source)
        _coconut_lambda_15 = (lambda _coconut_lambda_arg_0: ([(IO(lambda: (a, (b, a + b)))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1390 (line in Coconut source)
    else:  #1389 (line in Coconut source)
        @_coconut_tco  #1389 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1389 (line in Coconut source)
        def _coconut_lambda_15(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1389 (line in Coconut source)
            if TYPE_CHECKING:  #1389 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #1389 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #1389 (line in Coconut source)
                a = _coconut.unmatched  #1390 (line in Coconut source)
                b = _coconut.unmatched  #1390 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1390 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1389 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #1389 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[0]  #1389 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #1389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #1389 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_15[0]  #1389 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_15[1]  #1389 (line in Coconut source)
            if _coconut_match_kwargs:  #1389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #1389 (line in Coconut source)
            a = _coconut_match_set_name_a  #1389 (line in Coconut source)
            b = _coconut_match_set_name_b  #1389 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #1389 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1389 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: (a, (b, a + b)))  #1390 (line in Coconut source)

    last, fibonacci = unIO(  #1389 (line in Coconut source)
        A.unfoldrPrimM(10, (((lambda _coconut_lambda_arg_0: ([(IO(lambda: (a, (b, a + b)))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_15)), (0, 1)))  #1390 (line in Coconut source)
    assert last == (55, 89) and A.toList(fibonacci) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]  #1392 (line in Coconut source)
    if TYPE_CHECKING:  #1393 (line in Coconut source)
        _coconut_lambda_16 = (lambda _coconut_lambda_arg_0: ([(IO(lambda: ((b, a + b), a))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1394 (line in Coconut source)
    else:  #1393 (line in Coconut source)
        @_coconut_tco  #1393 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1393 (line in Coconut source)
        def _coconut_lambda_16(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1393 (line in Coconut source)
            if TYPE_CHECKING:  #1393 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #1393 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #1393 (line in Coconut source)
                a = _coconut.unmatched  #1394 (line in Coconut source)
                b = _coconut.unmatched  #1394 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1394 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1393 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1393 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #1393 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #1393 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #1393 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #1393 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_16[0]  #1393 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_16[1]  #1393 (line in Coconut source)
            if _coconut_match_kwargs:  #1393 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #1393 (line in Coconut source)
            a = _coconut_match_set_name_a  #1393 (line in Coconut source)
            b = _coconut_match_set_name_b  #1393 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #1393 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1393 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: ((b, a + b), a))  #1394 (line in Coconut source)

    backwards = unIO(  #1393 (line in Coconut source)
        A.unfoldlPrimM_(10, (((lambda _coconut_lambda_arg_0: ([(IO(lambda: ((b, a + b), a))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_16)), (0, 1)))  #1394 (line in Coconut source)
    assert A.toList(backwards) == A.toList(fibonacci)[::-1]  #1396 (line in Coconut source)



def test_partitioning():  #1399 (line in Coconut source)
    marr = unIO(A.thaw(A.fromList(A.Seq(), [2, 1, 50, 10, 20, 8])))  #1400 (line in Coconut source)
    assert (  #1401 (line in Coconut source)
        unIO(A.unstablePartitionM(marr, lambda x: (asTypeOf)(pure(x <= 10), IO(lambda: True))))  #1402 (line in Coconut source)
        == 4)  #1403 (line in Coconut source)
    assert A.toList(unIO(A.freezeS(marr))) == [2, 1, 8, 10, 20, 50]  #1405 (line in Coconut source)



@do  #1408 (line in Coconut source)
@_coconut_lazy_annotated  #1409 (line in Coconut source)
async def sieve(n: int) -> IO[A.Array[int, bool]]:  #1409 (line in Coconut source)
    marr = await A.newMArray(n, True)  #1410 (line in Coconut source)
    await A.write_(marr, 0, False)  #1411 (line in Coconut source)
    await A.write_(marr, 1, False)  #1412 (line in Coconut source)
    await A.forM_(A.range(A.Seq(), 2, math.isqrt(n) + 1), lambda i: (  #1413 (line in Coconut source)
        A.forM_(A.rangeStep_(A.Seq(), i * i, i, n), lambda j: A.write_(marr, j, False))))  #1414 (line in Coconut source)
    return A.freezeS(marr)  #1416 (line in Coconut source)



def test_do_block():  #1419 (line in Coconut source)
    primes = V.simapMaybe(lambda i, prime: Just(i) if prime else nothing, unIO(sieve(50)))  #1420 (line in Coconut source)
    assert V.stoList(primes) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]  #1421 (line in Coconut source)


# The rest:



def test_sorting():  #1427 (line in Coconut source)
    xs = A.fromList(A.Seq(), [3, 1, 2, 3])  #1428 (line in Coconut source)
    assert A.toList(A.quicksort(xs)) == [1, 2, 3, 3]  #1429 (line in Coconut source)
    assert A.toList(A.quicksortBy(lambda a, b: compare(b, a), xs)) == [3, 3, 2, 1]  #1430 (line in Coconut source)



def test_transform():  #1433 (line in Coconut source)
    # Each element next to itself, from the array's size:
    wide = A.transform_(  #1435 (line in Coconut source)
        lambda sz: (A.Sz(tuple(sz)[0], tuple(sz)[1] * 2), 2),  #1436 (line in Coconut source)
        lambda k, get, ix: get((ix[0], ix[1] // k)),  #1437 (line in Coconut source)
        SIX)  #1438 (line in Coconut source)
    assert A.toLists(wide) == [[1, 1, 2, 2, 3, 3], [4, 4, 5, 5, 6, 6]]  #1440 (line in Coconut source)
    assert A.flatten(SIX).size == A.Sz(6)  #1441 (line in Coconut source)
    assert A.concat_(1, []).size.totalElem == 0  #1442 (line in Coconut source)
    before, part, after = A.splitExtract_(1, 1, 1, SIX)  #1443 (line in Coconut source)
    assert [A.toLists(before), A.toLists(part), A.toLists(after)] == [  #1444 (line in Coconut source)
        [[1,], [4,]], [[2,], [5,]], [[3,], [6,]]]  #1445 (line in Coconut source)



def test_streams():  #1449 (line in Coconut source)
    assert V.stoList(V.stake(5, V.sfilter(lambda x: x % 3 == 0, V.siterate((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1)))) == [  #1450 (line in Coconut source)
        3,  #1451 (line in Coconut source)
        6,  #1452 (line in Coconut source)
        9,  #1453 (line in Coconut source)
        12,  #1454 (line in Coconut source)
        15]  #1455 (line in Coconut source)
    with contextlib.redirect_stdout(io.StringIO()) as out:  #1457 (line in Coconut source)
        squares = unIO(V.sunfoldrNM(  #1458 (line in Coconut source)
            6,  #1459 (line in Coconut source)
            lambda i: (seqM)(print(i), pure(Just((i * i, i + 1)) if i < 15 else nothing)),  #1460 (line in Coconut source)
            10))  #1461 (line in Coconut source)
    assert V.stoList(squares) == [100, 121, 144, 169, 196]  #1463 (line in Coconut source)
    assert out.getvalue() == "10\n11\n12\n13\n14\n15\n"  #1464 (line in Coconut source)
    assert V.stoList(V.szipWith3(lambda a, b, c: a + b * c, FEW, NUMBERS, FEW)) == [  #1465 (line in Coconut source)
        110,  #1466 (line in Coconut source)
        20,  #1467 (line in Coconut source)
        4970,  #1468 (line in Coconut source)
        18]  #1469 (line in Coconut source)
    assert V.sfoldlM(lambda acc, x: Just(acc + x), 0, FEW) == Just(88)  #1471 (line in Coconut source)
    assert V.sfoldl1_(max, FEW) == 70  #1472 (line in Coconut source)
    assert V.stoList(V.scatMaybes(V.sfromList([Just(1), nothing, Just(0)]))) == [1, 0]  #1473 (line in Coconut source)
    assert (bind)(V.smapM(lambda x: Just(x + 1), FEW), (V.headM)) == Just(11)  #1474 (line in Coconut source)
    assert A.toList(V.takeWhile((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())), A.fromList(A.Seq(), [10, 5, 3, 7]))) == [10, 5]  #1475 (line in Coconut source)
    assert A.toList(V.dropWhile((_coconut_complex_partial(_coconut.operator.gt, {1: 4}, 2, ())), A.fromList(A.Seq(), [10, 5, 3, 7]))) == [3, 7]  #1476 (line in Coconut source)
    assert (asTypeOf)(V.unconsM(UP), nothing) == Just((0, V.tail_(UP)))  #1477 (line in Coconut source)



def test_indices():  #1480 (line in Coconut source)
    assert A.handleBorderIndex(A.Fill(100), A.Sz(2, 3), ident, (2, 3)) == 100  #1481 (line in Coconut source)
    assert A.handleBorderIndex(A.Wrap(), A.Sz(2, 3), ident, (2, 3)) == (0, 0)  #1482 (line in Coconut source)
    assert A.handleBorderIndex(A.Edge(), A.Sz(2, 3), ident, (2, 3)) == (1, 2)  #1483 (line in Coconut source)
    ix = (2, 3, 4, 5)  #1484 (line in Coconut source)
    assert (A.headDim(ix), A.tailDim(ix), A.lastDim(ix), A.initDim(ix)) == (  #1485 (line in Coconut source)
        2,  #1486 (line in Coconut source)
        (3, 4, 5),  #1487 (line in Coconut source)
        5,  #1488 (line in Coconut source)
        (2, 3, 4))  #1489 (line in Coconut source)
    assert A.setDim_(ix, 3, 10) == (2, 10, 4, 5)  #1491 (line in Coconut source)
    assert A.getDim_(ix, 3) == 3  #1492 (line in Coconut source)
    assert A.modifyDim_(ix, 2, (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))) == (4, (2, 3, 14, 5))  #1493 (line in Coconut source)
    assert A.dropDim_(ix, 3) == (2, 4, 5)  #1494 (line in Coconut source)
    assert (asTypeOf)(A.dropDimM(ix, 6), nothing) == nothing  #1495 (line in Coconut source)
    assert A.pullOutDim_(ix, 3) == (3, (2, 4, 5))  #1496 (line in Coconut source)
    assert A.insertDim_(ix, 3, 10) == (2, 3, 10, 4, 5)  #1497 (line in Coconut source)
    assert A.insertDim_(ix, 5, 10) == (10, 2, 3, 4, 5)  #1498 (line in Coconut source)
    assert A.insertDim_(ix, 1, 10) == (2, 3, 4, 5, 10)  #1499 (line in Coconut source)
    assert A.isZeroSz(A.Sz(1, 0, 2))  #1500 (line in Coconut source)



@pytest.mark.parametrize("module", [A, V])  #1503 (line in Coconut source)
@_coconut_lazy_annotated  #1504 (line in Coconut source)
def test_exports(module: T.Any):  #1504 (line in Coconut source)
    assert len(set(module.__all__)) == len(module.__all__)  #1505 (line in Coconut source)
