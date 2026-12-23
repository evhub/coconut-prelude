#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd6b4f34

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Numeric/RootFinding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.RootFinding (the math-functions package): where a function of a float
is 0.

    ridders(RiddersParam(), (0, 2), x => x * x - 2)               # Root(1.414...)
    newtonRaphson(NewtonParam(), (0, 1, 2), x => (x * x - 2, 2 * x))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import math as _math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.util import deriving  #14 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import eqRelErr  #15 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import within  #15 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_epsilon  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Root: 'Root[_coconut.typing.Any]'  #19 (line in Coconut source)
class _coconut_union_Root(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    """
    data Root a = NotBracketed | SearchFailed | Root a
    -- the function has the same sign at both ends, it took too many steps, or
    --  it's this. (Found is Haskell's Root, whose name is the type's here.)
    """  #24 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Root[_coconut.typing.Any]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Root[_coconut.typing.Any]]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('NotBracketed', 'SearchFailed', 'Found')  #19 (line in Coconut source)

    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Root[_coconut_typevar_B_0]:  #31 (line in Coconut source)
        return Found(x)  #31 (line in Coconut source)


    if TYPE_CHECKING:  #33 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Root[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #33 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #33 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #35 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #35 (line in Coconut source)
                    x = _coconut_sentinel  #35 (line in Coconut source)
                    func = _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Found):  #35 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Found, 'Found', 1)  #35 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #35 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #35 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)
                    func = _coconut_match_set_name_func  #35 (line in Coconut source)

                    return Found(func(x))  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #36 (line in Coconut source)
                    r = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #36 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    r = _coconut_match_set_name_r  #36 (line in Coconut source)

                    return r  #36 (line in Coconut source)


            if _coconut_match_check_0 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




    if TYPE_CHECKING:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Root[_coconut_typevar_B_2]]) -> Root[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #39 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
            if not _coconut_match_check_1:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #40 (line in Coconut source)
                    x = _coconut_sentinel  #40 (line in Coconut source)
                    func = _coconut_sentinel  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Found):  #40 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Found, 'Found', 1)  #40 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #40 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_1 = True  #40 (line in Coconut source)
                if _coconut_match_check_1:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)
                    func = _coconut_match_set_name_func  #40 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #40 (line in Coconut source)

            if not _coconut_match_check_1:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #41 (line in Coconut source)
                    r = _coconut_sentinel  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)
                    r = _coconut_match_set_name_r  #41 (line in Coconut source)

                    return r  #41 (line in Coconut source)


            if _coconut_match_check_1 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




    @staticmethod  #43 (line in Coconut source)
    def __empty__() -> Root[T.Any]:  #44 (line in Coconut source)
        return NotBracketed()  #44 (line in Coconut source)


    if TYPE_CHECKING:  #46 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]], other: Root[_coconut_typevar_A_0]) -> Root[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Root[_coconut_typevar_A_0]', "return": 'Root[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #46 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not _coconut_match_check_2:  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #48 (line in Coconut source)
                    r = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Found):  #48 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_args[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_2 = True  #48 (line in Coconut source)
                if _coconut_match_check_2:  #48 (line in Coconut source)
                    r = _coconut_match_set_name_r  #48 (line in Coconut source)

                    return r  #48 (line in Coconut source)

            if not _coconut_match_check_2:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #49 (line in Coconut source)
                    r = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #49 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Found):  #49 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_6  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_2 = True  #49 (line in Coconut source)
                if _coconut_match_check_2:  #49 (line in Coconut source)
                    r = _coconut_match_set_name_r  #49 (line in Coconut source)

                    return r  #49 (line in Coconut source)

            if not _coconut_match_check_2:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #50 (line in Coconut source)
                    r = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, NotBracketed):  #50 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, NotBracketed, 'NotBracketed', 0)  #50 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_8  #50 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_2 = True  #50 (line in Coconut source)
                if _coconut_match_check_2:  #50 (line in Coconut source)
                    r = _coconut_match_set_name_r  #50 (line in Coconut source)

                    return r  #50 (line in Coconut source)

            if not _coconut_match_check_2:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #51 (line in Coconut source)
                    r = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("r" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_args[0]  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_2 = True  #51 (line in Coconut source)
                if _coconut_match_check_2:  #51 (line in Coconut source)
                    r = _coconut_match_set_name_r  #51 (line in Coconut source)

                    return r  #51 (line in Coconut source)


            if _coconut_match_check_2 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    def __toList__(self: _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return [self.x,] if (isinstance)(self, Found) else []  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Root'))(_coconut_union_Root)  #19 (line in Coconut source)
class NotBracketed(_coconut_union_Root[_coconut_typevar_A_0], _coconut.collections.namedtuple("NotBracketed", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class SearchFailed(_coconut_union_Root[_coconut_typevar_A_0], _coconut.collections.namedtuple("SearchFailed", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('x',)  #27 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.typing.NamedTuple("Found", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class Found(_coconut_union_Root[_coconut_typevar_A_0], _coconut_data_fields_Found[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('x',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        x: _coconut_typevar_A_0  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #27 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Root = _coconut.typing.Union[NotBracketed[_coconut_typevar_A_0], SearchFailed[_coconut_typevar_A_0], Found[_coconut_typevar_A_0]]  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Root.__union_variants__ = (NotBracketed, SearchFailed, Found)  #19 (line in Coconut source)
    _coconut_union_Root.__union__ = _coconut_union_Root  #19 (line in Coconut source)
    Root = _coconut_union_Root  #19 (line in Coconut source)

deriving("Read")(Root)  #56 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def fromRoot(default: _coconut_typevar_A_1, r: Root[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #59 (line in Coconut source)
    """
    fromRoot :: a -> Root a -> a
    """  #62 (line in Coconut source)
    return r.x if (isinstance)(r, Found) else default  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRoot)  #59 (line in Coconut source)


class _coconut_union_Tolerance(_coconut.union_base):  #66 (line in Coconut source)
    """
    data Tolerance = RelTol Double | AbsTol Double
    -- how far apart two values can be, relatively or not
    """  #70 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RelTol], _coconut.typing.Type[AbsTol]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tolerance]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('RelTol', 'AbsTol')  #66 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tolerance'))(_coconut_union_Tolerance)  #66 (line in Coconut source)
class RelTol(_coconut_union_Tolerance, _coconut.typing.NamedTuple("RelTol", [("eps", 'float')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('eps',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        eps: float  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eps,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eps',))  #71 (line in Coconut source)
class AbsTol(_coconut_union_Tolerance, _coconut.typing.NamedTuple("AbsTol", [("tol", 'float')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('tol',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        tol: float  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tol,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tol',))  #72 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    Tolerance = RelTol | AbsTol  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_Tolerance.__union_variants__ = (RelTol, AbsTol)  #66 (line in Coconut source)
    _coconut_union_Tolerance.__union__ = _coconut_union_Tolerance  #66 (line in Coconut source)
    Tolerance = _coconut_union_Tolerance  #66 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def withinTolerance(tolerance: Tolerance, a: float, b: float) -> bool:  #75 (line in Coconut source)
        """
    withinTolerance :: Tolerance -> Double -> Double -> Bool
    -- a ulp apart always is
    """  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(tolerance: Tolerance, a: float, b: float) -> None:  #75 (line in Coconut source)
        if _coconut.isinstance(tolerance, RelTol) or _coconut.isinstance(tolerance, AbsTol):  #75 (line in Coconut source)
            pass  #75 (line in Coconut source)
        else:  #75 (line in Coconut source)
            _coconut.match_must_be_total(tolerance)  #75 (line in Coconut source)

else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('1 tolerance, a, b', {"tolerance": 'Tolerance', "a": 'float', "b": 'float', "return": 'bool'})  #79 (line in Coconut source)
    def withinTolerance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """
    withinTolerance :: Tolerance -> Double -> Double -> Bool
    -- a ulp apart always is
    """  #75 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_3:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #81 (line in Coconut source)
                a = _coconut_sentinel  #81 (line in Coconut source)
                b = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #81 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #81 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_10  #81 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_11  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_3 = True  #81 (line in Coconut source)
            if _coconut_match_check_3:  #81 (line in Coconut source)
                a = _coconut_match_set_name_a  #81 (line in Coconut source)
                b = _coconut_match_set_name_b  #81 (line in Coconut source)
                if within(1, a, b):  #81 (line in Coconut source)

                    return True  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_3 = False  #81 (line in Coconut source)

        if not _coconut_match_check_3:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_eps = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #82 (line in Coconut source)
                eps = _coconut_sentinel  #82 (line in Coconut source)
                a = _coconut_sentinel  #82 (line in Coconut source)
                b = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #82 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, RelTol):  #82 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is RelTol and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, RelTol, 'RelTol', 1)  #82 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #82 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_14  #82 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_eps = _coconut_match_temp_15[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_3 = True  #82 (line in Coconut source)
            if _coconut_match_check_3:  #82 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #82 (line in Coconut source)
                a = _coconut_match_set_name_a  #82 (line in Coconut source)
                b = _coconut_match_set_name_b  #82 (line in Coconut source)

                return _coconut_tail_call_of(eqRelErr)(eps, a, b)  #82 (line in Coconut source)

        if not _coconut_match_check_3:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                _coconut_match_set_name_tol = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #83 (line in Coconut source)
                tol = _coconut_sentinel  #83 (line in Coconut source)
                a = _coconut_sentinel  #83 (line in Coconut source)
                b = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #83 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AbsTol):  #83 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is AbsTol and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, AbsTol, 'AbsTol', 1)  #83 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_17  #83 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_18  #83 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_tol = _coconut_match_temp_19[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_3 = True  #83 (line in Coconut source)
            if _coconut_match_check_3:  #83 (line in Coconut source)
                tol = _coconut_match_set_name_tol  #83 (line in Coconut source)
                a = _coconut_match_set_name_a  #83 (line in Coconut source)
                b = _coconut_match_set_name_b  #83 (line in Coconut source)

                return abs(a - b) < tol  #83 (line in Coconut source)



        if _coconut_match_check_3 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withinTolerance:', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




@_coconut_tco  #86 (line in Coconut source)
def matchRoot(tolerance: Tolerance, step: T.Any) -> Maybe[Root[float]]:  #86 (line in Coconut source)
    """
    matchRoot :: IterationStep a => Tolerance -> a -> Maybe (Root Double)
    -- whether a step is the last one, overridden by the __matchRoot__ method
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(step.__matchRoot__)(tolerance)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchRoot)  #86 (line in Coconut source)


def findRoot(maxSteps: int, tolerance: Tolerance, steps: _coconut.typing.Iterable[T.Any]) -> Root[float]:  #94 (line in Coconut source)
    """
    findRoot :: IterationStep a => Int -> Tolerance -> [a] -> Root Double
    """  #97 (line in Coconut source)
    return next((r.x for r in map(_coconut_partial(matchRoot, tolerance), _coconut_iter_getitem((steps), (_coconut.slice(None, maxSteps)))) if (isinstance)(r, Just)), SearchFailed())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findRoot)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _halfway(tolerance: Tolerance, a: float, b: float) -> Maybe[Root[float]]:  #101 (line in Coconut source)
    if withinTolerance(tolerance, a, b):  #102 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Found((a + b) / 2))  #102 (line in Coconut source)
    return nothing  #102 (line in Coconut source)


# Ridders' method:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_halfway)  #101 (line in Coconut source)


class RiddersParam(_coconut.typing.NamedTuple("RiddersParam", [("riddersMaxIter", 'int'), ("riddersTol", 'Tolerance')])):  #108 (line in Coconut source)
    """
    data RiddersParam = RiddersParam {riddersMaxIter :: Int, riddersTol :: Tolerance}
    """  #111 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('riddersMaxIter', 'riddersTol')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        riddersMaxIter: int  #108 (line in Coconut source)
        riddersTol: Tolerance  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (riddersMaxIter, riddersTol,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    def __new__(cls, riddersMaxIter: int=100, riddersTol: Tolerance=RelTol(4 * m_epsilon)):  #108 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (riddersMaxIter, riddersTol))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #108 (line in Coconut source)
        _field_defaults = {"riddersMaxIter": __new__.__defaults__[0], "riddersTol": __new__.__defaults__[1]}  #108 (line in Coconut source)

    @staticmethod  #112 (line in Coconut source)
    def __def__() -> RiddersParam:  #113 (line in Coconut source)
        return RiddersParam()  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('riddersMaxIter', 'riddersTol'))  #113 (line in Coconut source)

class _coconut_union_RiddersStep(_coconut.union_base):  #116 (line in Coconut source)
    """
    data RiddersStep = RiddersStep Double Double | RiddersBisect Double Double | RiddersRoot Double | RiddersNoBracket
    -- where the root is between after a step, or the root. (RiddersInterval is
    --  Haskell's constructor RiddersStep.)
    """  #121 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RiddersInterval], _coconut.typing.Type[RiddersBisect], _coconut.typing.Type[RiddersRoot], _coconut.typing.Type[RiddersNoBracket]], ...]]'  #116 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RiddersStep]]'  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        _coconut_union_variants = ('RiddersInterval', 'RiddersBisect', 'RiddersRoot', 'RiddersNoBracket')  #116 (line in Coconut source)

    if TYPE_CHECKING:  #128 (line in Coconut source)
        @_coconut_tco  #128 (line in Coconut source)
        def __matchRoot__(self: RiddersStep, tolerance: Tolerance) -> Maybe[Root[float]]:  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #128 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: RiddersStep, tolerance: Tolerance) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)
            if _coconut.isinstance(self, RiddersRoot) or _coconut.isinstance(self, RiddersNoBracket) or _coconut.isinstance(self, RiddersInterval) or _coconut.isinstance(self, RiddersBisect):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(self)  #128 (line in Coconut source)

    else:  #128 (line in Coconut source)
        @_coconut_tco  #128 (line in Coconut source)
        @_coconut_match_params('1 self, tolerance', {"tolerance": 'Tolerance', "return": 'Maybe[Root[float]]'}, classdict=_coconut.locals())  #129 (line in Coconut source)
        def __matchRoot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #128 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #128 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #128 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
            if not _coconut_match_check_4:  #130 (line in Coconut source)
                if TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                    x = _coconut_sentinel  #130 (line in Coconut source)
                if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, RiddersRoot):  #130 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is RiddersRoot and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, RiddersRoot, 'RiddersRoot', 1)  #130 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_4 = True  #130 (line in Coconut source)
                if _coconut_match_check_4:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Found(x))  #130 (line in Coconut source)

            if not _coconut_match_check_4:  #131 (line in Coconut source)
                if TYPE_CHECKING:  #131 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, RiddersNoBracket):  #131 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is RiddersNoBracket and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, RiddersNoBracket, 'RiddersNoBracket', 0)  #131 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_4 = True  #131 (line in Coconut source)
                if _coconut_match_check_4:  #131 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(NotBracketed())  #131 (line in Coconut source)

            if not _coconut_match_check_4:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
                if TYPE_CHECKING:  #132 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #132 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #132 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_sentinel  #132 (line in Coconut source)
                    a = _coconut_sentinel  #132 (line in Coconut source)
                    b = _coconut_sentinel  #132 (line in Coconut source)
                    tolerance = _coconut_sentinel  #132 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, RiddersInterval):  #132 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is RiddersInterval and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, RiddersInterval, 'RiddersInterval', 2)  #132 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_25  #132 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #132 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_26[0]  #132 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_26[1]  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_4 = True  #132 (line in Coconut source)
                if _coconut_match_check_4:  #132 (line in Coconut source)
                    a = _coconut_match_set_name_a  #132 (line in Coconut source)
                    b = _coconut_match_set_name_b  #132 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #132 (line in Coconut source)

                    return _coconut_tail_call_of(_halfway)(tolerance, a, b)  #132 (line in Coconut source)

            if not _coconut_match_check_4:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                if TYPE_CHECKING:  #133 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #133 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #133 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_sentinel  #133 (line in Coconut source)
                    a = _coconut_sentinel  #133 (line in Coconut source)
                    b = _coconut_sentinel  #133 (line in Coconut source)
                    tolerance = _coconut_sentinel  #133 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, RiddersBisect):  #133 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is RiddersBisect and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, RiddersBisect, 'RiddersBisect', 2)  #133 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_28  #133 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #133 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_29[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_29[1]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_4 = True  #133 (line in Coconut source)
                if _coconut_match_check_4:  #133 (line in Coconut source)
                    a = _coconut_match_set_name_a  #133 (line in Coconut source)
                    b = _coconut_match_set_name_b  #133 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #133 (line in Coconut source)

                    return _coconut_tail_call_of(_halfway)(tolerance, a, b)  #133 (line in Coconut source)



            if _coconut_match_check_4 is False:  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __matchRoot__:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #116 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RiddersStep'))(_coconut_union_RiddersStep)  #116 (line in Coconut source)
class RiddersInterval(_coconut_union_RiddersStep, _coconut.typing.NamedTuple("RiddersInterval", [("low", 'float'), ("high", 'float')]), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('low', 'high')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        low: float  #122 (line in Coconut source)
        high: float  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #122 (line in Coconut source)
class RiddersBisect(_coconut_union_RiddersStep, _coconut.typing.NamedTuple("RiddersBisect", [("low", 'float'), ("high", 'float')]), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('low', 'high')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        low: float  #123 (line in Coconut source)
        high: float  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #123 (line in Coconut source)
class RiddersRoot(_coconut_union_RiddersStep, _coconut.typing.NamedTuple("RiddersRoot", [("x", 'float')]), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('x',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        x: float  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #124 (line in Coconut source)
class RiddersNoBracket(_coconut_union_RiddersStep, _coconut.collections.namedtuple("RiddersNoBracket", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    RiddersStep = RiddersInterval | RiddersBisect | RiddersRoot | RiddersNoBracket  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _coconut_union_RiddersStep.__union_variants__ = (RiddersInterval, RiddersBisect, RiddersRoot, RiddersNoBracket)  #116 (line in Coconut source)
    _coconut_union_RiddersStep.__union__ = _coconut_union_RiddersStep  #116 (line in Coconut source)
    RiddersStep = _coconut_union_RiddersStep  #116 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def ridders(p: RiddersParam, bracket: (_coconut.typing.Tuple[float, float]), func: _coconut.typing.Callable[[float], float]) -> Root[float]:  #136 (line in Coconut source)
    """
    ridders :: RiddersParam -> (Double, Double) -> (Double -> Double) -> Root Double
    -- a root between two numbers, where func has different signs
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(findRoot)(p.riddersMaxIter, p.riddersTol, riddersIterations(bracket, func))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ridders)  #136 (line in Coconut source)


def riddersIterations(bracket: (_coconut.typing.Tuple[float, float]), func: _coconut.typing.Callable[[float], float]) -> _coconut.typing.Iterable[RiddersStep]:  #144 (line in Coconut source)
    """
    riddersIterations :: (Double, Double) -> (Double -> Double) -> [RiddersStep]
    """  #147 (line in Coconut source)
    low, high = sorted(bracket)  #148 (line in Coconut source)
    f_low, f_high = func(low), func(high)  #149 (line in Coconut source)
    if f_low == 0:  #150 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: RiddersRoot(low),))  #151 (line in Coconut source)
    elif f_high == 0:  #152 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: RiddersRoot(high),))  #153 (line in Coconut source)
    elif f_low * f_high > 0:  #154 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: RiddersNoBracket(),))  #155 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: RiddersInterval(low, high),)), lambda: _ridders_from(func, low, f_low, high, f_high))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(riddersIterations)  #144 (line in Coconut source)


def _ridders_from(func: _coconut.typing.Callable[[float], float], a: float, fa: float, b: float, fb: float) -> _coconut.typing.Iterable[RiddersStep]:  #159 (line in Coconut source)
    m = (a + b) / 2  #160 (line in Coconut source)
    fm = func(m)  #161 (line in Coconut source)
    if fm == 0:  #162 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: RiddersRoot(m),))  #163 (line in Coconut source)
    n = m - _math.copysign(1.0, fb - fa) * (b - a) * 0.5 * fm / _math.sqrt(fm * fm - fa * fb)  #164 (line in Coconut source)
    fn = func(n)  #165 (line in Coconut source)
    if fn == 0:  #166 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: RiddersRoot(n),))  #167 (line in Coconut source)
    inside = a < n < b  #168 (line in Coconut source)
    x, fx, y, fy = (  #169 (line in Coconut source)
        ((a, fa, m, fm) if fm * fa < 0 else (m, fm, b, fb)) if not inside  #170 (line in Coconut source)
        else (*sorted([(n, fn), (m, fm)])[0], *sorted([(n, fn), (m, fm)])[1]) if fn * fm < 0  #171 (line in Coconut source)
        else (a, fa, n, fn) if fn * fa < 0  #172 (line in Coconut source)
        else (n, fn, b, fb))  #173 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (RiddersInterval if inside else RiddersBisect)(x, y),)), lambda: _ridders_from(func, x, fx, y, fy))))  #175 (line in Coconut source)


# Newton's method:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ridders_from)  #159 (line in Coconut source)


class NewtonParam(_coconut.typing.NamedTuple("NewtonParam", [("newtonMaxIter", 'int'), ("newtonTol", 'Tolerance')])):  #181 (line in Coconut source)
    """
    data NewtonParam = NewtonParam {newtonMaxIter :: Int, newtonTol :: Tolerance}
    """  #184 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('newtonMaxIter', 'newtonTol')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        newtonMaxIter: int  #181 (line in Coconut source)
        newtonTol: Tolerance  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newtonMaxIter, newtonTol,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    def __new__(cls, newtonMaxIter: int=50, newtonTol: Tolerance=RelTol(4 * m_epsilon)):  #181 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (newtonMaxIter, newtonTol))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #181 (line in Coconut source)
        _field_defaults = {"newtonMaxIter": __new__.__defaults__[0], "newtonTol": __new__.__defaults__[1]}  #181 (line in Coconut source)

    @staticmethod  #185 (line in Coconut source)
    def __def__() -> NewtonParam:  #186 (line in Coconut source)
        return NewtonParam()  #186 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newtonMaxIter', 'newtonTol'))  #186 (line in Coconut source)

class _coconut_union_NewtonStep(_coconut.union_base):  #189 (line in Coconut source)
    """
    data NewtonStep = NewtonStep Double Double | NewtonBisection Double Double | NewtonRoot Double | NewtonNoBracket
    -- where a step went from and to, or what the root is between after a
    --  bisection, or the root. (NewtonMove is Haskell's constructor NewtonStep.)
    """  #194 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NewtonMove], _coconut.typing.Type[NewtonBisection], _coconut.typing.Type[NewtonRoot], _coconut.typing.Type[NewtonNoBracket]], ...]]'  #189 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NewtonStep]]'  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        _coconut_union_variants = ('NewtonMove', 'NewtonBisection', 'NewtonRoot', 'NewtonNoBracket')  #189 (line in Coconut source)

    if TYPE_CHECKING:  #201 (line in Coconut source)
        @_coconut_tco  #201 (line in Coconut source)
        def __matchRoot__(self: NewtonStep, tolerance: Tolerance) -> Maybe[Root[float]]:  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #201 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: NewtonStep, tolerance: Tolerance) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #201 (line in Coconut source)
            if _coconut.isinstance(self, NewtonRoot) or _coconut.isinstance(self, NewtonNoBracket) or _coconut.isinstance(self, NewtonMove) or _coconut.isinstance(self, NewtonBisection):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(self)  #201 (line in Coconut source)

    else:  #201 (line in Coconut source)
        @_coconut_tco  #201 (line in Coconut source)
        @_coconut_match_params('1 self, tolerance', {"tolerance": 'Tolerance', "return": 'Maybe[Root[float]]'}, classdict=_coconut.locals())  #202 (line in Coconut source)
        def __matchRoot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #201 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #201 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #201 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
            if not _coconut_match_check_5:  #203 (line in Coconut source)
                if TYPE_CHECKING:  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
                    x = _coconut_sentinel  #203 (line in Coconut source)
                if _coconut_match_args_len == 2:  #203 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #203 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, NewtonRoot):  #203 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is NewtonRoot and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, NewtonRoot, 'NewtonRoot', 1)  #203 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #203 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #203 (line in Coconut source)
                            if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                _coconut_match_check_5 = True  #203 (line in Coconut source)
                if _coconut_match_check_5:  #203 (line in Coconut source)
                    x = _coconut_match_set_name_x  #203 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Found(x))  #203 (line in Coconut source)

            if not _coconut_match_check_5:  #204 (line in Coconut source)
                if TYPE_CHECKING:  #204 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                if _coconut_match_args_len == 2:  #204 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #204 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, NewtonNoBracket):  #204 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is NewtonNoBracket and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, NewtonNoBracket, 'NewtonNoBracket', 0)  #204 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #204 (line in Coconut source)
                            if not _coconut_match_kwargs:  #204 (line in Coconut source)
                                _coconut_match_check_5 = True  #204 (line in Coconut source)
                if _coconut_match_check_5:  #204 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(NotBracketed())  #204 (line in Coconut source)

            if not _coconut_match_check_5:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
                if TYPE_CHECKING:  #205 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #205 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_sentinel  #205 (line in Coconut source)
                    x = _coconut_sentinel  #205 (line in Coconut source)
                    y = _coconut_sentinel  #205 (line in Coconut source)
                    tolerance = _coconut_sentinel  #205 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #205 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #205 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, NewtonMove):  #205 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is NewtonMove and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, NewtonMove, 'NewtonMove', 2)  #205 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_35  #205 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #205 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #205 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_36[1]  #205 (line in Coconut source)
                            if not _coconut_match_kwargs:  #205 (line in Coconut source)
                                _coconut_match_check_5 = True  #205 (line in Coconut source)
                if _coconut_match_check_5:  #205 (line in Coconut source)
                    x = _coconut_match_set_name_x  #205 (line in Coconut source)
                    y = _coconut_match_set_name_y  #205 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #205 (line in Coconut source)

                    if withinTolerance(tolerance, x, y):  #205 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(Found(y))  #205 (line in Coconut source)
                    return nothing  #205 (line in Coconut source)

            if not _coconut_match_check_5:  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #206 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #206 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_sentinel  #206 (line in Coconut source)
                    a = _coconut_sentinel  #206 (line in Coconut source)
                    b = _coconut_sentinel  #206 (line in Coconut source)
                    tolerance = _coconut_sentinel  #206 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tolerance" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #206 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tolerance")  #206 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, NewtonBisection):  #206 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is NewtonBisection and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, NewtonBisection, 'NewtonBisection', 2)  #206 (line in Coconut source)
                        _coconut_match_set_name_tolerance = _coconut_match_temp_38  #206 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #206 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_39[0]  #206 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_39[1]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_5 = True  #206 (line in Coconut source)
                if _coconut_match_check_5:  #206 (line in Coconut source)
                    a = _coconut_match_set_name_a  #206 (line in Coconut source)
                    b = _coconut_match_set_name_b  #206 (line in Coconut source)
                    tolerance = _coconut_match_set_name_tolerance  #206 (line in Coconut source)

                    return _coconut_tail_call_of(_halfway)(tolerance, a, b)  #206 (line in Coconut source)



            if _coconut_match_check_5 is False:  #201 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __matchRoot__:', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #189 (line in Coconut source)
_coconut.class_named(_coconut_py_str('NewtonStep'))(_coconut_union_NewtonStep)  #189 (line in Coconut source)
class NewtonMove(_coconut_union_NewtonStep, _coconut.typing.NamedTuple("NewtonMove", [("start", 'float'), ("end", 'float')]), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('start', 'end')  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        start: float  #195 (line in Coconut source)
        end: float  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #195 (line in Coconut source)
class NewtonBisection(_coconut_union_NewtonStep, _coconut.typing.NamedTuple("NewtonBisection", [("low", 'float'), ("high", 'float')]), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ('low', 'high')  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        low: float  #196 (line in Coconut source)
        high: float  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #196 (line in Coconut source)
class NewtonRoot(_coconut_union_NewtonStep, _coconut.typing.NamedTuple("NewtonRoot", [("x", 'float')]), _coconut.union_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('x',)  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        x: float  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #197 (line in Coconut source)
class NewtonNoBracket(_coconut_union_NewtonStep, _coconut.collections.namedtuple("NewtonNoBracket", ()), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ()  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    NewtonStep = NewtonMove | NewtonBisection | NewtonRoot | NewtonNoBracket  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    _coconut_union_NewtonStep.__union_variants__ = (NewtonMove, NewtonBisection, NewtonRoot, NewtonNoBracket)  #189 (line in Coconut source)
    _coconut_union_NewtonStep.__union__ = _coconut_union_NewtonStep  #189 (line in Coconut source)
    NewtonStep = _coconut_union_NewtonStep  #189 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def newtonRaphson(p: NewtonParam, guess: (_coconut.typing.Tuple[float, float, float]), func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])]) -> Root[float]:  #209 (line in Coconut source)
    """
    newtonRaphson :: NewtonParam -> (Double, Double, Double) -> (Double -> (Double, Double)) -> Root Double
    -- a root between the first and last of three numbers, starting from the
    --  second, given a function and its derivative. It bisects where a step
    --  would go too far.
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(findRoot)(p.newtonMaxIter, p.newtonTol, newtonRaphsonIterations(guess, func))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtonRaphson)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def newtonRaphsonIterations(bracket: (_coconut.typing.Tuple[float, float, float]), func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])]) -> _coconut.typing.Iterable[NewtonStep]:  #219 (line in Coconut source)
    """
    newtonRaphsonIterations :: (Double, Double, Double) -> (Double -> (Double, Double)) -> [NewtonStep]
    """  #222 (line in Coconut source)
    low, guess, high = bracket  #223 (line in Coconut source)
    f_low, f_high = func(low)[0], func(high)[0]  #224 (line in Coconut source)
    start = guess if low <= guess <= high or high <= guess <= low else (low + high) / 2  #225 (line in Coconut source)
    if f_low == 0:  #226 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: NewtonRoot(low),))  #227 (line in Coconut source)
    elif f_high == 0:  #228 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: NewtonRoot(high),))  #229 (line in Coconut source)
    elif f_low * f_high > 0:  #230 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: NewtonNoBracket(),))  #231 (line in Coconut source)
    if f_low > 0:  #232 (line in Coconut source)
        return _coconut_tail_call_of(_newton_from)(func, high, start, low)  #232 (line in Coconut source)
    return _coconut_tail_call_of(_newton_from)(func, low, start, high)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newtonRaphsonIterations)  #219 (line in Coconut source)


def _newton_from(func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])], a: float, x: float, b: float) -> _coconut.typing.Iterable[NewtonStep]:  #235 (line in Coconut source)
    """Steps from x, where func is negative at a, and positive at b."""  #236 (line in Coconut source)
    f, slope = func(x)  #237 (line in Coconut source)
    if f == 0:  #238 (line in Coconut source)
        return _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: NewtonRoot(x),))  #239 (line in Coconut source)
    new_a, new_b = (a, x) if f > 0 else (x, b)  #240 (line in Coconut source)
    y = x - f / slope if slope != 0 else _math.nan  #241 (line in Coconut source)
    if (y - a) * (y - b) < 0:  #242 (line in Coconut source)
        return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: NewtonMove(x, y),)), lambda: _newton_from(func, new_a, y, new_b))))  #243 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: NewtonBisection(new_a, new_b),)), lambda: _newton_from(func, new_a, (new_a + new_b) / 2, new_b))))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newton_from)  #235 (line in Coconut source)


__all__ = [  #247 (line in Coconut source)
    "Root",  #248 (line in Coconut source)
    "fromRoot",  #249 (line in Coconut source)
    "Tolerance",  #250 (line in Coconut source)
    "withinTolerance",  #251 (line in Coconut source)
    "matchRoot",  #252 (line in Coconut source)
    "findRoot",  #253 (line in Coconut source)
    "RiddersParam",  #254 (line in Coconut source)
    "RiddersStep",  #255 (line in Coconut source)
    "ridders",  #256 (line in Coconut source)
    "riddersIterations",  #257 (line in Coconut source)
    "NewtonParam",  #258 (line in Coconut source)
    "NewtonStep",  #259 (line in Coconut source)
    "newtonRaphson",  #260 (line in Coconut source)
    "newtonRaphsonIterations",  #261 (line in Coconut source)
    "NotBracketed",  #262 (line in Coconut source)
    "SearchFailed",  #263 (line in Coconut source)
    "Found",  #264 (line in Coconut source)
    "RelTol",  #265 (line in Coconut source)
    "AbsTol",  #266 (line in Coconut source)
    "RiddersInterval",  #267 (line in Coconut source)
    "RiddersBisect",  #268 (line in Coconut source)
    "RiddersRoot",  #269 (line in Coconut source)
    "RiddersNoBracket",  #270 (line in Coconut source)
    "NewtonMove",  #271 (line in Coconut source)
    "NewtonBisection",  #272 (line in Coconut source)
    "NewtonRoot",  #273 (line in Coconut source)
    "NewtonNoBracket"]  #274 (line in Coconut source)
