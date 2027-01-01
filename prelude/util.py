#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xebd1b688

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split("."))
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import dataclasses as _dataclasses  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)
import inspect as _inspect  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.deriving import _set_attr  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import constructors_of  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import deriving  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import derivingOrd  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import derivingBoundedEnum  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import readable_function  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import readable_infix_constructors  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import _union_of  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.deriving import _union_variants  # NOQA (re-exported)  # NOQA (re-exported)  #11 (line in Coconut source)


# Haskell-style function application:


def _arity(  #27 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #28 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #29 (line in Coconut source)
    kwargs: T.Dict[str, T.Any]) -> _coconut.typing.Optional[int]:  #30 (line in Coconut source)
    """
    The number of the given positional args that func can take right now,
    if it's fewer than were given or func needs more than were given,
    or None if func should just be called with them.
    """  #36 (line in Coconut source)
    try:  #37 (line in Coconut source)
        sig = _inspect.signature(func)  #38 (line in Coconut source)
    except (TypeError, ValueError):  #39 (line in Coconut source)
        return None  #40 (line in Coconut source)
    params = (tuple)(sig.parameters.values())  #41 (line in Coconut source)
    if any((p.kind == p.VAR_POSITIONAL for p in params)):  #42 (line in Coconut source)
        return None  #43 (line in Coconut source)
    try:  #44 (line in Coconut source)
        sig.bind(*args, **kwargs)  #45 (line in Coconut source)
        return None  #46 (line in Coconut source)
    except TypeError:  #47 (line in Coconut source)
        pass  #48 (line in Coconut source)
    max_positional = (  #49 (line in Coconut source)
        (len)(  #53 (line in Coconut source)
        (tuple)(  #52 (line in Coconut source)
        [p for p in  #51 (line in Coconut source)
        params if  #50 (line in Coconut source)
        p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)])))  #51 (line in Coconut source)
    if len(args) > max_positional:  #55 (line in Coconut source)
        return max_positional  #56 (line in Coconut source)
    try:  #57 (line in Coconut source)
        sig.bind_partial(*args, **kwargs)  #58 (line in Coconut source)
    except TypeError:  #59 (line in Coconut source)
        return None  #60 (line in Coconut source)
    return -1  # needs more arguments  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arity)  #27 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def of(func: _coconut.typing.Callable[..., T.Any], *args: T.Any, **kwargs: T.Any) -> T.Any:  #64 (line in Coconut source)
    """
    of :: (a -> b) -> a -> b
    -- of(func, *args, **kwargs) applies func to the given arguments as in
    --  Haskell function application: if func needs more arguments than it was
    --  given, the result is func partially applied to them (which you can keep
    --  applying with of), and if func takes fewer arguments than it was given,
    --  the leftover arguments are passed to the function func returns
    """  #72 (line in Coconut source)
    def _coconut_mock_0(func, *args, **kwargs):  # type: (...) -> _coconut.typing.Any  #64 (line in Coconut source)
        return (func, args, kwargs,)  #64 (line in Coconut source)
    while True:  #64 (line in Coconut source)
        n = _arity(func, args, kwargs)  #73 (line in Coconut source)
        if n is None:  #74 (line in Coconut source)
            return _coconut_tail_call_of(func)(*args, **kwargs)  #75 (line in Coconut source)
        if n < 0:  #76 (line in Coconut source)
            return curried(_coconut_partial(func, *args, **kwargs))  #77 (line in Coconut source)
        try:  #78 (line in Coconut source)
            _coconut_tre_check_0 = of is _coconut_recursive_func_0  #78 (line in Coconut source)
        except _coconut.NameError:  #78 (line in Coconut source)
            _coconut_tre_check_0 = False  #78 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #78 (line in Coconut source)
            (func, args, kwargs,) = _coconut_mock_0(func(*args[:n]), *args[n:], **kwargs)  #78 (line in Coconut source)
            continue  #78 (line in Coconut source)
        else:  #78 (line in Coconut source)
            return _coconut_tail_call_of(of)(func(*args[:n]), *args[n:], **kwargs)  #78 (line in Coconut source)
        return None  #64 (line in Coconut source)


_coconut_recursive_func_0 = of  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(of)  #64 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #81 (line in Coconut source)

def or_builtin(builtin: _coconut_typevar_F_0) -> _coconut.typing.Callable[[T.Any], _coconut_typevar_F_0]:  #81 (line in Coconut source)
    """
    A decorator for a Haskell function with the name of a Python builtin,
    which leaves the calls that only the builtin takes, like min(xs) or
    min(xs, key=f), to the builtin, so that \"from prelude import *\" doesn't
    break ordinary Python code. (of and curried see the Haskell function's
    arguments, so they still apply it to one at a time.)
    """  #88 (line in Coconut source)

    def decorator(func: T.Any) -> T.Any:  #90 (line in Coconut source)
        arity = len(_inspect.signature(func).parameters)  #91 (line in Coconut source)

        @_functools.wraps(func)  #93 (line in Coconut source)
        @_coconut_tco  #94 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #94 (line in Coconut source)
        def dispatch(*args: T.Any, **kwargs: T.Any) -> T.Any:  #94 (line in Coconut source)
            if len(args) == arity and not kwargs:  #96 (line in Coconut source)
                return _coconut_tail_call_of(func)(*args)  #95 (line in Coconut source)
            return T.cast(T.Any, builtin)(*args, **kwargs)  #97 (line in Coconut source)


        return dispatch  #100 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorator, None, lambda: {"T": lambda: T})  #90 (line in Coconut source)


    return T.cast(T.Any, decorator)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_builtin)  #81 (line in Coconut source)


_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #105 (line in Coconut source)

def with_arity(n: int) -> _coconut.typing.Callable[[_coconut_typevar_F_1], _coconut_typevar_F_1]:  #105 (line in Coconut source)
    """
    A decorator for a case def that can be called in several ways, to say
    how many arguments it has in Haskell, for of and curried.
    """  #109 (line in Coconut source)

    def decorator(func: T.Any) -> T.Any:  #111 (line in Coconut source)
        params = [  #112 (line in Coconut source)
            _inspect.Parameter(f"x{i}", _inspect.Parameter.POSITIONAL_ONLY)  #113 (line in Coconut source)
            for i in range(1, n + 1)]  #114 (line in Coconut source)
        func.__signature__ = _inspect.Signature(params)  # NOQA (only set once, when it's defined)  #116 (line in Coconut source)
        return func  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorator, None, lambda: {"T": lambda: T})  #111 (line in Coconut source)


    return T.cast(T.Any, decorator)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_arity)  #105 (line in Coconut source)


class curried(_coconut.collections.namedtuple("curried", ('func',))):  #122 (line in Coconut source)
    """
    curried(func) is the Haskell-style curried version of the Python function
    func, which can be applied to its arguments one at a time
    (curried(f)(x)(y)), all at once (curried(f)(x, y)), or anything in
    between, as in Haskell function application (see also of)
    """  #128 (line in Coconut source)

    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('func',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)

    @_coconut_tco  #130 (line in Coconut source)
    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #130 (line in Coconut source)
        return _coconut_tail_call_of(of)(self.func, *args, **kwargs)  #131 (line in Coconut source)


    def __repr__(self) -> str:  #133 (line in Coconut source)
        return "curried(" + repr(self.func) + ")"  #134 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #134 (line in Coconut source)

def uncurried(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #137 (line in Coconut source)
    """
    uncurried(func) turns a Haskell-style curried function, which takes its
    arguments one at a time, into a Python function that takes them all at once
    """  #141 (line in Coconut source)
    return lambda *args: reduce(lambda f, x: f(x), args, func)  #142 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurried)  #137 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='type', infer_variance=True)  #148 (line in Coconut source)

def definesBind(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #148 (line in Coconut source)
    """
    Decorator to declare that a data type defines __bind__ (and __pure__)
    and should get an __fmap__ method derived from them, if it doesn't
    already have one (since Coconut's fmap needs __fmap__).
    """  #153 (line in Coconut source)
    if not (hasattr)(cls, "__bind__"):  #154 (line in Coconut source)
        raise TypeError("definesBind requires a __bind__ method")  #155 (line in Coconut source)
    if not (hasattr)(cls, "__fmap__"):  #156 (line in Coconut source)
        if not (hasattr)(cls, "__pure__"):  #157 (line in Coconut source)
            raise TypeError(  #158 (line in Coconut source)
                "data types which define __bind__ must define either __fmap__ or __pure__")  #159 (line in Coconut source)
        _set_attr(cls, "__fmap__", lambda self, func: self.__bind__(lambda x: cls.__pure__(func(x))))  # type: ignore  #161 (line in Coconut source)
    return cls  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesBind)  #148 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", bound='type', infer_variance=True)  #165 (line in Coconut source)

def definesReturn(cls: _coconut_typevar_C_1) -> _coconut_typevar_C_1:  #165 (line in Coconut source)
    """
    A simple decorator to set __pure__ equal to __return__.
    """  #168 (line in Coconut source)
    if (hasattr)(cls, "__pure__"):  #169 (line in Coconut source)
        raise TypeError("data types which define __return__ cannot define __pure__")  #170 (line in Coconut source)
    _set_attr(cls, "__pure__", cls.__dict__["__return__"])  #171 (line in Coconut source)
    return cls  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesReturn)  #165 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def is_alias(tp: T.Any) -> bool:  #175 (line in Coconut source)
    """
    Whether tp is a type alias made by a type statement (type X = ...),
    which compiles to a TypeAliasType (backported where Python lacks it,
    so each Coconut package has its own class).
    """  #180 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        return type(tp).__name__.endswith("TypeAliasType") and (hasattr)(tp, "__value__")  #181 (line in Coconut source)
    else:  #181 (line in Coconut source)
        _coconut_tail_operand_0 = type(tp).__name__.endswith("TypeAliasType")  #181 (line in Coconut source)
        if not _coconut_tail_operand_0:  #181 (line in Coconut source)
            return _coconut_tail_operand_0  #181 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(tp, "__value__")  #181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_alias)  #175 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def unalias(tp: T.Any, annotated: bool=_coconut.typing.cast(_coconut.typing.Any, ...)) -> T.Any:  #184 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    A generic class is one of Haskell's type families if it has a static
    method called __family__, which gives the type that its arguments stand
    for, or None if they don't say (as Wear does, in base/wearing).
    What T.Annotated adds to a type is only kept if annotated.
    """  #184 (line in Coconut source)

        _coconut_case_item_0 = tp  #197 (line in Coconut source)
        if _coconut.bool():  #197 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #197 (line in Coconut source)
            return unalias(_coconut_case_tp_0.__value__, annotated)  #197 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #198 (line in Coconut source)
        if is_alias(T.get_origin(_coconut_case_tp_1)):  #198 (line in Coconut source)
            return unalias(  #198 (line in Coconut source)
                unalias(T.get_origin(_coconut_case_tp_1), True)[T.get_args(_coconut_case_tp_1)], annotated)  #199 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #201 (line in Coconut source)
        if T.get_origin(_coconut_case_tp_2) is T.Annotated:  #201 (line in Coconut source)
            return _coconut_case_tp_2 if annotated else unalias(_coconut_case_tp_2.__origin__)  #202 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #203 (line in Coconut source)
        if (hasattr)(T.get_origin(_coconut_case_tp_3), "__family__"):  #203 (line in Coconut source)
            _coconut_where_resolved_0 = T.get_origin(_coconut_case_tp_3).__family__(*T.get_args(_coconut_case_tp_3))  #205 (line in Coconut source)
            return _coconut_case_tp_3 if _coconut_where_resolved_0 is None else unalias(_coconut_where_resolved_0, annotated)  #204 (line in Coconut source)

        _coconut_case_tp_4 = _coconut_sentinel  #206 (line in Coconut source)
        return _coconut_case_tp_4  #206 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 tp, annotated=False', {"tp": 'T.Any', "annotated": 'bool', "return": 'T.Any'})  #184 (line in Coconut source)
    def unalias(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    A generic class is one of Haskell's type families if it has a static
    method called __family__, which gives the type that its arguments stand
    for, or None if they don't say (as Wear does, in base/wearing).
    What T.Annotated adds to a type is only kept if annotated.
    """  #184 (line in Coconut source)
        while True:  #184 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
            if not _coconut_match_check_0:  #197 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "annotated" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #197 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("annotated") if "annotated" in _coconut_match_kwargs else _coconut_sentinel  #197 (line in Coconut source)
                    if (is_alias)(_coconut_match_temp_0):  #197 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_0  #197 (line in Coconut source)
                        if _coconut_match_temp_1 is _coconut_sentinel:  #197 (line in Coconut source)
                            _coconut_match_temp_1 = False  #197 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_1  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_0 = True  #197 (line in Coconut source)
                if _coconut_match_check_0:  #197 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #197 (line in Coconut source)
                    annotated = _coconut_match_set_name_annotated  #197 (line in Coconut source)

                    try:  #197 (line in Coconut source)
                        _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #197 (line in Coconut source)
                    except _coconut.NameError:  #197 (line in Coconut source)
                        _coconut_tre_check_0 = False  #197 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #197 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (tp.__value__, annotated,), {}  #197 (line in Coconut source)
                        continue  #197 (line in Coconut source)
                    else:  #197 (line in Coconut source)
                        return _coconut_tail_call_of(unalias)(tp.__value__, annotated)  #197 (line in Coconut source)


            if not _coconut_match_check_0:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "annotated" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #198 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("annotated") if "annotated" in _coconut_match_kwargs else _coconut_sentinel  #198 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #198 (line in Coconut source)
                    if _coconut_match_temp_3 is _coconut_sentinel:  #198 (line in Coconut source)
                        _coconut_match_temp_3 = False  #198 (line in Coconut source)
                    _coconut_match_set_name_annotated = _coconut_match_temp_3  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_0 = True  #198 (line in Coconut source)
                if _coconut_match_check_0:  #198 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #198 (line in Coconut source)
                    annotated = _coconut_match_set_name_annotated  #198 (line in Coconut source)
                    if is_alias(T.get_origin(tp)):  #198 (line in Coconut source)

                        try:  #198 (line in Coconut source)
                            _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #198 (line in Coconut source)
                        except _coconut.NameError:  #198 (line in Coconut source)
                            _coconut_tre_check_0 = False  #198 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #198 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #198 (line in Coconut source)
                                unalias(T.get_origin(tp), True)[T.get_args(tp)], annotated,), {}  #199 (line in Coconut source)
                            continue  #198 (line in Coconut source)
                        else:  #198 (line in Coconut source)
                            return _coconut_tail_call_of(unalias)(  #198 (line in Coconut source)
                                unalias(T.get_origin(tp), True)[T.get_args(tp)], annotated)  #199 (line in Coconut source)

                    else:  #198 (line in Coconut source)
                        _coconut_match_check_0 = False  #198 (line in Coconut source)

            if not _coconut_match_check_0:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "annotated" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #201 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("annotated") if "annotated" in _coconut_match_kwargs else _coconut_sentinel  #201 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_4  #201 (line in Coconut source)
                    if _coconut_match_temp_5 is _coconut_sentinel:  #201 (line in Coconut source)
                        _coconut_match_temp_5 = False  #201 (line in Coconut source)
                    _coconut_match_set_name_annotated = _coconut_match_temp_5  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_0 = True  #201 (line in Coconut source)
                if _coconut_match_check_0:  #201 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #201 (line in Coconut source)
                    annotated = _coconut_match_set_name_annotated  #201 (line in Coconut source)
                    if T.get_origin(tp) is T.Annotated:  #201 (line in Coconut source)

                        if annotated:  #202 (line in Coconut source)
                            return tp  #202 (line in Coconut source)
                        try:  #202 (line in Coconut source)
                            _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #202 (line in Coconut source)
                        except _coconut.NameError:  #202 (line in Coconut source)
                            _coconut_tre_check_0 = False  #202 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #202 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (tp.__origin__,), {}  #202 (line in Coconut source)
                            continue  #202 (line in Coconut source)
                        else:  #202 (line in Coconut source)
                            return _coconut_tail_call_of(unalias)(tp.__origin__)  #202 (line in Coconut source)

                    else:  #201 (line in Coconut source)
                        _coconut_match_check_0 = False  #201 (line in Coconut source)

            if not _coconut_match_check_0:  #203 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "annotated" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #203 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("annotated") if "annotated" in _coconut_match_kwargs else _coconut_sentinel  #203 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6  #203 (line in Coconut source)
                    if _coconut_match_temp_7 is _coconut_sentinel:  #203 (line in Coconut source)
                        _coconut_match_temp_7 = False  #203 (line in Coconut source)
                    _coconut_match_set_name_annotated = _coconut_match_temp_7  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_0 = True  #203 (line in Coconut source)
                if _coconut_match_check_0:  #203 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #203 (line in Coconut source)
                    annotated = _coconut_match_set_name_annotated  #203 (line in Coconut source)
                    if (hasattr)(T.get_origin(tp), "__family__"):  #203 (line in Coconut source)

                        _coconut_where_resolved_0 = T.get_origin(tp).__family__(*T.get_args(tp))  #205 (line in Coconut source)
                        if _coconut_where_resolved_0 is None:  #204 (line in Coconut source)
                            return tp  #204 (line in Coconut source)
                        try:  #204 (line in Coconut source)
                            _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #204 (line in Coconut source)
                        except _coconut.NameError:  #204 (line in Coconut source)
                            _coconut_tre_check_0 = False  #204 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #204 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (_coconut_where_resolved_0, annotated,), {}  #204 (line in Coconut source)
                            continue  #204 (line in Coconut source)
                        else:  #204 (line in Coconut source)
                            return _coconut_tail_call_of(unalias)(_coconut_where_resolved_0, annotated)  #204 (line in Coconut source)


                    else:  #203 (line in Coconut source)
                        _coconut_match_check_0 = False  #203 (line in Coconut source)

            if not _coconut_match_check_0:  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #206 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_sentinel  #206 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_8  #206 (line in Coconut source)
                    if _coconut_match_temp_9 is _coconut_sentinel:  #206 (line in Coconut source)
                        _coconut_match_temp_9 = False  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_0 = True  #206 (line in Coconut source)
                if _coconut_match_check_0:  #206 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #206 (line in Coconut source)

                    return tp  #206 (line in Coconut source)



            if _coconut_match_check_0 is False:  #184 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unalias', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)
            return None  #184 (line in Coconut source)

    _coconut_recursive_func_1 = unalias  #184 (line in Coconut source)



def type_parts(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #209 (line in Coconut source)
    """
    The origin and arguments of a type, resolving type aliases:
    type_parts(T.List[int]) == (list, (int,)) and type_parts(int) == (int, ()).
    The origin of a union is T.Union, even if it's written as int | str.
    """  #214 (line in Coconut source)
    _coconut_where_u_0 = unalias(tp)  #219 (line in Coconut source)
    _coconut_where_origin_0 = T.get_origin(_coconut_where_u_0)  #220 (line in Coconut source)
    _coconut_where_args_0 = (  #221 (line in Coconut source)
        (tuple)(  # (before 3.11, those of (;) are ((),))  #224 (line in Coconut source)
        (filter)(_coconut_complex_partial(_coconut.operator.ne, {1: ()}, 2, ()),  #223 (line in Coconut source)
        T.get_args(_coconut_where_u_0))))  #222 (line in Coconut source)


    return (  #215 (line in Coconut source)
        T.Union if getattr(_coconut_where_origin_0, "__name__", None) == "UnionType" else _coconut_where_origin_0 or _coconut_where_u_0, _coconut_where_args_0)  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(type_parts)  #209 (line in Coconut source)


def same_type(x: T.Any, y: T.Any) -> bool:  #228 (line in Coconut source)
    """
    Whether two types are the same one, or two type variables have the same
    name: a union's constructors have variables of their own in code that's
    compiled for Python 3.12 or later.
    """  #233 (line in Coconut source)
    return (  #234 (line in Coconut source)
        x is y  #235 (line in Coconut source)
        or (isinstance)(x, T.TypeVar) and  #236 (line in Coconut source)
        (isinstance)(y, T.TypeVar)  #237 (line in Coconut source)
        and x.__name__ == y.__name__)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_type)  #228 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def substitute(tp: T.Any, known: T.Mapping[str, T.Any]) -> T.Any:  #242 (line in Coconut source)
        """
    tp with its type variables replaced (with T.Any for any that aren't known).
    They're known by their names, for the reason that same_type gives.
    """  #242 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(T.TypeVar, _coconut.typing.cast(T.TypeVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #248 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #248 (line in Coconut source)
            _coconut_case_tp_5 = tp  #248 (line in Coconut source)
            return known.get(_coconut_case_tp_5.__name__, T.Any)  #248 (line in Coconut source)
        _coconut_case_tp_6 = tp  #249 (line in Coconut source)
        if T.get_origin(_coconut_case_tp_6) is not None and getattr(_coconut_case_tp_6, "__parameters__", ()):  #252 (line in Coconut source)
            return _coconut_case_tp_6[tuple((known.get(param.__name__, T.Any) for param in _coconut_case_tp_6.__parameters__))]  #254 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #255 (line in Coconut source)
        return _coconut_case_tp_7  #255 (line in Coconut source)


else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('0 tp, known', {"tp": 'T.Any', "known": 'T.Mapping[str, T.Any]', "return": 'T.Any'})  #242 (line in Coconut source)
    def substitute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """
    tp with its type variables replaced (with T.Any for any that aren't known).
    They're known by their names, for the reason that same_type gives.
    """  #242 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #248 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #248 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, T.TypeVar):  #248 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_10  #248 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_11  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #248 (line in Coconut source)
                known = _coconut_match_set_name_known  #248 (line in Coconut source)

                return _coconut_tail_call_of(known.get)(tp.__name__, T.Any)  #248 (line in Coconut source)

        if not _coconut_match_check_1:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #249 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #249 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #249 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_13  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_1 = True  #249 (line in Coconut source)
            if _coconut_match_check_1:  #249 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #249 (line in Coconut source)
                known = _coconut_match_set_name_known  #249 (line in Coconut source)
                if T.get_origin(tp) is not None and getattr(tp, "__parameters__", ()):  #252 (line in Coconut source)

                    return tp[tuple((known.get(param.__name__, T.Any) for param in tp.__parameters__))]  #254 (line in Coconut source)
                else:  #252 (line in Coconut source)
                    _coconut_match_check_1 = False  #249 (line in Coconut source)

        if not _coconut_match_check_1:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #255 (line in Coconut source)
                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                    _coconut_match_check_1 = True  #255 (line in Coconut source)
            if _coconut_match_check_1:  #255 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #255 (line in Coconut source)

                return tp  #255 (line in Coconut source)



        if _coconut_match_check_1 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def substitute', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




def field_names(cls: T.Any) -> T.List[str]:  #258 (line in Coconut source)
    """The names of the fields of a data type or dataclass."""  #259 (line in Coconut source)
    return list(cls._fields) if (hasattr)(cls, "_fields") else [  #260 (line in Coconut source)
        field.name for field in _dataclasses.fields(cls)]  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_names)  #258 (line in Coconut source)


def field_defaults(cls: T.Any) -> T.Dict[str, T.Any]:  #265 (line in Coconut source)
    """The defaults of the fields of a data type or dataclass that have one."""  #266 (line in Coconut source)
    return {  #267 (line in Coconut source)
        # (_field_defaults is empty for a data type that Coconut 3.4.0 compiled)
        cls._fields[n]: default for n, default in cls._coconut_data_defaults.items()  #269 (line in Coconut source)
        } if (hasattr)(cls, "_coconut_data_defaults") else (  #270 (line in Coconut source)
        cls._field_defaults  #271 (line in Coconut source)
        ) if (hasattr)(cls, "_field_defaults") else {  #272 (line in Coconut source)
        field.name: (  #273 (line in Coconut source)
            field.default  #274 (line in Coconut source)
            if field.default_factory is _dataclasses.MISSING  #275 (line in Coconut source)
            else field.default_factory()  #276 (line in Coconut source)
        ) for field in _dataclasses.fields(cls)  #277 (line in Coconut source)
        if field.default is not _dataclasses.MISSING  #278 (line in Coconut source)
        or field.default_factory is not _dataclasses.MISSING}  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_defaults)  #265 (line in Coconut source)


def field_types(  #283 (line in Coconut source)
    cls: T.Any,  #284 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=(),  #285 (line in Coconut source)
    owner: T.Any=None,  #286 (line in Coconut source)
    annotated: bool=False  #287 (line in Coconut source)
    ) -> T.Dict[str, T.Any]:  #288 (line in Coconut source)
    """
    The type of each field of a data type or dataclass, from its annotations (T.Any for
    a field with none), given the arguments of the type if it's generic:
    with data Box[A](x: A, ys: list[A]), field_types(Box, (int,)) is
    {"x": int, "ys": list[int]}. For a variant of a union, args are those
    of the union, which is given as owner. What T.Annotated adds to a type
    is only kept if annotated.
    """  #296 (line in Coconut source)
    _coconut_where_hints_0 = (  #301 (line in Coconut source)
        T.get_type_hints(cls, include_extras=annotated)  #302 (line in Coconut source)
        if (hasattr)(cls, "__annotations__")  #303 (line in Coconut source)
        else {})  #304 (line in Coconut source)
    _coconut_where_known_0: T.Dict[str, T.Any] = {  #306 (line in Coconut source)
        param.__name__: arg  #307 (line in Coconut source)
        for param, arg in zip(getattr((cls if owner is None else owner), "__parameters__", ()), args)}  #308 (line in Coconut source)


    return {  #297 (line in Coconut source)
        name: substitute(unalias(_coconut_where_hints_0.get(name, T.Any), annotated), _coconut_where_known_0)  #298 (line in Coconut source)
        for name in field_names(cls)}  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_types)  #283 (line in Coconut source)


__all__ = [  #312 (line in Coconut source)
    "field_names",  #313 (line in Coconut source)
    "field_defaults",  #314 (line in Coconut source)
    "field_types",  #315 (line in Coconut source)
    "same_type",  #316 (line in Coconut source)
    "substitute",  #317 (line in Coconut source)
    "is_alias",  #318 (line in Coconut source)
    "unalias",  #319 (line in Coconut source)
    "type_parts",  #320 (line in Coconut source)
    "of",  #321 (line in Coconut source)
    "curried",  #322 (line in Coconut source)
    "uncurried",  #323 (line in Coconut source)
    "readable_function",  #324 (line in Coconut source)
    "readable_infix_constructors",  #325 (line in Coconut source)
    "constructors_of",  #326 (line in Coconut source)
    "deriving",  #327 (line in Coconut source)
    "derivingOrd",  #328 (line in Coconut source)
    "derivingBoundedEnum",  #329 (line in Coconut source)
    "definesBind",  #330 (line in Coconut source)
    "definesReturn"]  #331 (line in Coconut source)
