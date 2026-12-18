#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28e1ac3c

# Compiled with Coconut version 3.3.1-post_dev8
# This file was compiled from ../../prelude-source/base/classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The core type class machinery of coconut-prelude.

Haskell's type classes are implemented as functions that dispatch on magic
methods, falling back on sensible default instances for Python's built-in
types. To make a type an instance of a class, define the corresponding magic
methods on it:

    Functor       __fmap__(self, func)            (Coconut's own fmap protocol)
    Applicative   __pure__(x) [static], __ap__(self, other) [optional]
    Monad         __bind__(self, func) or __join__(self)
    MonadFail     __fail__(msg) [static]
    MonadError    __throwError__(err) [static], __catchError__(self, handler)
                  (see Control.Monad.Except)
    MonadState    __state__(func) [static] (see Control.Monad.State.Class)
    MonadReader   __reader__(func) [static], __local__(self, func)
    MonadWriter   __writer__(aw) [static], __listen__(self), __pass__(self)
    Semigroup     __mappend__(self, other)
    Monoid        __mempty__() [static]
    Alternative   __empty__() [static], __alt__(self, other)
    Foldable      __toList__(self) [optional; defaults to __iter__]
    Traversable   __traverse__(self, func)

Haskell's return-type polymorphism (pure, return_, fail, mempty, empty) is
implemented with placeholder values (instances of Polymorphic) that become
values of the right type as soon as they meet a value of that type (see
asTypeOf). For example, mappend(Just([1]), mempty) == Just([1]) and
Just(1) `bind` (x => pure(x + 1)) == Just(2).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev8', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #31 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #32 (line in Coconut source)
from collections.abc import Iterator as _Iterator  #32 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #32 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


# Placeholders for return-type polymorphism:


class Polymorphic():  #50 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #54 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #57 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #58 (line in Coconut source)
        raise NotImplementedError  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #62 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #62 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #66 (line in Coconut source)
    return _type_of(example) is tuple  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #66 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #70 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #71 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _rebuild_string(cls: type, items: T.Tuple[T.Any, ...]) -> T.Any:  #75 (line in Coconut source)
    """Rebuild a string type, falling back to a list if the items don't fit (as for [Char] in Haskell)."""  #76 (line in Coconut source)
    if issubclass(cls, str):  #77 (line in Coconut source)
        if all(((isinstance)(x, str) and len(x) == 1 for x in items)):  #78 (line in Coconut source)
            return _coconut_tail_call("".join, items)  #78 (line in Coconut source)
        return list(items)  #78 (line in Coconut source)
    if all(((isinstance)(x, int) and 0 <= x < 256 for x in items)):  #79 (line in Coconut source)
        if issubclass(cls, bytearray):  #80 (line in Coconut source)
            return _coconut_tail_call(bytearray, items)  #80 (line in Coconut source)
        return bytes(items)  #80 (line in Coconut source)
    return list(items)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_string)  #75 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def rebuild(example: T.Any, items: T.Iterable[T.Any]) -> T.Any:  #84 (line in Coconut source)
    """Build a container like example (an instance or a type) holding items."""  #85 (line in Coconut source)
    cls = _type_of(example)  #86 (line in Coconut source)
    if issubclass(cls, (str, bytes, bytearray)):  #87 (line in Coconut source)
        return _coconut_tail_call(_rebuild_string, cls, tuple(items))  #88 (line in Coconut source)
    if issubclass(cls, range):  #89 (line in Coconut source)
        return list(items)  #90 (line in Coconut source)
    if issubclass(cls, _Mapping):  #91 (line in Coconut source)
        return _coconut_tail_call(cls, items)  # type: ignore  #92 (line in Coconut source)
    if issubclass(cls, _Iterator) or not issubclass(cls, _Iterable):  #93 (line in Coconut source)
        return iter(tuple(items))  #94 (line in Coconut source)
    return makedata(cls, *items, fallback_to_init=True)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rebuild)  #84 (line in Coconut source)


def _no_instance(cls_name: str, example: T.Any) -> T.NoReturn:  #98 (line in Coconut source)
    raise TypeError("no " + cls_name + " instance for " + repr(_type_of(example)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_instance)  #98 (line in Coconut source)


def is_expected(x: T.Any) -> bool:  #102 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #106 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #102 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def pure_as(x: T.Any, example: T.Any) -> T.Any:  #114 (line in Coconut source)
    """Implementation of pure(x) at the type of example."""  #115 (line in Coconut source)
    if (hasattr)(example, "__pure__"):  #116 (line in Coconut source)
        return _coconut_tail_call(example.__pure__, x)  #117 (line in Coconut source)
    if is_expected(example):  #118 (line in Coconut source)
        return _coconut_tail_call(type(example), x)  #119 (line in Coconut source)
    if example is Expected:  #120 (line in Coconut source)
        return _coconut_tail_call(Expected, x)  #121 (line in Coconut source)
    if _is_function(example) and not (isinstance)(example, type):  #122 (line in Coconut source)
        return const(x)  #123 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #124 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, (x,))  #125 (line in Coconut source)
    _no_instance("Applicative", example)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_as)  #114 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def fail_as(msg: str, example: T.Any) -> T.Any:  #129 (line in Coconut source)
    """Implementation of fail(msg) at the type of example."""  #130 (line in Coconut source)
    if (hasattr)(example, "__fail__"):  #131 (line in Coconut source)
        return _coconut_tail_call(example.__fail__, msg)  #132 (line in Coconut source)
    if is_expected(example):  #133 (line in Coconut source)
        return _coconut_tail_call(type(example), error=ValueError(msg))  #134 (line in Coconut source)
    if example is Expected:  #135 (line in Coconut source)
        return _coconut_tail_call(Expected, error=ValueError(msg))  #136 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #137 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #138 (line in Coconut source)
    raise ValueError(msg)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail_as)  #129 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def mempty_as(example: T.Any) -> T.Any:  #142 (line in Coconut source)
    """Implementation of mempty at the type of example."""  #143 (line in Coconut source)
    if (hasattr)(example, "__mempty__"):  #144 (line in Coconut source)
        return _coconut_tail_call(example.__mempty__)  #145 (line in Coconut source)
    if example is None or example is type(None):  #146 (line in Coconut source)
        return None  #147 (line in Coconut source)
    if _is_plain_tuple(example) and not (isinstance)(example, type):  #148 (line in Coconut source)
        return tuple((mempty_as(x) for x in example))  #149 (line in Coconut source)
    if _is_function(example) and not (isinstance)(example, type):  #150 (line in Coconut source)
        return const(mempty)  #151 (line in Coconut source)
    if issubclass(_type_of(example), (bool, int, float, complex)):  #152 (line in Coconut source)
        raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #153 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #156 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #157 (line in Coconut source)
    _no_instance("Monoid", example)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mempty_as)  #142 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def empty_as(example: T.Any) -> T.Any:  #161 (line in Coconut source)
    """Implementation of empty (the Alternative identity) at the type of example."""  #162 (line in Coconut source)
    if (hasattr)(example, "__empty__"):  #163 (line in Coconut source)
        return _coconut_tail_call(example.__empty__)  #164 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #165 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #166 (line in Coconut source)
    _no_instance("Alternative", example)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty_as)  #161 (line in Coconut source)


class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #170 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #174 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('val',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

    @_coconut_tco  #176 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #176 (line in Coconut source)
        return _coconut_tail_call(pure_as, self.val, example)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call(Pure, func(self.val))  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #182 (line in Coconut source)
        return _coconut_tail_call(func, self.val)  #183 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #185 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #186 (line in Coconut source)
        return self.val  #187 (line in Coconut source)


    def __repr__(self) -> str:  #189 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #190 (line in Coconut source)



class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #193 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #197 (line in Coconut source)

    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('msg',)  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

    @_coconut_tco  #199 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #199 (line in Coconut source)
        return _coconut_tail_call(fail_as, self.msg, example)  #200 (line in Coconut source)


    def __bool__(self) -> bool:  #202 (line in Coconut source)
        return False  #202 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #204 (line in Coconut source)
        return self  #204 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #206 (line in Coconut source)
        return self  #206 (line in Coconut source)


    def __toList__(self) -> T.Iterable[T.Any]:  #208 (line in Coconut source)
        return ()  #208 (line in Coconut source)


    def __repr__(self) -> str:  #210 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #211 (line in Coconut source)



class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #214 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #219 (line in Coconut source)

    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

    @_coconut_tco  #221 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #221 (line in Coconut source)
        return _coconut_tail_call(self.op, (asTypeOf)(self.inner, example))  #222 (line in Coconut source)


    @_coconut_tco  #224 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #224 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #225 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #227 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #228 (line in Coconut source)


    def __repr__(self) -> str:  #230 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #230 (line in Coconut source)



class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #233 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #237 (line in Coconut source)

    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('m',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #239 (line in Coconut source)
        if (hasattr)(example, "__lift__"):  #240 (line in Coconut source)
            return _coconut_tail_call(example.__lift__, self.m)  #240 (line in Coconut source)
        return _coconut_tail_call(_no_instance, "MonadTrans", example)  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #242 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #243 (line in Coconut source)


    @_coconut_tco  #245 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #245 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #246 (line in Coconut source)


    def __repr__(self) -> str:  #248 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #248 (line in Coconut source)



class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #251 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #255 (line in Coconut source)

    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('io',)  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #257 (line in Coconut source)
        if (hasattr)(example, "__liftIO__"):  #258 (line in Coconut source)
            return _coconut_tail_call(example.__liftIO__, self.io)  #258 (line in Coconut source)
        return _coconut_tail_call(_no_instance, "MonadIO", example)  #258 (line in Coconut source)


    @_coconut_tco  #260 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #260 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #261 (line in Coconut source)


    @_coconut_tco  #263 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #263 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #264 (line in Coconut source)


    def __repr__(self) -> str:  #266 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #266 (line in Coconut source)



@_coconut_tco  #269 (line in Coconut source)
def lift(m: T.Any) -> T.Any:  #269 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #273 (line in Coconut source)
    return _coconut_tail_call(Lift, m)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #269 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def liftIO(io: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #282 (line in Coconut source)
    return _coconut_tail_call(LiftIO, io)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #277 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #286 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #290 (line in Coconut source)

    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

    @_coconut_tco  #292 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #292 (line in Coconut source)
        return _coconut_tail_call(mempty_as, example)  #293 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #295 (line in Coconut source)
        return other  #295 (line in Coconut source)


    def __repr__(self) -> str:  #297 (line in Coconut source)
        return "mempty"  #297 (line in Coconut source)



class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #300 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #304 (line in Coconut source)

    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #306 (line in Coconut source)
        return _coconut_tail_call(empty_as, example)  #307 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #309 (line in Coconut source)
        return self  #309 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #311 (line in Coconut source)
        return self  #311 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #313 (line in Coconut source)
        return other  #313 (line in Coconut source)


    def __repr__(self) -> str:  #315 (line in Coconut source)
        return "empty"  #315 (line in Coconut source)


#: mempty :: Monoid a => a

mempty: T.Any = Mempty()  #319 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #319 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def pure(x: T.Any) -> T.Any:  #325 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #331 (line in Coconut source)
    return _coconut_tail_call(Pure, x)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #325 (line in Coconut source)


return_ = pure  #335 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def fail(msg: str) -> T.Any:  #338 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #342 (line in Coconut source)
    return _coconut_tail_call(Fail, msg)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #338 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #346 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #349 (line in Coconut source)
    def _coconut_mock_0(x, y, depth=_coconut_sentinel):  # type: (...) -> _coconut.typing.Any  #349 (line in Coconut source)
        if depth is _coconut_sentinel: depth = _coconut_recursive_func_0._coconut_tco_func.__defaults__[0]  # type: ignore  #349 (line in Coconut source)
        return (x, y, depth,)  #349 (line in Coconut source)
    while True:  #349 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #350 (line in Coconut source)
            try:  #351 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #351 (line in Coconut source)
            except _coconut.NameError:  #351 (line in Coconut source)
                _coconut_tre_check_0 = False  #351 (line in Coconut source)
            if _coconut_tre_check_0:  #351 (line in Coconut source)
                (x, y, depth,) = _coconut_mock_0(x.resolve_as(y), y, depth + 1)  #351 (line in Coconut source)
                continue  #351 (line in Coconut source)
            else:  #351 (line in Coconut source)
                return _coconut_tail_call(_resolve, x.resolve_as(y), y, depth + 1)  #351 (line in Coconut source)

        return x  #352 (line in Coconut source)
        return None  #349 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #349 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #355 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #360 (line in Coconut source)
    return _coconut_tail_call(_resolve, x, y)  #361 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #355 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #367 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #367 (line in Coconut source)
    """Anything with an __fmap__ method."""  #368 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0) -> _coconut_typevar_R_0:  #369 (line in Coconut source)
        return bot  #369 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #369 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def _fmap(func: T.Any, obj: T.Any) -> T.Any:  #372 (line in Coconut source)
    if not (hasattr)(obj, "__fmap__") and _is_function(obj):  #372 (line in Coconut source)
        return _coconut_tail_call(_coconut_forward_compose, obj, func)  #372 (line in Coconut source)
    if (isinstance)(obj, (str, bytes, bytearray)):  #372 (line in Coconut source)
        return _coconut_tail_call(rebuild, obj, map(func, obj))  #372 (line in Coconut source)
    if (isinstance)(obj, _Mapping) and not (hasattr)(obj, "__fmap__"):  #372 (line in Coconut source)
        return _coconut_tail_call(rebuild, obj, ((k, func(v)) for k, v in obj.items()))  #372 (line in Coconut source)
    return _coconut_tail_call(_builtin_fmap, func, obj)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fmap)  #372 (line in Coconut source)


if TYPE_CHECKING:  #382 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #382 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #382 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #382 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_1, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_1]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut.typing.overload  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def fmap(*_coconut_args, **_coconut_kwargs):  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_mark_as_match  #387 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #382 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #382 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #382 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #382 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #382 (line in Coconut source)
        if not _coconut_match_check_0:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #395 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #395 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                func = _coconut_sentinel  #395 (line in Coconut source)
                obj = _coconut_sentinel  #395 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("obj" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #395 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #395 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #395 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_1  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_0 = True  #395 (line in Coconut source)
            if _coconut_match_check_0:  #395 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #395 (line in Coconut source)
                    func = _coconut_match_set_name_func  #395 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #395 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #395 (line in Coconut source)

            if _coconut_match_check_0:  #395 (line in Coconut source)

                    return _coconut_tail_call(_fmap, func, obj)  #395 (line in Coconut source)



        if _coconut_match_check_0 is False:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #382 (line in Coconut source)




def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #398 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #402 (line in Coconut source)
    return fmap(const(x), obj)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #398 (line in Coconut source)


def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #406 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #411 (line in Coconut source)
    return fmap(func, obj)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #406 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #415 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #420 (line in Coconut source)
    return _coconut_tail_call(fmapConst, x, obj)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #415 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #424 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #428 (line in Coconut source)
    return _coconut_tail_call(fmapConst, (), obj)  #429 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #424 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #435 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #441 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #442 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #443 (line in Coconut source)
    if (hasattr)(resolved_fs, "__ap__"):  #444 (line in Coconut source)
        return _coconut_tail_call(resolved_fs.__ap__, resolved_xs)  #445 (line in Coconut source)
    return _coconut_tail_call((bind), resolved_fs, (lambda f: fmap(f, resolved_xs)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #435 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #449 (line in Coconut source)

def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #449 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #452 (line in Coconut source)
    return fmap(func, xs)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #449 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #456 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #456 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #456 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #456 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #460 (line in Coconut source)
    return _coconut_tail_call((ap), fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #456 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #464 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #467 (line in Coconut source)
    return _coconut_tail_call((ap), (ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #464 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #471 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #475 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda _, y: y, xs, ys)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #471 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #479 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #483 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda x, _: x, xs, ys)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #479 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #487 (line in Coconut source)
    return _coconut_tail_call(f, x)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #487 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #490 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #494 (line in Coconut source)
    return _coconut_tail_call(liftA2, _apply_to, xs, fs)  #495 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #490 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #501 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #501 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #501 (line in Coconut source)
    """Anything with a __bind__ method."""  #502 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2) -> _coconut_typevar_R_2:  #503 (line in Coconut source)
        return bot  #503 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #503 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #506 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #506 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def _foldable_items(xs: T.Any) -> T.Iterable[T.Any]:  #510 (line in Coconut source)
    if (hasattr)(xs, "__toList__"):  #511 (line in Coconut source)
        return _coconut_tail_call(xs.__toList__)  #511 (line in Coconut source)
    return xs  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #510 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #514 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (hasattr)(m, "__bind__")  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #514 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def _bind(m: T.Any, func: T.Any) -> T.Any:  #518 (line in Coconut source)
    if _is_polymorphic_monad(m):  #519 (line in Coconut source)
        return _coconut_tail_call(m.__bind__, func)  #520 (line in Coconut source)
    resolving_func = lambda x: (asTypeOf)(func(x), m)  #521 (line in Coconut source)
    if (hasattr)(m, "__bind__"):  #522 (line in Coconut source)
        return _coconut_tail_call(m.__bind__, resolving_func)  #523 (line in Coconut source)
    if (hasattr)(m, "__join__"):  #524 (line in Coconut source)
        return _coconut_tail_call(_builtin_fmap(resolving_func, m).__join__)  #525 (line in Coconut source)
    if is_expected(m):  #526 (line in Coconut source)
        return _coconut_tail_call(m.and_then, resolving_func)  #527 (line in Coconut source)
    if _is_function(m):  #528 (line in Coconut source)
        return lambda r: func(m(r))(r)  #529 (line in Coconut source)
    if (isinstance)(m, _Iterator):  #530 (line in Coconut source)
        return _coconut_tail_call(_flat_items, m, func)  #531 (line in Coconut source)
    if (isinstance)(m, _Iterable):  #532 (line in Coconut source)
        return _coconut_tail_call(rebuild, m, _flat_items(m, func))  #533 (line in Coconut source)
    _no_instance("Monad", m)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #518 (line in Coconut source)


if TYPE_CHECKING:  #537 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #537 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #537 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #537 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #537 (line in Coconut source)
    @_coconut.typing.overload  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #537 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #537 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #537 (line in Coconut source)
    @_coconut.typing.overload  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #537 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #537 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #537 (line in Coconut source)
    @_coconut.typing.overload  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_5, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #537 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #537 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #537 (line in Coconut source)
    @_coconut.typing.overload  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #537 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #537 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    def bind(*_coconut_args, **_coconut_kwargs):  #537 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #537 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #537 (line in Coconut source)
else:  #537 (line in Coconut source)
    @_coconut_tco  #537 (line in Coconut source)
    @_coconut_mark_as_match  #544 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #537 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #537 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #537 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #537 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #537 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #537 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #537 (line in Coconut source)
        if not _coconut_match_check_1:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #549 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #549 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                m = _coconut_sentinel  #549 (line in Coconut source)
                func = _coconut_sentinel  #549 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #549 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #549 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #549 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #549 (line in Coconut source)
                if not _coconut_match_kwargs:  #549 (line in Coconut source)
                    _coconut_match_check_1 = True  #549 (line in Coconut source)
            if _coconut_match_check_1:  #549 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #549 (line in Coconut source)
                    m = _coconut_match_set_name_m  #549 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #549 (line in Coconut source)
                    func = _coconut_match_set_name_func  #549 (line in Coconut source)

            if _coconut_match_check_1:  #549 (line in Coconut source)

                    return _coconut_tail_call(_bind, m, func)  #549 (line in Coconut source)



        if _coconut_match_check_1 is False:  #537 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #537 (line in Coconut source)




@_coconut_tco  #552 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #552 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #556 (line in Coconut source)
    return _coconut_tail_call((bind), m, func)  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #552 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def seqM(m1: T.Any, m2: T.Any) -> T.Any:  #560 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #564 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda _: m2))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #560 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #568 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #573 (line in Coconut source)
    if (hasattr)(mm, "__join__") and not (hasattr)(mm, "__bind__"):  #574 (line in Coconut source)
        return _coconut_tail_call(mm.__join__)  #574 (line in Coconut source)
    return _coconut_tail_call((bind), mm, ident)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #568 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> T.Callable[..., T.Any]:  #577 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #581 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #577 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> T.Callable[..., T.Any]:  #585 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #589 (line in Coconut source)
    return _coconut_tail_call(kleisli, f, g)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #585 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #593 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #593 (line in Coconut source)

@_coconut_tco  #593 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #593 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #596 (line in Coconut source)
    return _coconut_tail_call((bind), m, (lambda x: pure(func(x))))  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #593 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #600 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #600 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #600 (line in Coconut source)

@_coconut_tco  #600 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #600 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #603 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #604 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #600 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _mappend(x: T.Any, y: T.Any) -> T.Any:  #610 (line in Coconut source)
    if (isinstance)(x, Mempty):  #611 (line in Coconut source)
        return y  #612 (line in Coconut source)
    if (isinstance)(y, Mempty):  #613 (line in Coconut source)
        return x  #614 (line in Coconut source)
    rx = (asTypeOf)(x, y)  #615 (line in Coconut source)
    ry = (asTypeOf)(y, rx)  #616 (line in Coconut source)
    if (hasattr)(rx, "__mappend__"):  #617 (line in Coconut source)
        return _coconut_tail_call(rx.__mappend__, ry)  #618 (line in Coconut source)
    if rx is None:  #619 (line in Coconut source)
        return None  #620 (line in Coconut source)
    if _is_plain_tuple(rx):  #621 (line in Coconut source)
        if len(rx) != len(ry):  #622 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #623 (line in Coconut source)
        return tuple((_mappend(a, b) for a, b in zip(rx, ry)))  #624 (line in Coconut source)
    if (isinstance)(rx, (bool, int, float, complex)):  #625 (line in Coconut source)
        raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #626 (line in Coconut source)
    if (isinstance)(rx, (str, bytes, list)):  #629 (line in Coconut source)
        return rx + ry  #630 (line in Coconut source)
    if (isinstance)(rx, (set, frozenset)):  #631 (line in Coconut source)
        return rx | ry  #632 (line in Coconut source)
    if (isinstance)(rx, _Mapping):  #633 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ry.items(), lambda: rx.items()))))  #634 (line in Coconut source)
    if _is_function(rx):  #635 (line in Coconut source)
        return lambda *args, **kwargs: _mappend(rx(*args, **kwargs), ry(*args, **kwargs))  #636 (line in Coconut source)
    if (isinstance)(rx, _Iterator):  #637 (line in Coconut source)
        return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry))))  #638 (line in Coconut source)
    if (isinstance)(rx, _Iterable):  #639 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry)))))  #640 (line in Coconut source)
    _no_instance("Semigroup", rx)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mappend)  #610 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #644 (line in Coconut source)

@_coconut_tco  #644 (line in Coconut source)
def mappend(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #644 (line in Coconut source)
    """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #652 (line in Coconut source)
    return _coconut_tail_call(_mappend, x, y)  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappend)  #644 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #656 (line in Coconut source)

@_coconut_tco  #656 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #656 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #659 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())), reversed(tuple(xs)))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #656 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #663 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #663 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #666 (line in Coconut source)
    return reduce(mappend, xs)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #663 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #670 (line in Coconut source)

@_coconut_tco  #670 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #670 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #673 (line in Coconut source)
    if n <= 0:  #674 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #675 (line in Coconut source)
    return _coconut_tail_call((sconcat), (x,) * n)  #676 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #670 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def alt(x: T.Any, y: T.Any) -> T.Any:  #682 (line in Coconut source)
    """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #688 (line in Coconut source)
    if (isinstance)(x, Empty):  #689 (line in Coconut source)
        return y  #690 (line in Coconut source)
    if (isinstance)(y, Empty):  #691 (line in Coconut source)
        return x  #692 (line in Coconut source)
    rx = (asTypeOf)(x, y)  #693 (line in Coconut source)
    ry = (asTypeOf)(y, rx)  #694 (line in Coconut source)
    if (hasattr)(rx, "__alt__"):  #695 (line in Coconut source)
        return _coconut_tail_call(rx.__alt__, ry)  #696 (line in Coconut source)
    if (isinstance)(rx, (Fail, Empty)):  #697 (line in Coconut source)
        return ry  #698 (line in Coconut source)
    if (isinstance)(rx, (str, bytes, list, tuple)):  #699 (line in Coconut source)
        return rx + ry  #700 (line in Coconut source)
    if (isinstance)(rx, _Iterator):  #701 (line in Coconut source)
        return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry))))  #702 (line in Coconut source)
    if (isinstance)(rx, _Iterable):  #703 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry)))))  #704 (line in Coconut source)
    _no_instance("Alternative", rx)  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alt)  #682 (line in Coconut source)


mplus = alt  #708 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #711 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #711 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #714 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #717 (line in Coconut source)
    if cond:  #718 (line in Coconut source)
        return _coconut_tail_call(pure, ())  #718 (line in Coconut source)
    return empty  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #714 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #721 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #725 (line in Coconut source)
    from prelude.base.types import Just  #726 (line in Coconut source)
    from prelude.base.types import nothing  #726 (line in Coconut source)
    return _coconut_tail_call((alt), fmap(Just, xs), pure(nothing))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #721 (line in Coconut source)


__all__ = ["bot", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #730 (line in Coconut source)
