#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf89a247

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Coerce.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Coerce: converting between a type and its newtypes, anywhere inside
a structure.

Haskell infers the target type of coerce; here it's passed first, as a
type (with type arguments to coerce inside containers and functions):
coerce(T.List[Sum[int]], [1, 2]) == [Sum(1), Sum(2)].
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
import collections.abc as _abc  #11 (line in Coconut source)

from prelude.util import unalias  #13 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.newtype import Wrapper  #15 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #16 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #19 (line in Coconut source)
    return T.get_origin(tp) or tp  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #19 (line in Coconut source)


def _unknown(tp: T.Any) -> bool:  #22 (line in Coconut source)
    return tp is T.Any or tp is object or (isinstance)(tp, T.TypeVar)  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #22 (line in Coconut source)


def _is(x: T.Any, tp: T.Any) -> bool:  #26 (line in Coconut source)
    return (isinstance)(_origin(tp), type) and (isinstance)(x, _origin(tp))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is)  #26 (line in Coconut source)


def _newtype(tp: T.Any) -> bool:  #30 (line in Coconut source)
    return (isinstance)(_origin(tp), type) and (issubclass)(_origin(tp), Wrapper)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newtype)  #30 (line in Coconut source)


def _function_type(tp: T.Any) -> bool:  #34 (line in Coconut source)
    return _origin(tp) is _abc.Callable  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_type)  #34 (line in Coconut source)


def _fixed_tuple(tp: T.Any) -> bool:  #37 (line in Coconut source)
    return _origin(tp) is tuple and T.get_args(tp)[-1:] != (...,)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed_tuple)  #37 (line in Coconut source)


def _mapping_type(tp: T.Any) -> bool:  #40 (line in Coconut source)
    return (isinstance)(_origin(tp), type) and (issubclass)(_origin(tp), _abc.Mapping)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_type)  #40 (line in Coconut source)


def _binary(tp: T.Any) -> bool:  #44 (line in Coconut source)
    return len(T.get_args(tp)) == 2 and T.get_args(tp)[-1] is not ...  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _substitute(hint: T.Any, subst: T.Dict[T.Any, T.Any]) -> T.Any:  #47 (line in Coconut source)
    """hint with its type variables replaced as subst says."""  #48 (line in Coconut source)
    params = getattr(hint, "__parameters__", ())  #49 (line in Coconut source)
    if (isinstance)(hint, T.TypeVar):  #50 (line in Coconut source)
        return _coconut_tail_call_of(subst.get)(hint, hint)  #50 (line in Coconut source)
    if params:  #50 (line in Coconut source)
        return hint[(tuple)((map)(lambda p: subst.get(p, p), params))]  #50 (line in Coconut source)
    return hint  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_substitute)  #47 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _field_type(tp: T.Any) -> T.Any:  #55 (line in Coconut source)
    """The type of the field of the newtype tp (with tp's type arguments filled in)."""  #56 (line in Coconut source)
    cls = _origin(tp)  #57 (line in Coconut source)
    params = getattr(cls, "__parameters__", ())  #58 (line in Coconut source)
    hint = ((_coconut_complex_partial(next, {1: T.Any}, 2, ()))((iter)(safe_call(T.get_type_hints, cls).result_or({}).values())))  #59 (line in Coconut source)
    if params:  #64 (line in Coconut source)
        return _coconut_tail_call_of(_substitute)(hint, (dict)(zip(params, T.get_args(tp))))  #64 (line in Coconut source)
    if len(T.get_args(tp)) == 1 and _unknown(hint):  #64 (line in Coconut source)
        return T.get_args(tp)[0]  #64 (line in Coconut source)
    return hint  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_type)  #55 (line in Coconut source)


def _coerced_function(tp: T.Any, func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #72 (line in Coconut source)
    """func with its arguments coerced to its own annotations and its result to tp's."""  #73 (line in Coconut source)
    *_, result = T.get_args(tp) or (T.Any,)  #74 (line in Coconut source)
    hints = safe_call(T.get_type_hints, func).result_or({})  #75 (line in Coconut source)
    params = (lambda c: c.co_varnames[:c.co_argcount] if c is not None else ())(getattr(func, "__code__", None))  #76 (line in Coconut source)
    arg_types = ((tuple)((map)(_coconut_complex_partial(hints.get, {1: T.Any}, 2, ()), params)))  #77 (line in Coconut source)
    return lambda *args: coerce(result, func(*(coerce(t, a) for t, a in zip(arg_types, args)), *args[len(arg_types):]))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coerced_function)  #72 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def coerce(tp: T.Any, x: T.Any) -> T.Any:  #85 (line in Coconut source)
        """
    coerce :: Coercible a b => a -> b
    -- coerce(tp, x) converts x to the type tp by wrapping and unwrapping
    --  newtypes (Wrapper subclasses like Sum, Down, or Identity), inside
    --  tuples, lists, Maybes, Eithers, Map values, and the arguments and
    --  results of functions, as far as tp's type arguments say:
    --  coerce(Sum[int], 3) == Sum(3), coerce(int, Sum(3)) == 3, and
    --  coerce(T.Tuple[int, Sum[int]], (1, 2)) == (1, Sum(2))
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #94 (line in Coconut source)
    def coerce(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    coerce :: Coercible a b => a -> b
    -- coerce(tp, x) converts x to the type tp by wrapping and unwrapping
    --  newtypes (Wrapper subclasses like Sum, Down, or Identity), inside
    --  tuples, lists, Maybes, Eithers, Map values, and the arguments and
    --  results of functions, as far as tp's type arguments say:
    --  coerce(Sum[int], 3) == Sum(3), coerce(int, Sum(3)) == 3, and
    --  coerce(T.Tuple[int, Sum[int]], (1, 2)) == (1, Sum(2))
    """  #85 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #85 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #85 (line in Coconut source)
        while True:  #85 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #85 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #85 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    tp = _coconut_sentinel  #96 (line in Coconut source)
                    x = _coconut_sentinel  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #96 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_0  #96 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #96 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #96 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #96 (line in Coconut source)
                        x = _coconut_match_set_name_x  #96 (line in Coconut source)
                if _coconut_match_check_0 and not (unalias(tp) is not tp):  #96 (line in Coconut source)
                    _coconut_match_check_0 = False  #96 (line in Coconut source)

                if _coconut_match_check_0:  #96 (line in Coconut source)

                        if TYPE_CHECKING:  #96 (line in Coconut source)
                            assert unalias(tp) is not tp  #96 (line in Coconut source)
                        try:  #96 (line in Coconut source)
                            _coconut_tre_check_0 = coerce is _coconut_recursive_func_0  #96 (line in Coconut source)
                        except _coconut.NameError:  #96 (line in Coconut source)
                            _coconut_tre_check_0 = False  #96 (line in Coconut source)
                        if _coconut_tre_check_0:  #96 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), x)  #96 (line in Coconut source)
                            continue  #96 (line in Coconut source)
                        else:  #96 (line in Coconut source)
                            return _coconut_tail_call_of(coerce)(unalias(tp), x)  #96 (line in Coconut source)


            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                    tp = _coconut_sentinel  #97 (line in Coconut source)
                    x = _coconut_sentinel  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #97 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                    if (_unknown)(_coconut_match_temp_2):  #97 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_2  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #97 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #97 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #97 (line in Coconut source)
                        x = _coconut_match_set_name_x  #97 (line in Coconut source)

                if _coconut_match_check_0:  #97 (line in Coconut source)

                        return x  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                    tp = _coconut_sentinel  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #98 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                    if (_newtype)(_coconut_match_temp_4):  #98 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #98 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #98 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #98 (line in Coconut source)
                        x = _coconut_match_set_name_x  #98 (line in Coconut source)
                if _coconut_match_check_0 and not (not _is(x, tp)):  #98 (line in Coconut source)
                    _coconut_match_check_0 = False  #98 (line in Coconut source)

                if _coconut_match_check_0:  #98 (line in Coconut source)

                        if TYPE_CHECKING:  #98 (line in Coconut source)
                            assert not _is(x, tp)  #98 (line in Coconut source)
                        return _coconut_tail_call_of(_origin(tp))(coerce(_field_type(tp), x))  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                    tp = _coconut_sentinel  #99 (line in Coconut source)
                    x = _coconut_sentinel  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #99 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Wrapper):  #99 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_6  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #99 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #99 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #99 (line in Coconut source)
                        x = _coconut_match_set_name_x  #99 (line in Coconut source)
                if _coconut_match_check_0 and not (not _is(x, tp)):  #99 (line in Coconut source)
                    _coconut_match_check_0 = False  #99 (line in Coconut source)

                if _coconut_match_check_0:  #99 (line in Coconut source)

                        if TYPE_CHECKING:  #99 (line in Coconut source)
                            assert not _is(x, tp)  #99 (line in Coconut source)
                        try:  #99 (line in Coconut source)
                            _coconut_tre_check_0 = coerce is _coconut_recursive_func_0  #99 (line in Coconut source)
                        except _coconut.NameError:  #99 (line in Coconut source)
                            _coconut_tre_check_0 = False  #99 (line in Coconut source)
                        if _coconut_tre_check_0:  #99 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(tp, x.unwrap())  #99 (line in Coconut source)
                            continue  #99 (line in Coconut source)
                        else:  #99 (line in Coconut source)
                            return _coconut_tail_call_of(coerce)(tp, x.unwrap())  #99 (line in Coconut source)


            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                    tp = _coconut_sentinel  #100 (line in Coconut source)
                    func = _coconut_sentinel  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #100 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #100 (line in Coconut source)
                    if ((_function_type)(_coconut_match_temp_8)) and ((callable)(_coconut_match_temp_9)):  #100 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_8  #100 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #100 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #100 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #100 (line in Coconut source)
                        func = _coconut_match_set_name_func  #100 (line in Coconut source)

                if _coconut_match_check_0:  #100 (line in Coconut source)

                        return _coconut_tail_call_of(_coerced_function)(tp, func)  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                    tp = _coconut_sentinel  #101 (line in Coconut source)
                    xs = _coconut_sentinel  #101 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #101 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #101 (line in Coconut source)
                    if (_fixed_tuple)(_coconut_match_temp_10):  #101 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_10  #101 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_11  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #101 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #101 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #101 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #101 (line in Coconut source)

                if _coconut_match_check_0:  #101 (line in Coconut source)

                        return ((tuple)((starmap)(coerce, zip(T.get_args(tp), xs))))  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                    tp = _coconut_sentinel  #106 (line in Coconut source)
                    m = _coconut_sentinel  #106 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #106 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #106 (line in Coconut source)
                    if (_mapping_type)(_coconut_match_temp_12):  #106 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_12  #106 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #106 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #106 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #106 (line in Coconut source)
                        m = _coconut_match_set_name_m  #106 (line in Coconut source)

                if _coconut_match_check_0:  #106 (line in Coconut source)

                        if T.get_args(tp):  #106 (line in Coconut source)
                            return _coconut_tail_call_of(fmap)(_coconut_partial(coerce, T.get_args(tp)[-1]), m)  #106 (line in Coconut source)
                        return m  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                if TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                    tp = _coconut_sentinel  #107 (line in Coconut source)
                    x = _coconut_sentinel  #107 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #107 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                    if (_binary)(_coconut_match_temp_14):  #107 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_14  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #107 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #107 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #107 (line in Coconut source)
                        x = _coconut_match_set_name_x  #107 (line in Coconut source)

                if _coconut_match_check_0:  #107 (line in Coconut source)

                        return _coconut_tail_call_of(bimap)(_coconut_partial(coerce, T.get_args(tp)[0]), _coconut_partial(coerce, T.get_args(tp)[1]), x)  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                    tp = _coconut_sentinel  #108 (line in Coconut source)
                    x = _coconut_sentinel  #108 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #108 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                    if (T.get_args)(_coconut_match_temp_16):  #108 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_16  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #108 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #108 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #108 (line in Coconut source)
                        x = _coconut_match_set_name_x  #108 (line in Coconut source)

                if _coconut_match_check_0:  #108 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(_coconut_partial(coerce, T.get_args(tp)[0]), x)  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)

                if _coconut_match_check_0:  #109 (line in Coconut source)

                        return x  #109 (line in Coconut source)



            if _coconut_match_check_0 is False:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def coerce:', _coconut_match_args)  #85 (line in Coconut source)
            return None  #85 (line in Coconut source)

    _coconut_recursive_func_0 = coerce  #85 (line in Coconut source)



__all__ = ["coerce",]  #112 (line in Coconut source)
