#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x32bee2ee

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../prelude-source/util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Utilities for bridging Haskell's semantics and Python's: Haskell-style
(curried) function application and deriving clauses for data types.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)
import inspect as _inspect  #8 (line in Coconut source)


# Haskell-style function application:


def _arity(func: _coconut.typing.Callable[..., T.Any], args: T.Tuple[T.Any, ...], kwargs: T.Dict[str, T.Any]) -> _coconut.typing.Optional[int]:  #14 (line in Coconut source)
    """
    The number of the given positional args that func can take right now,
    if it's fewer than were given or func needs more than were given,
    or None if func should just be called with them.
    """  #19 (line in Coconut source)
    try:  #20 (line in Coconut source)
        sig = _inspect.signature(func)  #21 (line in Coconut source)
    except (TypeError, ValueError):  #22 (line in Coconut source)
        return None  #23 (line in Coconut source)
    params = (tuple)(sig.parameters.values())  #24 (line in Coconut source)
    if any((p.kind == p.VAR_POSITIONAL for p in params)):  #25 (line in Coconut source)
        return None  #26 (line in Coconut source)
    try:  #27 (line in Coconut source)
        sig.bind(*args, **kwargs)  #28 (line in Coconut source)
        return None  #29 (line in Coconut source)
    except TypeError:  #30 (line in Coconut source)
        pass  #31 (line in Coconut source)
    max_positional = (  #32 (line in Coconut source)
        (len)(  #36 (line in Coconut source)
        (tuple)(  #35 (line in Coconut source)
        (filter)(lambda p: p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD), params))))  #34 (line in Coconut source)
    if len(args) > max_positional:  #38 (line in Coconut source)
        return max_positional  #39 (line in Coconut source)
    try:  #40 (line in Coconut source)
        sig.bind_partial(*args, **kwargs)  #41 (line in Coconut source)
    except TypeError:  #42 (line in Coconut source)
        return None  #43 (line in Coconut source)
    return -1  # needs more arguments  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arity)  #14 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def of(func: _coconut.typing.Callable[..., T.Any], *args: T.Any, **kwargs: T.Any) -> T.Any:  #47 (line in Coconut source)
    """
    of :: (a -> b) -> a -> b
    -- of(func, *args, **kwargs) applies func to the given arguments as in
    --  Haskell function application: if func needs more arguments than it was
    --  given, the result is func partially applied to them (which you can keep
    --  applying with of), and if func takes fewer arguments than it was given,
    --  the leftover arguments are passed to the function func returns
    """  #55 (line in Coconut source)
    def _coconut_mock_0(func, *args, **kwargs):  # type: (...) -> _coconut.typing.Any  #47 (line in Coconut source)
        return (func, args, kwargs,)  #47 (line in Coconut source)
    while True:  #47 (line in Coconut source)
        n = _arity(func, args, kwargs)  #56 (line in Coconut source)
        if n is None:  #57 (line in Coconut source)
            return _coconut_tail_call_of(func)(*args, **kwargs)  #58 (line in Coconut source)
        if n < 0:  #59 (line in Coconut source)
            return curried(_coconut_partial(func, *args, **kwargs))  #60 (line in Coconut source)
        try:  #61 (line in Coconut source)
            _coconut_tre_check_0 = of is _coconut_recursive_func_0  #61 (line in Coconut source)
        except _coconut.NameError:  #61 (line in Coconut source)
            _coconut_tre_check_0 = False  #61 (line in Coconut source)
        if _coconut_tre_check_0:  #61 (line in Coconut source)
            (func, args, kwargs,) = _coconut_mock_0(func(*args[:n]), *args[n:], **kwargs)  #61 (line in Coconut source)
            continue  #61 (line in Coconut source)
        else:  #61 (line in Coconut source)
            return _coconut_tail_call_of(of)(func(*args[:n]), *args[n:], **kwargs)  #61 (line in Coconut source)
        return None  #47 (line in Coconut source)


_coconut_recursive_func_0 = of  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(of)  #47 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def or_builtin(builtin: _coconut_typevar_F_0) -> _coconut.typing.Callable[[T.Any], _coconut_typevar_F_0]:  #64 (line in Coconut source)
    """
    A decorator for a Haskell function with the name of a Python builtin,
    which leaves the calls that only the builtin takes, like min(xs) or
    min(xs, key=f), to the builtin, so that \"from prelude import *\" doesn't
    break ordinary Python code. (of and curried see the Haskell function's
    arguments, so they still apply it to one at a time.)
    """  #71 (line in Coconut source)

    def decorator(func: T.Any) -> T.Any:  #73 (line in Coconut source)
        arity = len(_inspect.signature(func).parameters)  #74 (line in Coconut source)

        @_functools.wraps(func)  #76 (line in Coconut source)
        @_coconut_tco  #77 (line in Coconut source)
        def dispatch(*args: T.Any, **kwargs: T.Any) -> T.Any:  #77 (line in Coconut source)
            if len(args) == arity and not kwargs:  #78 (line in Coconut source)
                return _coconut_tail_call_of(func)(*args)  #78 (line in Coconut source)
            return _coconut_tail_call_of(T.cast(T.Any, builtin))(*args, **kwargs)  #78 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispatch, None, lambda: {"T": lambda: T})  #76 (line in Coconut source)


        return dispatch  #80 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorator, None, lambda: {"T": lambda: T})  #73 (line in Coconut source)


    return _coconut_tail_call_of(T.cast)(T.Any, decorator)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_builtin)  #64 (line in Coconut source)


_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def with_arity(n: int) -> _coconut.typing.Callable[[_coconut_typevar_F_1], _coconut_typevar_F_1]:  #85 (line in Coconut source)
    """
    A decorator for a case def that can be called in several ways, to say
    how many arguments it has in Haskell, for of and curried.
    """  #89 (line in Coconut source)

    def decorator(func: T.Any) -> T.Any:  #91 (line in Coconut source)
        params = [_inspect.Parameter(f"x{i}", _inspect.Parameter.POSITIONAL_ONLY) for i in range(1, n + 1)]  #92 (line in Coconut source)
        func.__signature__ = _inspect.Signature(params)  # NOQA (only set once, when it's defined)  #93 (line in Coconut source)
        return func  #94 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorator, None, lambda: {"T": lambda: T})  #91 (line in Coconut source)


    return _coconut_tail_call_of(T.cast)(T.Any, decorator)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_arity)  #85 (line in Coconut source)


class curried(_coconut.collections.namedtuple("curried", ('func',))):  #99 (line in Coconut source)
    """
    curried(func) is the Haskell-style curried version of the Python function
    func, which can be applied to its arguments one at a time
    (curried(f)(x)(y)), all at once (curried(f)(x, y)), or anything in
    between, as in Haskell function application (see also of)
    """  #105 (line in Coconut source)

    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('func',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #107 (line in Coconut source)
        return _coconut_tail_call_of(of)(self.func, *args, **kwargs)  #108 (line in Coconut source)


    def __repr__(self) -> str:  #110 (line in Coconut source)
        return "curried(" + repr(self.func) + ")"  #111 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #111 (line in Coconut source)

def uncurried(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #114 (line in Coconut source)
    """
    uncurried(func) turns a Haskell-style curried function, which takes its
    arguments one at a time, into a Python function that takes them all at once
    """  #118 (line in Coconut source)
    return lambda *args: reduce(lambda f, x: f(x), args, func)  #119 (line in Coconut source)


# Deriving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurried)  #114 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _class_name(cls: T.Any) -> str:  #125 (line in Coconut source)
    if (isinstance)(cls, str):  #126 (line in Coconut source)
        return cls  #126 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(cls, "__name__", repr(cls))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_name)  #125 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _set_attr(obj: T.Any, name: str, val: T.Any) -> None:  #129 (line in Coconut source)
    """Set obj.name = val; used only to add instances to classes, as deriving does."""  #130 (line in Coconut source)
    return _coconut_tail_call_of(setattr)(obj, name, val)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attr)  #129 (line in Coconut source)


def _set_attrs(classes: _coconut.typing.Iterable[T.Any], **attrs: T.Any) -> None:  #134 (line in Coconut source)
    """Set each of attrs on each of classes."""  #135 (line in Coconut source)
    consume((_set_attr(cls, name, val) for cls in classes for name, val in attrs.items()))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attrs)  #134 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _union_of(cls: type) -> _coconut.typing.Optional[type]:  #139 (line in Coconut source)
    """The union that cls is a variant of (or is), if any."""  #140 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(cls, "__union__", None)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_of)  #139 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _union_variants(union: type) -> T.Tuple[type, ...]:  #144 (line in Coconut source)
    """The variants of a union, in the order they're defined (none for anything else)."""  #145 (line in Coconut source)
    return _coconut_tail_call_of(union.__dict__.get)("__union_variants__", ())  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_variants)  #144 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _constructors_of(types: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #149 (line in Coconut source)
    """Expand unions into their variants."""  #150 (line in Coconut source)
    if len(types) == 1 and not (hasattr)(types[0], "_fields"):  #151 (line in Coconut source)
        return _coconut_tail_call_of(_union_variants)(types[0])  #152 (line in Coconut source)
    return types  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors_of)  #149 (line in Coconut source)


def _derive_ord(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #156 (line in Coconut source)
    index = constructors.index  #157 (line in Coconut source)

    def key(x: T.Any) -> (_coconut.typing.Tuple[int, T.Tuple[T.Any, ...]]):  #159 (line in Coconut source)
        return (index(type(x)), (tuple)(tuple.__iter__(x)))  #160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(key, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int})  #159 (line in Coconut source)


    def same_family(x: T.Any, y: T.Any) -> bool:  #162 (line in Coconut source)
        return type(x) in constructors and type(y) in constructors  #163 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_family, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #162 (line in Coconut source)


    def compare(op: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #165 (line in Coconut source)
        return lambda x, y: op(key(x), key(y)) if same_family(x, y) else NotImplemented  #166 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "bool": lambda: bool})  #165 (line in Coconut source)


    _set_attrs(constructors, __lt__=compare((_coconut.operator.lt)), __le__=compare((_coconut.operator.le)), __gt__=compare((_coconut.operator.gt)), __ge__=compare((_coconut.operator.ge)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_ord)  #156 (line in Coconut source)


def _derive_enum(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #171 (line in Coconut source)
    if any((con._fields for con in constructors)):  #172 (line in Coconut source)
        raise TypeError("can only derive Enum for types whose constructors are all nullary")  #173 (line in Coconut source)

    @_coconut_tco  #175 (line in Coconut source)
    def to_enum(n: int) -> T.Any:  #175 (line in Coconut source)
        if not 0 <= n < len(constructors):  #176 (line in Coconut source)
            raise ValueError("toEnum: bad argument " + repr(n) + " for " + repr(constructors))  #177 (line in Coconut source)
        return _coconut_tail_call_of(constructors[n])()  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_enum, None, lambda: {"int": lambda: int, "T": lambda: T})  #175 (line in Coconut source)


    _set_attrs(  #180 (line in Coconut source)
        (base,) + constructors if base is not None else constructors,  #181 (line in Coconut source)
        __fromEnum__=lambda x: constructors.index(type(x)),  #182 (line in Coconut source)
        __toEnum__=staticmethod(to_enum))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_enum)  #171 (line in Coconut source)


def _derive_bounded(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #187 (line in Coconut source)
    if any((con._fields for con in constructors)):  #188 (line in Coconut source)
        raise TypeError("can only derive Bounded for types whose constructors are all nullary")  #189 (line in Coconut source)
    _set_attrs(  #190 (line in Coconut source)
        (base,) + constructors if base is not None else constructors,  #191 (line in Coconut source)
        __minBound__=staticmethod(lambda: constructors[0]()),  #192 (line in Coconut source)
        __maxBound__=staticmethod(lambda: constructors[-1]()))  #193 (line in Coconut source)


#: the constructors that read knows about (see deriving(Read)), as {name:
#:  constructors with that name, most recently registered first}; read tries
#:  each, since different types can have constructors with the same name, but
#:  the prelude's own only if none of a program's can be read there
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_bounded)  #187 (line in Coconut source)


readable_constructors: T.Dict[str, T.Tuple[T.Any, ...]] = {}  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: infix constructors that read understands, as {operator: (precedence, constructor)}
readable_infix_constructors: T.Dict[str, (_coconut.typing.Tuple[int, T.Any])] = {}  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


def _is_library(module: str) -> bool:  #207 (line in Coconut source)
    """Whether a module is part of the prelude, rather than of a program that uses it."""  #208 (line in Coconut source)
    return module.startswith("prelude.") and not module.startswith(("prelude.tests.", "prelude.examples."))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_library)  #207 (line in Coconut source)


def _constructors_named(name: str) -> T.List[T.List[T.Any]]:  #212 (line in Coconut source)
    """The constructors that read takes a name for: a program's own, and then the prelude's."""  #213 (line in Coconut source)
    _coconut_where_named_0 = readable_constructors.get(name, ())  #215 (line in Coconut source)


    return [[con for con in _coconut_where_named_0 if _is_library(con.__module__) is library] for library in (False, True)]  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors_named)  #212 (line in Coconut source)


def _derive_read(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #218 (line in Coconut source)
    readable_constructors.update({con.__name__: (con,) + tuple((c for c in readable_constructors.get(con.__name__, ()) if c is not con)) for con in constructors})  # NOQA (registering constructors is how deriving Read works)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_read)  #218 (line in Coconut source)


class _SmartConstructor():  #227 (line in Coconut source)
    """A function that read takes for the constructor of a type that's shown as a call of it."""  #228 (line in Coconut source)

    def __init__(self, func: _coconut.typing.Callable[..., T.Any], arity: int) -> None:  #230 (line in Coconut source)
        self.func = func  # NOQA (setting the fields of a new object)  #231 (line in Coconut source)
        self._fields = (None,) * arity  # NOQA (setting the fields of a new object)  #232 (line in Coconut source)
        self.__name__ = func.__name__  # NOQA (setting the fields of a new object)  #233 (line in Coconut source)


    @_coconut_tco  #235 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #235 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(*args)  #235 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #235 (line in Coconut source)

def readable_function(func: _coconut.typing.Callable[..., T.Any], arity: int) -> None:  #238 (line in Coconut source)
    """
    Make read understand calls of a function, for types that are shown as one
    rather than as their constructor (as an fgl graph is, as mkGraph ...).
    """  #242 (line in Coconut source)
    _derive_read(None, (_SmartConstructor(func, arity),))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable_function)  #238 (line in Coconut source)


def _derive_nothing(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #246 (line in Coconut source)
    pass  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_nothing)  #246 (line in Coconut source)


def _derive_representable(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #250 (line in Coconut source)
    con, *others = constructors  #251 (line in Coconut source)
    if others:  #252 (line in Coconut source)
        raise TypeError("can only derive Representable for a type with one constructor")  #253 (line in Coconut source)
    _set_attrs(  #254 (line in Coconut source)
        constructors,  #255 (line in Coconut source)
        __indexRep__=lambda self, position: getattr(self, position),  #256 (line in Coconut source)
        __tabulate__=staticmethod(lambda func: con(*map(func, con._fields))))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_representable)  #250 (line in Coconut source)


def _derive_for_elements(name: str, method: str, base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #261 (line in Coconut source)
    """Derives a class whose method works on a type's elements, which are found once they're needed."""  #262 (line in Coconut source)

    def derive_one(con: T.Any) -> None:  #264 (line in Coconut source)
        @_coconut_tco  #265 (line in Coconut source)
        def shapes() -> T.Any:  #265 (line in Coconut source)
            from prelude.base.fields import shapes_of  #266 (line in Coconut source)
            return _coconut_tail_call_of(shapes_of)(con)  #267 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(shapes, None, lambda: {"T": lambda: T})  #265 (line in Coconut source)


        shapes_once = memoize(1)(shapes)  #269 (line in Coconut source)

        @_coconut_tco  #271 (line in Coconut source)
        def derived_method(self: T.Any, *args: T.Any) -> T.Any:  #271 (line in Coconut source)
            from prelude.base.fields import derived  #272 (line in Coconut source)
            return _coconut_tail_call_of(derived(name, shapes_once))(self, *args)  #273 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(derived_method, None, lambda: {"T": lambda: T})  #271 (line in Coconut source)


        _set_attr(con, method, derived_method)  #275 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(derive_one, None, lambda: {"T": lambda: T})  #264 (line in Coconut source)


    consume(map(derive_one, constructors))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_for_elements)  #261 (line in Coconut source)


_derivers: T.Dict[str, _coconut.typing.Callable[[_coconut.typing.Optional[T.Any], T.Tuple[T.Any, ...]], None]] = {  #280 (line in Coconut source)
    "Eq": _derive_nothing,  # data types already have structural equality  #281 (line in Coconut source)
    "Show": _derive_nothing,  # show already works on all data types  #282 (line in Coconut source)
    "Ord": _derive_ord,  #283 (line in Coconut source)
    "Enum": _derive_enum,  #284 (line in Coconut source)
    "Bounded": _derive_bounded,  #285 (line in Coconut source)
    "Read": _derive_read,  #286 (line in Coconut source)
    "Representable": _derive_representable,  #287 (line in Coconut source)
    "Functor": _coconut_partial(_derive_for_elements, "Functor", "__fmap__"),  #288 (line in Coconut source)
    "Foldable": _coconut_partial(_derive_for_elements, "Foldable", "__toList__"),  #289 (line in Coconut source)
    "Traversable": _coconut_partial(_derive_for_elements, "Traversable", "__traverse__")}  #290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # show already works on all data types  # data types already have structural equality  #280 (line in Coconut source)


def deriving(*classes: T.Any) -> _coconut.typing.Callable[..., None]:  #294 (line in Coconut source)
    """
    The statement
        deriving(Ord, Enum, Bounded, Read)(MyType)
    where MyType is a union, or
        deriving(Ord, Enum, Bounded, Read)(Constructor1, Constructor2, ...)
    for some data types Constructor1, Constructor2, ..., is equivalent to
    the Haskell
        data MyType = Constructor1 ... | Constructor2 ... | ...
            deriving (Eq, Show, Ord, Enum, Bounded, Read)
    (Eq and Show are always derived, since data types already support them).
    The type classes may be given as the prelude's Eq, Ord, Show, Read, Enum,
    and Bounded, or as strings of their names. "Representable" is for
    Data.Functor.Rep: a data type whose fields all hold elements is a table
    of them, whose positions are the fields' names.

    "Functor", "Foldable", and "Traversable" go by the fields' annotations: a
    type's elements are what has the type of its last parameter, whether it's
    a field, in a list (or any other Functor), in a tuple, or (for Functor)
    what a function gives.
        union Tree[A]:
            data Leaf()
            data Branch(left: Tree[A], value: A, right: Tree[A])
        deriving("Functor", "Foldable", "Traversable")(Tree)
    """  #318 (line in Coconut source)
    names = (  #319 (line in Coconut source)
        (tuple)(  #322 (line in Coconut source)
        (map)(_class_name, classes)))  #321 (line in Coconut source)
    unknown = (  #324 (line in Coconut source)
        (tuple)(  #327 (line in Coconut source)
        (filter)(lambda n: n not in _derivers, names)))  #326 (line in Coconut source)
    if unknown:  #329 (line in Coconut source)
        raise TypeError("cannot derive " + ", ".join(unknown) + " (can derive " + ", ".join(_derivers) + ")")  #330 (line in Coconut source)

    def derive(*types: T.Any) -> None:  #332 (line in Coconut source)
        constructors = _constructors_of(types)  #333 (line in Coconut source)
        base = types[0] if len(types) == 1 and not (hasattr)(types[0], "_fields") else None  #334 (line in Coconut source)
        consume((_derivers[name](base, constructors) for name in names))  #335 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(derive, None, lambda: {"T": lambda: T})  #332 (line in Coconut source)


    return derive  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriving)  #294 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def derivingOrd(*types: T.Any) -> None:  #340 (line in Coconut source)
    """derivingOrd(MyType) is equivalent to deriving(Ord)(MyType)"""  #341 (line in Coconut source)
    return _coconut_tail_call_of(deriving("Ord"))(*types)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivingOrd)  #340 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def derivingBoundedEnum(*types: T.Any) -> None:  #345 (line in Coconut source)
    """derivingBoundedEnum(MyType) is equivalent to deriving(Bounded, Enum)(MyType)"""  #346 (line in Coconut source)
    return _coconut_tail_call_of(deriving("Bounded", "Enum"))(*types)  #347 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivingBoundedEnum)  #345 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='type', infer_variance=True)  #353 (line in Coconut source)

def definesBind(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #353 (line in Coconut source)
    """
    Decorator to declare that a data type defines __bind__ (and __pure__)
    and should get an __fmap__ method derived from them, if it doesn't
    already have one (since Coconut's fmap needs __fmap__).
    """  #358 (line in Coconut source)
    if not (hasattr)(cls, "__bind__"):  #359 (line in Coconut source)
        raise TypeError("definesBind requires a __bind__ method")  #360 (line in Coconut source)
    if not (hasattr)(cls, "__fmap__"):  #361 (line in Coconut source)
        if not (hasattr)(cls, "__pure__"):  #362 (line in Coconut source)
            raise TypeError("data types which define __bind__ must define either __fmap__ or __pure__")  #363 (line in Coconut source)
        _set_attr(cls, "__fmap__", lambda self, func: self.__bind__(lambda x: cls.__pure__(func(x))))  # type: ignore  #364 (line in Coconut source)
    return cls  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesBind)  #353 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", bound='type', infer_variance=True)  #368 (line in Coconut source)

def definesReturn(cls: _coconut_typevar_C_1) -> _coconut_typevar_C_1:  #368 (line in Coconut source)
    """
    A simple decorator to set __pure__ equal to __return__.
    """  #371 (line in Coconut source)
    if (hasattr)(cls, "__pure__"):  #372 (line in Coconut source)
        raise TypeError("data types which define __return__ cannot define __pure__")  #373 (line in Coconut source)
    _set_attr(cls, "__pure__", cls.__dict__["__return__"])  #374 (line in Coconut source)
    return cls  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesReturn)  #368 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def is_alias(tp: T.Any) -> bool:  #378 (line in Coconut source)
    """
    Whether tp is a type alias made by a type statement (type X = ...),
    which compiles to a TypeAliasType (backported where Python lacks it,
    so each Coconut package has its own class).
    """  #383 (line in Coconut source)
    if TYPE_CHECKING:  #384 (line in Coconut source)
        return type(tp).__name__.endswith("TypeAliasType") and (hasattr)(tp, "__value__")  #384 (line in Coconut source)
    else:  #384 (line in Coconut source)
        _coconut_tail_operand_0 = type(tp).__name__.endswith("TypeAliasType")  #384 (line in Coconut source)
        if not _coconut_tail_operand_0:  #384 (line in Coconut source)
            return _coconut_tail_operand_0  #384 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(tp, "__value__")  #384 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_alias)  #378 (line in Coconut source)


if TYPE_CHECKING:  #387 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    def unalias(tp: T.Any) -> T.Any:  #387 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    """  #387 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #387 (line in Coconut source)
else:  #387 (line in Coconut source)
    @_coconut_tco  #387 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'T.Any'})  #394 (line in Coconut source)
    def unalias(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #387 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    """  #387 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #387 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #387 (line in Coconut source)
        while True:  #387 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #387 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #387 (line in Coconut source)

            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #387 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #387 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #387 (line in Coconut source)
            if not _coconut_match_check_0:  #396 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
                if TYPE_CHECKING:  #396 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #396 (line in Coconut source)
                    tp = _coconut_sentinel  #396 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #396 (line in Coconut source)
                    if (is_alias)(_coconut_match_temp_0):  #396 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_0  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_0 = True  #396 (line in Coconut source)
                if _coconut_match_check_0:  #396 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #396 (line in Coconut source)

                    try:  #396 (line in Coconut source)
                        _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #396 (line in Coconut source)
                    except _coconut.NameError:  #396 (line in Coconut source)
                        _coconut_tre_check_0 = False  #396 (line in Coconut source)
                    if _coconut_tre_check_0:  #396 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(tp.__value__)  #396 (line in Coconut source)
                        continue  #396 (line in Coconut source)
                    else:  #396 (line in Coconut source)
                        return _coconut_tail_call_of(unalias)(tp.__value__)  #396 (line in Coconut source)


            if not _coconut_match_check_0:  #397 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
                if TYPE_CHECKING:  #397 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #397 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #397 (line in Coconut source)
                    tp = _coconut_sentinel  #397 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #397 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_1  #397 (line in Coconut source)
                    if not _coconut_match_kwargs:  #397 (line in Coconut source)
                        _coconut_match_check_0 = True  #397 (line in Coconut source)
                if _coconut_match_check_0:  #397 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #397 (line in Coconut source)
                    if is_alias(T.get_origin(tp)):  #397 (line in Coconut source)

                        try:  #397 (line in Coconut source)
                            _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #397 (line in Coconut source)
                        except _coconut.NameError:  #397 (line in Coconut source)
                            _coconut_tre_check_0 = False  #397 (line in Coconut source)
                        if _coconut_tre_check_0:  #397 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(unalias(T.get_origin(tp))[T.get_args(tp)])  #397 (line in Coconut source)
                            continue  #397 (line in Coconut source)
                        else:  #397 (line in Coconut source)
                            return _coconut_tail_call_of(unalias)(unalias(T.get_origin(tp))[T.get_args(tp)])  #397 (line in Coconut source)

                    else:  #397 (line in Coconut source)
                        _coconut_match_check_0 = False  #397 (line in Coconut source)

            if not _coconut_match_check_0:  #398 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
                if TYPE_CHECKING:  #398 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #398 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #398 (line in Coconut source)
                    tp = _coconut_sentinel  #398 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #398 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #398 (line in Coconut source)
                    if not _coconut_match_kwargs:  #398 (line in Coconut source)
                        _coconut_match_check_0 = True  #398 (line in Coconut source)
                if _coconut_match_check_0:  #398 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #398 (line in Coconut source)

                    return tp  #398 (line in Coconut source)



            if _coconut_match_check_0 is False:  #387 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unalias:', _coconut_match_args, _coconut_match_kwargs)  #387 (line in Coconut source)
            return None  #387 (line in Coconut source)

    _coconut_recursive_func_1 = unalias  #387 (line in Coconut source)



def type_parts(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #401 (line in Coconut source)
    """
    The origin and arguments of a type, resolving type aliases:
    type_parts(T.List[int]) == (list, (int,)) and type_parts(int) == (int, ()).
    The origin of a union is T.Union, even if it's written as int | str.
    """  #406 (line in Coconut source)
    _coconut_where_u_0 = unalias(tp)  #408 (line in Coconut source)
    _coconut_where_origin_0 = T.get_origin(_coconut_where_u_0)  #409 (line in Coconut source)


    return (T.Union if getattr(_coconut_where_origin_0, "__name__", None) == "UnionType" else _coconut_where_origin_0 or _coconut_where_u_0, T.get_args(_coconut_where_u_0))  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(type_parts)  #401 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _substitute(tp: T.Any, known: T.Mapping[T.Any, T.Any]) -> T.Any:  #412 (line in Coconut source)
        """tp with its type variables replaced (with T.Any for any that aren't known)."""  #412 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('0 tp, known', {"tp": 'T.Any', "known": 'T.Mapping[T.Any, T.Any]', "return": 'T.Any'})  #413 (line in Coconut source)
    def _substitute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """tp with its type variables replaced (with T.Any for any that aren't known)."""  #412 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #412 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #412 (line in Coconut source)
        if not _coconut_match_check_1:  #415 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #415 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_sentinel  #415 (line in Coconut source)
                tp = _coconut_sentinel  #415 (line in Coconut source)
                known = _coconut_sentinel  #415 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #415 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #415 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, T.TypeVar):  #415 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_3  #415 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_4  #415 (line in Coconut source)
                    if not _coconut_match_kwargs:  #415 (line in Coconut source)
                        _coconut_match_check_1 = True  #415 (line in Coconut source)
            if _coconut_match_check_1:  #415 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #415 (line in Coconut source)
                known = _coconut_match_set_name_known  #415 (line in Coconut source)

                return _coconut_tail_call_of(known.get)(tp, T.Any)  #415 (line in Coconut source)

        if not _coconut_match_check_1:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if TYPE_CHECKING:  #416 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #416 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #416 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_sentinel  #416 (line in Coconut source)
                tp = _coconut_sentinel  #416 (line in Coconut source)
                known = _coconut_sentinel  #416 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #416 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #416 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #416 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_6  #416 (line in Coconut source)
                if not _coconut_match_kwargs:  #416 (line in Coconut source)
                    _coconut_match_check_1 = True  #416 (line in Coconut source)
            if _coconut_match_check_1:  #416 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #416 (line in Coconut source)
                known = _coconut_match_set_name_known  #416 (line in Coconut source)
                if T.get_origin(tp) is not None and getattr(tp, "__parameters__", ()):  #416 (line in Coconut source)

                    return tp[tuple((known.get(param, T.Any) for param in tp.__parameters__))]  #417 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut_match_check_1 = False  #416 (line in Coconut source)

        if not _coconut_match_check_1:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #418 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #418 (line in Coconut source)
                tp = _coconut_sentinel  #418 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #418 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_1 = True  #418 (line in Coconut source)
            if _coconut_match_check_1:  #418 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #418 (line in Coconut source)

                return tp  #418 (line in Coconut source)



        if _coconut_match_check_1 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _substitute:', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)




def field_types(cls: T.Any, args: T.Tuple[T.Any, ...]=(), owner: T.Any=None) -> T.Dict[str, T.Any]:  #421 (line in Coconut source)
    """
    The type of each field of a data type, from its annotations (T.Any for
    a field with none), given the arguments of the type if it's generic:
    with data Box[A](x: A, ys: list[A]), field_types(Box, (int,)) is
    {"x": int, "ys": list[int]}. For a variant of a union, args are those
    of the union, which is given as owner.
    """  #428 (line in Coconut source)
    _coconut_where_hints_0 = T.get_type_hints(cls) if (hasattr)(cls, "__annotations__") else {}  #430 (line in Coconut source)
    _coconut_where_known_0 = dict(zip(getattr((cls if owner is None else owner), "__parameters__", ()), args))  #431 (line in Coconut source)


    return {name: _substitute(unalias(_coconut_where_hints_0.get(name, T.Any)), _coconut_where_known_0) for name in cls._fields}  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_types)  #421 (line in Coconut source)


__all__ = [  #434 (line in Coconut source)
    "field_types",  #435 (line in Coconut source)
    "is_alias",  #436 (line in Coconut source)
    "unalias",  #437 (line in Coconut source)
    "type_parts",  #438 (line in Coconut source)
    "of",  #439 (line in Coconut source)
    "curried",  #440 (line in Coconut source)
    "uncurried",  #441 (line in Coconut source)
    "readable_constructors",  #442 (line in Coconut source)
    "readable_function",  #443 (line in Coconut source)
    "readable_infix_constructors",  #444 (line in Coconut source)
    "deriving",  #445 (line in Coconut source)
    "derivingOrd",  #446 (line in Coconut source)
    "derivingBoundedEnum",  #447 (line in Coconut source)
    "definesBind",  #448 (line in Coconut source)
    "definesReturn"]  #449 (line in Coconut source)
