#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbfe3b9a5

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from classes.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #27 (line in Coconut source)
from collections.abc import Iterator as _Iterator  #27 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #27 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


# Placeholders for return-type polymorphism:


class Polymorphic():  #45 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #49 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #52 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #53 (line in Coconut source)
        raise NotImplementedError  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)
def _type_of(example: T.Any) -> type:  #57 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #60 (line in Coconut source)

def _is_plain_tuple(example: T.Any) -> bool:  #61 (line in Coconut source)
    return _type_of(example) is tuple  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #64 (line in Coconut source)

def _is_function(obj: T.Any) -> bool:  #65 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #66 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #69 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def _rebuild_string(cls: type, items: T.Tuple[T.Any, ...]) -> T.Any:  #70 (line in Coconut source)
    """Rebuild a string type, falling back to a list if the items don't fit (as for [Char] in Haskell)."""  #71 (line in Coconut source)
    if issubclass(cls, str):  #72 (line in Coconut source)
        return "".join(items) if all(((isinstance)(x, str) and len(x) == 1 for x in items)) else list(items)  #73 (line in Coconut source)
    if all(((isinstance)(x, int) and 0 <= x < 256 for x in items)):  #74 (line in Coconut source)
        return bytearray(items) if issubclass(cls, bytearray) else bytes(items)  #75 (line in Coconut source)
    return _coconut_tail_call(list, items)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_string)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def rebuild(example: T.Any, items: T.Iterable[T.Any]) -> T.Any:  #79 (line in Coconut source)
    """Build a container like example (an instance or a type) holding items."""  #80 (line in Coconut source)
    cls = _type_of(example)  #81 (line in Coconut source)
    if issubclass(cls, (str, bytes, bytearray)):  #82 (line in Coconut source)
        return _coconut_tail_call(_rebuild_string, cls, tuple(items))  #83 (line in Coconut source)
    if issubclass(cls, range):  #84 (line in Coconut source)
        return _coconut_tail_call(list, items)  #85 (line in Coconut source)
    if issubclass(cls, _Mapping):  #86 (line in Coconut source)
        return _coconut_tail_call(cls, items)  # type: ignore  #87 (line in Coconut source)
    if issubclass(cls, _Iterator) or not issubclass(cls, _Iterable):  #88 (line in Coconut source)
        return _coconut_tail_call(iter, tuple(items))  #89 (line in Coconut source)
    return _coconut_tail_call(makedata, cls, *items, fallback_to_init=True)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rebuild)  #92 (line in Coconut source)

def _no_instance(cls_name: str, example: T.Any) -> T.NoReturn:  #93 (line in Coconut source)
    raise TypeError("no " + cls_name + " instance for " + repr(_type_of(example)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_instance)  #96 (line in Coconut source)

def is_expected(x: T.Any) -> bool:  #97 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #101 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #108 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def pure_as(x: T.Any, example: T.Any) -> T.Any:  #109 (line in Coconut source)
    """Implementation of pure(x) at the type of example."""  #110 (line in Coconut source)
    if (hasattr)(example, "__pure__"):  #111 (line in Coconut source)
        return _coconut_tail_call(example.__pure__, x)  #112 (line in Coconut source)
    if is_expected(example):  #113 (line in Coconut source)
        return _coconut_tail_call(type(example), x)  #114 (line in Coconut source)
    if example is Expected:  #115 (line in Coconut source)
        return _coconut_tail_call(Expected, x)  #116 (line in Coconut source)
    if _is_function(example) and not (isinstance)(example, type):  #117 (line in Coconut source)
        return _coconut_tail_call(const, x)  #118 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #119 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, (x,))  #120 (line in Coconut source)
    _no_instance("Applicative", example)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_as)  #123 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def fail_as(msg: str, example: T.Any) -> T.Any:  #124 (line in Coconut source)
    """Implementation of fail(msg) at the type of example."""  #125 (line in Coconut source)
    if (hasattr)(example, "__fail__"):  #126 (line in Coconut source)
        return _coconut_tail_call(example.__fail__, msg)  #127 (line in Coconut source)
    if is_expected(example):  #128 (line in Coconut source)
        return _coconut_tail_call(type(example), error=ValueError(msg))  #129 (line in Coconut source)
    if example is Expected:  #130 (line in Coconut source)
        return _coconut_tail_call(Expected, error=ValueError(msg))  #131 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #132 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #133 (line in Coconut source)
    raise ValueError(msg)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail_as)  #136 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def mempty_as(example: T.Any) -> T.Any:  #137 (line in Coconut source)
    """Implementation of mempty at the type of example."""  #138 (line in Coconut source)
    if (hasattr)(example, "__mempty__"):  #139 (line in Coconut source)
        return _coconut_tail_call(example.__mempty__)  #140 (line in Coconut source)
    if example is None or example is type(None):  #141 (line in Coconut source)
        return None  #142 (line in Coconut source)
    if _is_plain_tuple(example) and not (isinstance)(example, type):  #143 (line in Coconut source)
        return _coconut_tail_call(tuple, (mempty_as(x) for x in example))  #144 (line in Coconut source)
    if _is_function(example) and not (isinstance)(example, type):  #145 (line in Coconut source)
        return _coconut_tail_call(const, mempty)  #146 (line in Coconut source)
    if issubclass(_type_of(example), (bool, int, float, complex)):  #147 (line in Coconut source)
        raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #148 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #151 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #152 (line in Coconut source)
    _no_instance("Monoid", example)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mempty_as)  #155 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def empty_as(example: T.Any) -> T.Any:  #156 (line in Coconut source)
    """Implementation of empty (the Alternative identity) at the type of example."""  #157 (line in Coconut source)
    if (hasattr)(example, "__empty__"):  #158 (line in Coconut source)
        return _coconut_tail_call(example.__empty__)  #159 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #160 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #161 (line in Coconut source)
    _no_instance("Alternative", example)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty_as)  #164 (line in Coconut source)

class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #165 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #169 (line in Coconut source)

    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('val',)  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)

    @_coconut_tco  #171 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #171 (line in Coconut source)
        return _coconut_tail_call(pure_as, self.val, example)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #174 (line in Coconut source)
        return _coconut_tail_call(Pure, func(self.val))  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #177 (line in Coconut source)
        return _coconut_tail_call(func, self.val)  #178 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #180 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #181 (line in Coconut source)
        return self.val  #182 (line in Coconut source)


    def __repr__(self) -> str:  #184 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #185 (line in Coconut source)



class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #188 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #192 (line in Coconut source)

    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('msg',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #188 (line in Coconut source)

    @_coconut_tco  #194 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #194 (line in Coconut source)
        return _coconut_tail_call(fail_as, self.msg, example)  #195 (line in Coconut source)


    def __bool__(self) -> bool:  #197 (line in Coconut source)
        return False  #197 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #199 (line in Coconut source)
        return self  #199 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #201 (line in Coconut source)
        return self  #201 (line in Coconut source)


    def __toList__(self) -> T.Iterable[T.Any]:  #203 (line in Coconut source)
        return ()  #203 (line in Coconut source)


    def __repr__(self) -> str:  #205 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #206 (line in Coconut source)



class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #209 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #214 (line in Coconut source)

    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)

    @_coconut_tco  #216 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #216 (line in Coconut source)
        return _coconut_tail_call(self.op, (asTypeOf)(self.inner, example))  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #219 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #220 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #222 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #223 (line in Coconut source)


    def __repr__(self) -> str:  #225 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #225 (line in Coconut source)



class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #228 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #232 (line in Coconut source)

    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('m',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #228 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #234 (line in Coconut source)
        return example.__lift__(self.m) if (hasattr)(example, "__lift__") else _no_instance("MonadTrans", example)  #235 (line in Coconut source)


    @_coconut_tco  #237 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #237 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #238 (line in Coconut source)


    @_coconut_tco  #240 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #240 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #241 (line in Coconut source)


    def __repr__(self) -> str:  #243 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #243 (line in Coconut source)



class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #246 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #250 (line in Coconut source)

    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('io',)  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #246 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #252 (line in Coconut source)
        return example.__liftIO__(self.io) if (hasattr)(example, "__liftIO__") else _no_instance("MonadIO", example)  #253 (line in Coconut source)


    @_coconut_tco  #255 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #255 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #256 (line in Coconut source)


    @_coconut_tco  #258 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #258 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #259 (line in Coconut source)


    def __repr__(self) -> str:  #261 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #261 (line in Coconut source)



@_coconut_tco  #264 (line in Coconut source)
def lift(m: T.Any) -> T.Any:  #264 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #268 (line in Coconut source)
    return _coconut_tail_call(Lift, m)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #271 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def liftIO(io: T.Any) -> T.Any:  #272 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #277 (line in Coconut source)
    return _coconut_tail_call(LiftIO, io)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #280 (line in Coconut source)

class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #281 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #285 (line in Coconut source)

    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ()  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #281 (line in Coconut source)

    @_coconut_tco  #287 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #287 (line in Coconut source)
        return _coconut_tail_call(mempty_as, example)  #288 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #290 (line in Coconut source)
        return other  #290 (line in Coconut source)


    def __repr__(self) -> str:  #292 (line in Coconut source)
        return "mempty"  #292 (line in Coconut source)



class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #295 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #299 (line in Coconut source)

    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ()  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #295 (line in Coconut source)

    @_coconut_tco  #301 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #301 (line in Coconut source)
        return _coconut_tail_call(empty_as, example)  #302 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #304 (line in Coconut source)
        return self  #304 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #306 (line in Coconut source)
        return self  #306 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #308 (line in Coconut source)
        return other  #308 (line in Coconut source)


    def __repr__(self) -> str:  #310 (line in Coconut source)
        return "empty"  #310 (line in Coconut source)


#: mempty :: Monoid a => a

mempty: T.Any = Mempty()  #314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def pure(x: T.Any) -> T.Any:  #320 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #326 (line in Coconut source)
    return _coconut_tail_call(Pure, x)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #329 (line in Coconut source)

return_ = pure  #330 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def fail(msg: str) -> T.Any:  #333 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #337 (line in Coconut source)
    return _coconut_tail_call(Fail, msg)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #340 (line in Coconut source)

_RESOLUTION_LIMIT = 8  #341 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #344 (line in Coconut source)
    def _coconut_mock_0(x, y, depth=_coconut_sentinel):  # type: (...) -> _coconut.typing.Any  #345 (line in Coconut source)
        if depth is _coconut_sentinel: depth = _coconut_recursive_func_15._coconut_tco_func.__defaults__[0]  # type: ignore  #345 (line in Coconut source)
        return (x, y, depth,)  #345 (line in Coconut source)
    while True:  #345 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #345 (line in Coconut source)
            try:  #346 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_15  #346 (line in Coconut source)
            except _coconut.NameError:  #346 (line in Coconut source)
                _coconut_tre_check_0 = False  #346 (line in Coconut source)
            if _coconut_tre_check_0:  #346 (line in Coconut source)
                (x, y, depth,) = _coconut_mock_0(x.resolve_as(y), y, depth + 1)  #346 (line in Coconut source)
                continue  #346 (line in Coconut source)
            else:  #346 (line in Coconut source)
                return _coconut_tail_call(_resolve, x.resolve_as(y), y, depth + 1)  #346 (line in Coconut source)

        return x  #347 (line in Coconut source)
        return None  #348 (line in Coconut source)


_coconut_recursive_func_15 = _resolve  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #349 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #350 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #355 (line in Coconut source)
    return _coconut_tail_call(_resolve, x, y)  #356 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #361 (line in Coconut source)

_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #362 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #362 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #362 (line in Coconut source)
    """Anything with an __fmap__ method."""  #363 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0) -> _coconut_typevar_R_0:  #364 (line in Coconut source)
        return bot  #364 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #366 (line in Coconut source)
def _fmap(func: T.Any, obj: T.Any) -> T.Any:  #367 (line in Coconut source)
    return (_coconut_forward_compose(obj, func) if not (hasattr)(obj, "__fmap__") and _is_function(obj) else rebuild(obj, map(func, obj)) if (isinstance)(obj, (str, bytes, bytearray)) else rebuild(obj, ((k, func(v)) for k, v in obj.items())) if (isinstance)(obj, _Mapping) and not (hasattr)(obj, "__fmap__") else _builtin_fmap(func, obj))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fmap)  #376 (line in Coconut source)

if TYPE_CHECKING:  #377 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #377 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #377 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #377 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_1, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_1]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut.typing.overload  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def fmap(*_coconut_args, **_coconut_kwargs):  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #377 (line in Coconut source)
else:  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    @_coconut_mark_as_match  #382 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #377 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #377 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #377 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #377 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #377 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #377 (line in Coconut source)
        if not _coconut_match_check_0:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #390 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #390 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                func = _coconut_sentinel  #390 (line in Coconut source)
                obj = _coconut_sentinel  #390 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "func" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "obj" in _coconut_match_kwargs)) == 1):  #390 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #390 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #390 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #390 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_1  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_0 = True  #390 (line in Coconut source)
            if _coconut_match_check_0:  #390 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #390 (line in Coconut source)
                    func = _coconut_match_set_name_func  #390 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #390 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #390 (line in Coconut source)

            if _coconut_match_check_0:  #390 (line in Coconut source)

                    return _coconut_tail_call(_fmap, func, obj)  #390 (line in Coconut source)



        if _coconut_match_check_0 is False:  #377 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #377 (line in Coconut source)




@_coconut_tco  #393 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #393 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #397 (line in Coconut source)
    return _coconut_tail_call(fmap, const(x), obj)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #400 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #401 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #406 (line in Coconut source)
    return _coconut_tail_call(fmap, func, obj)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #409 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #410 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #415 (line in Coconut source)
    return _coconut_tail_call(fmapConst, x, obj)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #418 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #419 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #423 (line in Coconut source)
    return _coconut_tail_call(fmapConst, (), obj)  #424 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #429 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #430 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #436 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #437 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #438 (line in Coconut source)
    if (hasattr)(resolved_fs, "__ap__"):  #439 (line in Coconut source)
        return _coconut_tail_call(resolved_fs.__ap__, resolved_xs)  #440 (line in Coconut source)
    return _coconut_tail_call((bind), resolved_fs, (lambda f: fmap(f, resolved_xs)))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #443 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #444 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #444 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #444 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #447 (line in Coconut source)
    return _coconut_tail_call(fmap, func, xs)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #450 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #451 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #451 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #451 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #451 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #455 (line in Coconut source)
    return _coconut_tail_call((ap), fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #458 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #459 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #462 (line in Coconut source)
    return _coconut_tail_call((ap), (ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #465 (line in Coconut source)

@_coconut_tco  #466 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #466 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #470 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda _, y: y, xs, ys)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #473 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #474 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #478 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda x, _: x, xs, ys)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #481 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #482 (line in Coconut source)
    return _coconut_tail_call(f, x)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #484 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #489 (line in Coconut source)
    return _coconut_tail_call(liftA2, _apply_to, xs, fs)  #490 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #495 (line in Coconut source)

_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #496 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #496 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #496 (line in Coconut source)
    """Anything with a __bind__ method."""  #497 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2) -> _coconut_typevar_R_2:  #498 (line in Coconut source)
        return bot  #498 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #500 (line in Coconut source)
def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #501 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #504 (line in Coconut source)

def _foldable_items(xs: T.Any) -> T.Iterable[T.Any]:  #505 (line in Coconut source)
    return xs.__toList__() if (hasattr)(xs, "__toList__") else xs  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #508 (line in Coconut source)

def _is_polymorphic_monad(m: T.Any) -> bool:  #509 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (hasattr)(m, "__bind__")  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #512 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def _bind(m: T.Any, func: T.Any) -> T.Any:  #513 (line in Coconut source)
    if _is_polymorphic_monad(m):  #514 (line in Coconut source)
        return _coconut_tail_call(m.__bind__, func)  #515 (line in Coconut source)
    resolving_func = lambda x: (asTypeOf)(func(x), m)  #516 (line in Coconut source)
    if (hasattr)(m, "__bind__"):  #517 (line in Coconut source)
        return _coconut_tail_call(m.__bind__, resolving_func)  #518 (line in Coconut source)
    if (hasattr)(m, "__join__"):  #519 (line in Coconut source)
        return _coconut_tail_call(_builtin_fmap(resolving_func, m).__join__)  #520 (line in Coconut source)
    if is_expected(m):  #521 (line in Coconut source)
        return _coconut_tail_call(m.and_then, resolving_func)  #522 (line in Coconut source)
    if _is_function(m):  #523 (line in Coconut source)
        return lambda r: func(m(r))(r)  #524 (line in Coconut source)
    if (isinstance)(m, _Iterator):  #525 (line in Coconut source)
        return _coconut_tail_call(_flat_items, m, func)  #526 (line in Coconut source)
    if (isinstance)(m, _Iterable):  #527 (line in Coconut source)
        return _coconut_tail_call(rebuild, m, _flat_items(m, func))  #528 (line in Coconut source)
    _no_instance("Monad", m)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #531 (line in Coconut source)

if TYPE_CHECKING:  #532 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #532 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #532 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #532 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #532 (line in Coconut source)
    @_coconut.typing.overload  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #532 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
    @_coconut.typing.overload  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #532 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
    @_coconut.typing.overload  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_5, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #532 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
    @_coconut.typing.overload  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #532 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    def bind(*_coconut_args, **_coconut_kwargs):  #532 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #532 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #532 (line in Coconut source)
else:  #532 (line in Coconut source)
    @_coconut_tco  #532 (line in Coconut source)
    @_coconut_mark_as_match  #539 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #532 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #532 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #532 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #532 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #532 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #532 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #532 (line in Coconut source)
        if not _coconut_match_check_1:  #544 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #544 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #544 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                m = _coconut_sentinel  #544 (line in Coconut source)
                func = _coconut_sentinel  #544 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "m" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "func" in _coconut_match_kwargs)) == 1):  #544 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #544 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #544 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #544 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #544 (line in Coconut source)
                if not _coconut_match_kwargs:  #544 (line in Coconut source)
                    _coconut_match_check_1 = True  #544 (line in Coconut source)
            if _coconut_match_check_1:  #544 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #544 (line in Coconut source)
                    m = _coconut_match_set_name_m  #544 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #544 (line in Coconut source)
                    func = _coconut_match_set_name_func  #544 (line in Coconut source)

            if _coconut_match_check_1:  #544 (line in Coconut source)

                    return _coconut_tail_call(_bind, m, func)  #544 (line in Coconut source)



        if _coconut_match_check_1 is False:  #532 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #532 (line in Coconut source)




@_coconut_tco  #547 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #547 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #551 (line in Coconut source)
    return _coconut_tail_call((bind), m, func)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #554 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def seqM(m1: T.Any, m2: T.Any) -> T.Any:  #555 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #559 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda _: m2))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #562 (line in Coconut source)

def join(mm: T.Any) -> T.Any:  #563 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #568 (line in Coconut source)
    return mm.__join__() if (hasattr)(mm, "__join__") and not (hasattr)(mm, "__bind__") else (bind)(mm, ident)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #571 (line in Coconut source)

def kleisli(f: T.Any, g: T.Any) -> T.Callable[..., T.Any]:  #572 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #576 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #579 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> T.Callable[..., T.Any]:  #580 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #584 (line in Coconut source)
    return _coconut_tail_call(kleisli, f, g)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #587 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #588 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #588 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #588 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #591 (line in Coconut source)
    return _coconut_tail_call((bind), m, (lambda x: pure(func(x))))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #594 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #595 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #595 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #595 (line in Coconut source)

@_coconut_tco  #595 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #595 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #598 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #599 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #604 (line in Coconut source)

@_coconut_tco  #605 (line in Coconut source)
def _mappend(x: T.Any, y: T.Any) -> T.Any:  #605 (line in Coconut source)
    if (isinstance)(x, Mempty):  #606 (line in Coconut source)
        return y  #607 (line in Coconut source)
    if (isinstance)(y, Mempty):  #608 (line in Coconut source)
        return x  #609 (line in Coconut source)
    rx = (asTypeOf)(x, y)  #610 (line in Coconut source)
    ry = (asTypeOf)(y, rx)  #611 (line in Coconut source)
    if (hasattr)(rx, "__mappend__"):  #612 (line in Coconut source)
        return _coconut_tail_call(rx.__mappend__, ry)  #613 (line in Coconut source)
    if rx is None:  #614 (line in Coconut source)
        return None  #615 (line in Coconut source)
    if _is_plain_tuple(rx):  #616 (line in Coconut source)
        if len(rx) != len(ry):  #617 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #618 (line in Coconut source)
        return _coconut_tail_call(tuple, (_mappend(a, b) for a, b in zip(rx, ry)))  #619 (line in Coconut source)
    if (isinstance)(rx, (bool, int, float, complex)):  #620 (line in Coconut source)
        raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #621 (line in Coconut source)
    if (isinstance)(rx, (str, bytes, list)):  #624 (line in Coconut source)
        return rx + ry  #625 (line in Coconut source)
    if (isinstance)(rx, (set, frozenset)):  #626 (line in Coconut source)
        return rx | ry  #627 (line in Coconut source)
    if (isinstance)(rx, _Mapping):  #628 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ry.items(), lambda: rx.items()))))  #629 (line in Coconut source)
    if _is_function(rx):  #630 (line in Coconut source)
        return lambda *args, **kwargs: _mappend(rx(*args, **kwargs), ry(*args, **kwargs))  #631 (line in Coconut source)
    if (isinstance)(rx, _Iterator):  #632 (line in Coconut source)
        return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry))))  #633 (line in Coconut source)
    if (isinstance)(rx, _Iterable):  #634 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry)))))  #635 (line in Coconut source)
    _no_instance("Semigroup", rx)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mappend)  #638 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #639 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def mappend(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #639 (line in Coconut source)
    """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #647 (line in Coconut source)
    return _coconut_tail_call(_mappend, x, y)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappend)  #650 (line in Coconut source)

_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #651 (line in Coconut source)

@_coconut_tco  #651 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #651 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #654 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())), reversed(tuple(xs)))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #657 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #658 (line in Coconut source)

@_coconut_tco  #658 (line in Coconut source)
def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #658 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #661 (line in Coconut source)
    return _coconut_tail_call(reduce, mappend, xs)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #664 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #665 (line in Coconut source)

@_coconut_tco  #665 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #665 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #668 (line in Coconut source)
    if n <= 0:  #669 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #670 (line in Coconut source)
    return _coconut_tail_call((sconcat), (x,) * n)  #671 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #676 (line in Coconut source)

@_coconut_tco  #677 (line in Coconut source)
def alt(x: T.Any, y: T.Any) -> T.Any:  #677 (line in Coconut source)
    """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #683 (line in Coconut source)
    if (isinstance)(x, Empty):  #684 (line in Coconut source)
        return y  #685 (line in Coconut source)
    if (isinstance)(y, Empty):  #686 (line in Coconut source)
        return x  #687 (line in Coconut source)
    rx = (asTypeOf)(x, y)  #688 (line in Coconut source)
    ry = (asTypeOf)(y, rx)  #689 (line in Coconut source)
    if (hasattr)(rx, "__alt__"):  #690 (line in Coconut source)
        return _coconut_tail_call(rx.__alt__, ry)  #691 (line in Coconut source)
    if (isinstance)(rx, (Fail, Empty)):  #692 (line in Coconut source)
        return ry  #693 (line in Coconut source)
    if (isinstance)(rx, (str, bytes, list, tuple)):  #694 (line in Coconut source)
        return rx + ry  #695 (line in Coconut source)
    if (isinstance)(rx, _Iterator):  #696 (line in Coconut source)
        return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry))))  #697 (line in Coconut source)
    if (isinstance)(rx, _Iterable):  #698 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry)))))  #699 (line in Coconut source)
    _no_instance("Alternative", rx)  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alt)  #702 (line in Coconut source)

mplus = alt  #703 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #706 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #706 (line in Coconut source)


def guard(cond: bool) -> T.Any:  #709 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #712 (line in Coconut source)
    return pure(()) if cond else empty  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #715 (line in Coconut source)

@_coconut_tco  #716 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #716 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #720 (line in Coconut source)
    from prelude.base.types import Just  #721 (line in Coconut source)
    from prelude.base.types import nothing  #721 (line in Coconut source)
    return _coconut_tail_call((alt), fmap(Just, xs), pure(nothing))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #724 (line in Coconut source)

__all__ = ["bot", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #725 (line in Coconut source)
