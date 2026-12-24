#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf49a889

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../prelude-source/util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Utilities for bridging Haskell's semantics and Python's: Haskell-style
(curried) function application and deriving clauses for data types.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)
import inspect as _inspect  #8 (line in Coconut source)

from prelude.base.deriving import _set_attr  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import constructors_of  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import deriving  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import derivingOrd  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import derivingBoundedEnum  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import readable_function  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import readable_infix_constructors  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import _union_of  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import _union_variants  # NOQA (re-exported)  #10 (line in Coconut source)


# Haskell-style function application:


def _arity(func: _coconut.typing.Callable[..., T.Any], args: T.Tuple[T.Any, ...], kwargs: T.Dict[str, T.Any]) -> _coconut.typing.Optional[int]:  #26 (line in Coconut source)
    """
    The number of the given positional args that func can take right now,
    if it's fewer than were given or func needs more than were given,
    or None if func should just be called with them.
    """  #31 (line in Coconut source)
    try:  #32 (line in Coconut source)
        sig = _inspect.signature(func)  #33 (line in Coconut source)
    except (TypeError, ValueError):  #34 (line in Coconut source)
        return None  #35 (line in Coconut source)
    params = (tuple)(sig.parameters.values())  #36 (line in Coconut source)
    if any((p.kind == p.VAR_POSITIONAL for p in params)):  #37 (line in Coconut source)
        return None  #38 (line in Coconut source)
    try:  #39 (line in Coconut source)
        sig.bind(*args, **kwargs)  #40 (line in Coconut source)
        return None  #41 (line in Coconut source)
    except TypeError:  #42 (line in Coconut source)
        pass  #43 (line in Coconut source)
    max_positional = (  #44 (line in Coconut source)
        (len)(  #48 (line in Coconut source)
        (tuple)(  #47 (line in Coconut source)
        (filter)(lambda p: p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD), params))))  #46 (line in Coconut source)
    if len(args) > max_positional:  #50 (line in Coconut source)
        return max_positional  #51 (line in Coconut source)
    try:  #52 (line in Coconut source)
        sig.bind_partial(*args, **kwargs)  #53 (line in Coconut source)
    except TypeError:  #54 (line in Coconut source)
        return None  #55 (line in Coconut source)
    return -1  # needs more arguments  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arity)  #26 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def of(func: _coconut.typing.Callable[..., T.Any], *args: T.Any, **kwargs: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    of :: (a -> b) -> a -> b
    -- of(func, *args, **kwargs) applies func to the given arguments as in
    --  Haskell function application: if func needs more arguments than it was
    --  given, the result is func partially applied to them (which you can keep
    --  applying with of), and if func takes fewer arguments than it was given,
    --  the leftover arguments are passed to the function func returns
    """  #67 (line in Coconut source)
    def _coconut_mock_0(func, *args, **kwargs):  # type: (...) -> _coconut.typing.Any  #59 (line in Coconut source)
        return (func, args, kwargs,)  #59 (line in Coconut source)
    while True:  #59 (line in Coconut source)
        n = _arity(func, args, kwargs)  #68 (line in Coconut source)
        if n is None:  #69 (line in Coconut source)
            return _coconut_tail_call_of(func)(*args, **kwargs)  #70 (line in Coconut source)
        if n < 0:  #71 (line in Coconut source)
            return curried(_coconut_partial(func, *args, **kwargs))  #72 (line in Coconut source)
        try:  #73 (line in Coconut source)
            _coconut_tre_check_0 = of is _coconut_recursive_func_0  #73 (line in Coconut source)
        except _coconut.NameError:  #73 (line in Coconut source)
            _coconut_tre_check_0 = False  #73 (line in Coconut source)
        if _coconut_tre_check_0:  #73 (line in Coconut source)
            (func, args, kwargs,) = _coconut_mock_0(func(*args[:n]), *args[n:], **kwargs)  #73 (line in Coconut source)
            continue  #73 (line in Coconut source)
        else:  #73 (line in Coconut source)
            return _coconut_tail_call_of(of)(func(*args[:n]), *args[n:], **kwargs)  #73 (line in Coconut source)
        return None  #59 (line in Coconut source)


_coconut_recursive_func_0 = of  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(of)  #59 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def or_builtin(builtin: _coconut_typevar_F_0) -> _coconut.typing.Callable[[T.Any], _coconut_typevar_F_0]:  #76 (line in Coconut source)
    """
    A decorator for a Haskell function with the name of a Python builtin,
    which leaves the calls that only the builtin takes, like min(xs) or
    min(xs, key=f), to the builtin, so that \"from prelude import *\" doesn't
    break ordinary Python code. (of and curried see the Haskell function's
    arguments, so they still apply it to one at a time.)
    """  #83 (line in Coconut source)

    def decorator(func: T.Any) -> T.Any:  #85 (line in Coconut source)
        arity = len(_inspect.signature(func).parameters)  #86 (line in Coconut source)

        @_functools.wraps(func)  #88 (line in Coconut source)
        @_coconut_tco  #89 (line in Coconut source)
        def dispatch(*args: T.Any, **kwargs: T.Any) -> T.Any:  #89 (line in Coconut source)
            if len(args) == arity and not kwargs:  #90 (line in Coconut source)
                return _coconut_tail_call_of(func)(*args)  #90 (line in Coconut source)
            return _coconut_tail_call_of(T.cast(T.Any, builtin))(*args, **kwargs)  #90 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispatch, None, lambda: {"T": lambda: T})  #88 (line in Coconut source)


        return dispatch  #92 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorator, None, lambda: {"T": lambda: T})  #85 (line in Coconut source)


    return _coconut_tail_call_of(T.cast)(T.Any, decorator)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_builtin)  #76 (line in Coconut source)


_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def with_arity(n: int) -> _coconut.typing.Callable[[_coconut_typevar_F_1], _coconut_typevar_F_1]:  #97 (line in Coconut source)
    """
    A decorator for a case def that can be called in several ways, to say
    how many arguments it has in Haskell, for of and curried.
    """  #101 (line in Coconut source)

    def decorator(func: T.Any) -> T.Any:  #103 (line in Coconut source)
        params = [_inspect.Parameter(f"x{i}", _inspect.Parameter.POSITIONAL_ONLY) for i in range(1, n + 1)]  #104 (line in Coconut source)
        func.__signature__ = _inspect.Signature(params)  # NOQA (only set once, when it's defined)  #105 (line in Coconut source)
        return func  #106 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorator, None, lambda: {"T": lambda: T})  #103 (line in Coconut source)


    return _coconut_tail_call_of(T.cast)(T.Any, decorator)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_arity)  #97 (line in Coconut source)


class curried(_coconut.collections.namedtuple("curried", ('func',))):  #111 (line in Coconut source)
    """
    curried(func) is the Haskell-style curried version of the Python function
    func, which can be applied to its arguments one at a time
    (curried(f)(x)(y)), all at once (curried(f)(x, y)), or anything in
    between, as in Haskell function application (see also of)
    """  #117 (line in Coconut source)

    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('func',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

    @_coconut_tco  #119 (line in Coconut source)
    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #119 (line in Coconut source)
        return _coconut_tail_call_of(of)(self.func, *args, **kwargs)  #120 (line in Coconut source)


    def __repr__(self) -> str:  #122 (line in Coconut source)
        return "curried(" + repr(self.func) + ")"  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #123 (line in Coconut source)

def uncurried(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #126 (line in Coconut source)
    """
    uncurried(func) turns a Haskell-style curried function, which takes its
    arguments one at a time, into a Python function that takes them all at once
    """  #130 (line in Coconut source)
    return lambda *args: reduce(lambda f, x: f(x), args, func)  #131 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurried)  #126 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='type', infer_variance=True)  #137 (line in Coconut source)

def definesBind(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #137 (line in Coconut source)
    """
    Decorator to declare that a data type defines __bind__ (and __pure__)
    and should get an __fmap__ method derived from them, if it doesn't
    already have one (since Coconut's fmap needs __fmap__).
    """  #142 (line in Coconut source)
    if not (hasattr)(cls, "__bind__"):  #143 (line in Coconut source)
        raise TypeError("definesBind requires a __bind__ method")  #144 (line in Coconut source)
    if not (hasattr)(cls, "__fmap__"):  #145 (line in Coconut source)
        if not (hasattr)(cls, "__pure__"):  #146 (line in Coconut source)
            raise TypeError("data types which define __bind__ must define either __fmap__ or __pure__")  #147 (line in Coconut source)
        _set_attr(cls, "__fmap__", lambda self, func: self.__bind__(lambda x: cls.__pure__(func(x))))  # type: ignore  #148 (line in Coconut source)
    return cls  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesBind)  #137 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", bound='type', infer_variance=True)  #152 (line in Coconut source)

def definesReturn(cls: _coconut_typevar_C_1) -> _coconut_typevar_C_1:  #152 (line in Coconut source)
    """
    A simple decorator to set __pure__ equal to __return__.
    """  #155 (line in Coconut source)
    if (hasattr)(cls, "__pure__"):  #156 (line in Coconut source)
        raise TypeError("data types which define __return__ cannot define __pure__")  #157 (line in Coconut source)
    _set_attr(cls, "__pure__", cls.__dict__["__return__"])  #158 (line in Coconut source)
    return cls  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesReturn)  #152 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def is_alias(tp: T.Any) -> bool:  #162 (line in Coconut source)
    """
    Whether tp is a type alias made by a type statement (type X = ...),
    which compiles to a TypeAliasType (backported where Python lacks it,
    so each Coconut package has its own class).
    """  #167 (line in Coconut source)
    if TYPE_CHECKING:  #168 (line in Coconut source)
        return type(tp).__name__.endswith("TypeAliasType") and (hasattr)(tp, "__value__")  #168 (line in Coconut source)
    else:  #168 (line in Coconut source)
        _coconut_tail_operand_0 = type(tp).__name__.endswith("TypeAliasType")  #168 (line in Coconut source)
        if not _coconut_tail_operand_0:  #168 (line in Coconut source)
            return _coconut_tail_operand_0  #168 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(tp, "__value__")  #168 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_alias)  #162 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def unalias(tp: T.Any) -> T.Any:  #171 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    """  #171 (line in Coconut source)

        _coconut_case_item_0 = tp  #180 (line in Coconut source)
        if _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #180 (line in Coconut source)
            return unalias(_coconut_case_tp_0.__value__)  #180 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #181 (line in Coconut source)
        if is_alias(T.get_origin(_coconut_case_tp_1)):  #181 (line in Coconut source)
            return unalias(unalias(T.get_origin(_coconut_case_tp_1))[T.get_args(_coconut_case_tp_1)])  #181 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #182 (line in Coconut source)
        return _coconut_case_tp_2  #182 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'T.Any'})  #178 (line in Coconut source)
    def unalias(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    """  #171 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #171 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #171 (line in Coconut source)
        while True:  #171 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
            if not _coconut_match_check_0:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #180 (line in Coconut source)
                    if (is_alias)(_coconut_match_temp_0):  #180 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_0  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
                if _coconut_match_check_0:  #180 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #180 (line in Coconut source)

                    try:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #180 (line in Coconut source)
                    except _coconut.NameError:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = False  #180 (line in Coconut source)
                    if _coconut_tre_check_0:  #180 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(tp.__value__)  #180 (line in Coconut source)
                        continue  #180 (line in Coconut source)
                    else:  #180 (line in Coconut source)
                        return _coconut_tail_call_of(unalias)(tp.__value__)  #180 (line in Coconut source)


            if not _coconut_match_check_0:  #181 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #181 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_1  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_0 = True  #181 (line in Coconut source)
                if _coconut_match_check_0:  #181 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #181 (line in Coconut source)
                    if is_alias(T.get_origin(tp)):  #181 (line in Coconut source)

                        try:  #181 (line in Coconut source)
                            _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #181 (line in Coconut source)
                        except _coconut.NameError:  #181 (line in Coconut source)
                            _coconut_tre_check_0 = False  #181 (line in Coconut source)
                        if _coconut_tre_check_0:  #181 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(unalias(T.get_origin(tp))[T.get_args(tp)])  #181 (line in Coconut source)
                            continue  #181 (line in Coconut source)
                        else:  #181 (line in Coconut source)
                            return _coconut_tail_call_of(unalias)(unalias(T.get_origin(tp))[T.get_args(tp)])  #181 (line in Coconut source)

                    else:  #181 (line in Coconut source)
                        _coconut_match_check_0 = False  #181 (line in Coconut source)

            if not _coconut_match_check_0:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #182 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_0 = True  #182 (line in Coconut source)
                if _coconut_match_check_0:  #182 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #182 (line in Coconut source)

                    return tp  #182 (line in Coconut source)



            if _coconut_match_check_0 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unalias:', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            return None  #171 (line in Coconut source)

    _coconut_recursive_func_1 = unalias  #171 (line in Coconut source)



def type_parts(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #185 (line in Coconut source)
    """
    The origin and arguments of a type, resolving type aliases:
    type_parts(T.List[int]) == (list, (int,)) and type_parts(int) == (int, ()).
    The origin of a union is T.Union, even if it's written as int | str.
    """  #190 (line in Coconut source)
    _coconut_where_u_0 = unalias(tp)  #192 (line in Coconut source)
    _coconut_where_origin_0 = T.get_origin(_coconut_where_u_0)  #193 (line in Coconut source)
    _coconut_where_args_0 = (  #194 (line in Coconut source)
        (tuple)(  #197 (line in Coconut source)
        (filter)(_coconut_complex_partial(_coconut.operator.ne, {1: ()}, 2, ()),  #196 (line in Coconut source)
        T.get_args(_coconut_where_u_0))))  # (before 3.11, those of (;) are ((),))  #195 (line in Coconut source)


    return (T.Union if getattr(_coconut_where_origin_0, "__name__", None) == "UnionType" else _coconut_where_origin_0 or _coconut_where_u_0, _coconut_where_args_0)  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(type_parts)  #185 (line in Coconut source)


def same_type(x: T.Any, y: T.Any) -> bool:  #201 (line in Coconut source)
    """
    Whether two types are the same one, or two type variables have the same
    name: a union's constructors have variables of their own in code that's
    compiled for Python 3.12 or later.
    """  #206 (line in Coconut source)
    return x is y or (isinstance)(x, T.TypeVar) and (isinstance)(y, T.TypeVar) and x.__name__ == y.__name__  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_type)  #201 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _substitute(tp: T.Any, known: T.Mapping[str, T.Any]) -> T.Any:  #210 (line in Coconut source)
        """
    tp with its type variables replaced (with T.Any for any that aren't known).
    They're known by their names, for the reason that same_type gives.
    """  #210 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(T.TypeVar, _coconut.typing.cast(T.TypeVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #216 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #216 (line in Coconut source)
            _coconut_case_tp_3 = tp  #216 (line in Coconut source)
            return known.get(_coconut_case_tp_3.__name__, T.Any)  #216 (line in Coconut source)
        _coconut_case_tp_4 = tp  #217 (line in Coconut source)
        if T.get_origin(_coconut_case_tp_4) is not None and getattr(_coconut_case_tp_4, "__parameters__", ()):  #217 (line in Coconut source)
            return _coconut_case_tp_4[tuple((known.get(param.__name__, T.Any) for param in _coconut_case_tp_4.__parameters__))]  #218 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #219 (line in Coconut source)
        return _coconut_case_tp_5  #219 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 tp, known', {"tp": 'T.Any', "known": 'T.Mapping[str, T.Any]', "return": 'T.Any'})  #214 (line in Coconut source)
    def _substitute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    tp with its type variables replaced (with T.Any for any that aren't known).
    They're known by their names, for the reason that same_type gives.
    """  #210 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #216 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #216 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, T.TypeVar):  #216 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_3  #216 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_4  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #216 (line in Coconut source)
                known = _coconut_match_set_name_known  #216 (line in Coconut source)

                return _coconut_tail_call_of(known.get)(tp.__name__, T.Any)  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #217 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #217 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #217 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_6  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_1 = True  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #217 (line in Coconut source)
                known = _coconut_match_set_name_known  #217 (line in Coconut source)
                if T.get_origin(tp) is not None and getattr(tp, "__parameters__", ()):  #217 (line in Coconut source)

                    return tp[tuple((known.get(param.__name__, T.Any) for param in tp.__parameters__))]  #218 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_1 = False  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #219 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #219 (line in Coconut source)

                return tp  #219 (line in Coconut source)



        if _coconut_match_check_1 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _substitute:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




def field_types(cls: T.Any, args: T.Tuple[T.Any, ...]=(), owner: T.Any=None) -> T.Dict[str, T.Any]:  #222 (line in Coconut source)
    """
    The type of each field of a data type, from its annotations (T.Any for
    a field with none), given the arguments of the type if it's generic:
    with data Box[A](x: A, ys: list[A]), field_types(Box, (int,)) is
    {"x": int, "ys": list[int]}. For a variant of a union, args are those
    of the union, which is given as owner.
    """  #229 (line in Coconut source)
    _coconut_where_hints_0 = T.get_type_hints(cls) if (hasattr)(cls, "__annotations__") else {}  #231 (line in Coconut source)
    _coconut_where_known_0: T.Dict[str, T.Any] = {  #232 (line in Coconut source)
        param.__name__: arg for param, arg in zip(getattr((cls if owner is None else owner), "__parameters__", ()), args)}  #233 (line in Coconut source)


    return {name: _substitute(unalias(_coconut_where_hints_0.get(name, T.Any)), _coconut_where_known_0) for name in cls._fields}  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_types)  #222 (line in Coconut source)


__all__ = [  #237 (line in Coconut source)
    "field_types",  #238 (line in Coconut source)
    "same_type",  #239 (line in Coconut source)
    "is_alias",  #240 (line in Coconut source)
    "unalias",  #241 (line in Coconut source)
    "type_parts",  #242 (line in Coconut source)
    "of",  #243 (line in Coconut source)
    "curried",  #244 (line in Coconut source)
    "uncurried",  #245 (line in Coconut source)
    "readable_function",  #246 (line in Coconut source)
    "readable_infix_constructors",  #247 (line in Coconut source)
    "constructors_of",  #248 (line in Coconut source)
    "deriving",  #249 (line in Coconut source)
    "derivingOrd",  #250 (line in Coconut source)
    "derivingBoundedEnum",  #251 (line in Coconut source)
    "definesBind",  #252 (line in Coconut source)
    "definesReturn"]  #253 (line in Coconut source)
