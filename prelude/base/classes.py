#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf326505b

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
    MonadError    __throwError__(err) [static], __catchError__(self, handler)
                  (see Control.Monad.Except)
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #28 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #29 (line in Coconut source)
from collections.abc import Iterator as _Iterator  #29 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #29 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


# Placeholders for return-type polymorphism:


class Polymorphic():  #47 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #51 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #54 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #55 (line in Coconut source)
        raise NotImplementedError  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)
def _type_of(example: T.Any) -> type:  #59 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #62 (line in Coconut source)

def _is_plain_tuple(example: T.Any) -> bool:  #63 (line in Coconut source)
    return _type_of(example) is tuple  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #66 (line in Coconut source)

def _is_function(obj: T.Any) -> bool:  #67 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #68 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #71 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _rebuild_string(cls: type, items: T.Tuple[T.Any, ...]) -> T.Any:  #72 (line in Coconut source)
    """Rebuild a string type, falling back to a list if the items don't fit (as for [Char] in Haskell)."""  #73 (line in Coconut source)
    if issubclass(cls, str):  #74 (line in Coconut source)
        return "".join(items) if all(((isinstance)(x, str) and len(x) == 1 for x in items)) else list(items)  #75 (line in Coconut source)
    if all(((isinstance)(x, int) and 0 <= x < 256 for x in items)):  #76 (line in Coconut source)
        return bytearray(items) if issubclass(cls, bytearray) else bytes(items)  #77 (line in Coconut source)
    return _coconut_tail_call(list, items)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_string)  #80 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def rebuild(example: T.Any, items: T.Iterable[T.Any]) -> T.Any:  #81 (line in Coconut source)
    """Build a container like example (an instance or a type) holding items."""  #82 (line in Coconut source)
    cls = _type_of(example)  #83 (line in Coconut source)
    if issubclass(cls, (str, bytes, bytearray)):  #84 (line in Coconut source)
        return _coconut_tail_call(_rebuild_string, cls, tuple(items))  #85 (line in Coconut source)
    if issubclass(cls, range):  #86 (line in Coconut source)
        return _coconut_tail_call(list, items)  #87 (line in Coconut source)
    if issubclass(cls, _Mapping):  #88 (line in Coconut source)
        return _coconut_tail_call(cls, items)  # type: ignore  #89 (line in Coconut source)
    if issubclass(cls, _Iterator) or not issubclass(cls, _Iterable):  #90 (line in Coconut source)
        return _coconut_tail_call(iter, tuple(items))  #91 (line in Coconut source)
    return _coconut_tail_call(makedata, cls, *items, fallback_to_init=True)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rebuild)  #94 (line in Coconut source)

def _no_instance(cls_name: str, example: T.Any) -> T.NoReturn:  #95 (line in Coconut source)
    raise TypeError("no " + cls_name + " instance for " + repr(_type_of(example)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_instance)  #98 (line in Coconut source)

def is_expected(x: T.Any) -> bool:  #99 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #103 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #110 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def pure_as(x: T.Any, example: T.Any) -> T.Any:  #111 (line in Coconut source)
    """Implementation of pure(x) at the type of example."""  #112 (line in Coconut source)
    if (hasattr)(example, "__pure__"):  #113 (line in Coconut source)
        return _coconut_tail_call(example.__pure__, x)  #114 (line in Coconut source)
    if is_expected(example):  #115 (line in Coconut source)
        return _coconut_tail_call(type(example), x)  #116 (line in Coconut source)
    if example is Expected:  #117 (line in Coconut source)
        return _coconut_tail_call(Expected, x)  #118 (line in Coconut source)
    if _is_function(example) and not (isinstance)(example, type):  #119 (line in Coconut source)
        return _coconut_tail_call(const, x)  #120 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #121 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, (x,))  #122 (line in Coconut source)
    _no_instance("Applicative", example)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_as)  #125 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def fail_as(msg: str, example: T.Any) -> T.Any:  #126 (line in Coconut source)
    """Implementation of fail(msg) at the type of example."""  #127 (line in Coconut source)
    if (hasattr)(example, "__fail__"):  #128 (line in Coconut source)
        return _coconut_tail_call(example.__fail__, msg)  #129 (line in Coconut source)
    if is_expected(example):  #130 (line in Coconut source)
        return _coconut_tail_call(type(example), error=ValueError(msg))  #131 (line in Coconut source)
    if example is Expected:  #132 (line in Coconut source)
        return _coconut_tail_call(Expected, error=ValueError(msg))  #133 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #134 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #135 (line in Coconut source)
    raise ValueError(msg)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail_as)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def mempty_as(example: T.Any) -> T.Any:  #139 (line in Coconut source)
    """Implementation of mempty at the type of example."""  #140 (line in Coconut source)
    if (hasattr)(example, "__mempty__"):  #141 (line in Coconut source)
        return _coconut_tail_call(example.__mempty__)  #142 (line in Coconut source)
    if example is None or example is type(None):  #143 (line in Coconut source)
        return None  #144 (line in Coconut source)
    if _is_plain_tuple(example) and not (isinstance)(example, type):  #145 (line in Coconut source)
        return _coconut_tail_call(tuple, (mempty_as(x) for x in example))  #146 (line in Coconut source)
    if _is_function(example) and not (isinstance)(example, type):  #147 (line in Coconut source)
        return _coconut_tail_call(const, mempty)  #148 (line in Coconut source)
    if issubclass(_type_of(example), (bool, int, float, complex)):  #149 (line in Coconut source)
        raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #150 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #153 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #154 (line in Coconut source)
    _no_instance("Monoid", example)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mempty_as)  #157 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def empty_as(example: T.Any) -> T.Any:  #158 (line in Coconut source)
    """Implementation of empty (the Alternative identity) at the type of example."""  #159 (line in Coconut source)
    if (hasattr)(example, "__empty__"):  #160 (line in Coconut source)
        return _coconut_tail_call(example.__empty__)  #161 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #162 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #163 (line in Coconut source)
    _no_instance("Alternative", example)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty_as)  #166 (line in Coconut source)

class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #167 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #171 (line in Coconut source)

    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('val',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)

    @_coconut_tco  #173 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #173 (line in Coconut source)
        return _coconut_tail_call(pure_as, self.val, example)  #174 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #176 (line in Coconut source)
        return _coconut_tail_call(Pure, func(self.val))  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call(func, self.val)  #180 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #182 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #183 (line in Coconut source)
        return self.val  #184 (line in Coconut source)


    def __repr__(self) -> str:  #186 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #187 (line in Coconut source)



class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #190 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #194 (line in Coconut source)

    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('msg',)  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)

    @_coconut_tco  #196 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #196 (line in Coconut source)
        return _coconut_tail_call(fail_as, self.msg, example)  #197 (line in Coconut source)


    def __bool__(self) -> bool:  #199 (line in Coconut source)
        return False  #199 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #201 (line in Coconut source)
        return self  #201 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #203 (line in Coconut source)
        return self  #203 (line in Coconut source)


    def __toList__(self) -> T.Iterable[T.Any]:  #205 (line in Coconut source)
        return ()  #205 (line in Coconut source)


    def __repr__(self) -> str:  #207 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #208 (line in Coconut source)



class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #211 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #216 (line in Coconut source)

    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)

    @_coconut_tco  #218 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #218 (line in Coconut source)
        return _coconut_tail_call(self.op, (asTypeOf)(self.inner, example))  #219 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #221 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #222 (line in Coconut source)


    @_coconut_tco  #224 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #224 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #225 (line in Coconut source)


    def __repr__(self) -> str:  #227 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #227 (line in Coconut source)



class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #230 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #234 (line in Coconut source)

    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('m',)  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #230 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #236 (line in Coconut source)
        return example.__lift__(self.m) if (hasattr)(example, "__lift__") else _no_instance("MonadTrans", example)  #237 (line in Coconut source)


    @_coconut_tco  #239 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #239 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #242 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #243 (line in Coconut source)


    def __repr__(self) -> str:  #245 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #245 (line in Coconut source)



class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #248 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #252 (line in Coconut source)

    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('io',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #254 (line in Coconut source)
        return example.__liftIO__(self.io) if (hasattr)(example, "__liftIO__") else _no_instance("MonadIO", example)  #255 (line in Coconut source)


    @_coconut_tco  #257 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #257 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #258 (line in Coconut source)


    @_coconut_tco  #260 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #260 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #261 (line in Coconut source)


    def __repr__(self) -> str:  #263 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #263 (line in Coconut source)



@_coconut_tco  #266 (line in Coconut source)
def lift(m: T.Any) -> T.Any:  #266 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #270 (line in Coconut source)
    return _coconut_tail_call(Lift, m)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #273 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def liftIO(io: T.Any) -> T.Any:  #274 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #279 (line in Coconut source)
    return _coconut_tail_call(LiftIO, io)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #282 (line in Coconut source)

class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #283 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #287 (line in Coconut source)

    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ()  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)

    @_coconut_tco  #289 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #289 (line in Coconut source)
        return _coconut_tail_call(mempty_as, example)  #290 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #292 (line in Coconut source)
        return other  #292 (line in Coconut source)


    def __repr__(self) -> str:  #294 (line in Coconut source)
        return "mempty"  #294 (line in Coconut source)



class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #297 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #301 (line in Coconut source)

    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ()  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #297 (line in Coconut source)

    @_coconut_tco  #303 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #303 (line in Coconut source)
        return _coconut_tail_call(empty_as, example)  #304 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #306 (line in Coconut source)
        return self  #306 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #308 (line in Coconut source)
        return self  #308 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #310 (line in Coconut source)
        return other  #310 (line in Coconut source)


    def __repr__(self) -> str:  #312 (line in Coconut source)
        return "empty"  #312 (line in Coconut source)


#: mempty :: Monoid a => a

mempty: T.Any = Mempty()  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #316 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #319 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #319 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def pure(x: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #328 (line in Coconut source)
    return _coconut_tail_call(Pure, x)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #331 (line in Coconut source)

return_ = pure  #332 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def fail(msg: str) -> T.Any:  #335 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #339 (line in Coconut source)
    return _coconut_tail_call(Fail, msg)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #342 (line in Coconut source)

_RESOLUTION_LIMIT = 8  #343 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #346 (line in Coconut source)
    def _coconut_mock_0(x, y, depth=_coconut_sentinel):  # type: (...) -> _coconut.typing.Any  #347 (line in Coconut source)
        if depth is _coconut_sentinel: depth = _coconut_recursive_func_15._coconut_tco_func.__defaults__[0]  # type: ignore  #347 (line in Coconut source)
        return (x, y, depth,)  #347 (line in Coconut source)
    while True:  #347 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #347 (line in Coconut source)
            try:  #348 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_15  #348 (line in Coconut source)
            except _coconut.NameError:  #348 (line in Coconut source)
                _coconut_tre_check_0 = False  #348 (line in Coconut source)
            if _coconut_tre_check_0:  #348 (line in Coconut source)
                (x, y, depth,) = _coconut_mock_0(x.resolve_as(y), y, depth + 1)  #348 (line in Coconut source)
                continue  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                return _coconut_tail_call(_resolve, x.resolve_as(y), y, depth + 1)  #348 (line in Coconut source)

        return x  #349 (line in Coconut source)
        return None  #350 (line in Coconut source)


_coconut_recursive_func_15 = _resolve  #350 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #351 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #352 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #357 (line in Coconut source)
    return _coconut_tail_call(_resolve, x, y)  #358 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #363 (line in Coconut source)

_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #364 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #364 (line in Coconut source)
    """Anything with an __fmap__ method."""  #365 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0) -> _coconut_typevar_R_0:  #366 (line in Coconut source)
        return bot  #366 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #368 (line in Coconut source)
def _fmap(func: T.Any, obj: T.Any) -> T.Any:  #369 (line in Coconut source)
    return (_coconut_forward_compose(obj, func) if not (hasattr)(obj, "__fmap__") and _is_function(obj) else rebuild(obj, map(func, obj)) if (isinstance)(obj, (str, bytes, bytearray)) else rebuild(obj, ((k, func(v)) for k, v in obj.items())) if (isinstance)(obj, _Mapping) and not (hasattr)(obj, "__fmap__") else _builtin_fmap(func, obj))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fmap)  #378 (line in Coconut source)

if TYPE_CHECKING:  #379 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #379 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #379 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #379 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_1, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_1]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut.typing.overload  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def fmap(*_coconut_args, **_coconut_kwargs):  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_mark_as_match  #384 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #379 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #379 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #379 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #379 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
        if not _coconut_match_check_0:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #392 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #392 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                func = _coconut_sentinel  #392 (line in Coconut source)
                obj = _coconut_sentinel  #392 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "func" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "obj" in _coconut_match_kwargs)) == 1):  #392 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #392 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #392 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #392 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_1  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_0 = True  #392 (line in Coconut source)
            if _coconut_match_check_0:  #392 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #392 (line in Coconut source)
                    func = _coconut_match_set_name_func  #392 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #392 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #392 (line in Coconut source)

            if _coconut_match_check_0:  #392 (line in Coconut source)

                    return _coconut_tail_call(_fmap, func, obj)  #392 (line in Coconut source)



        if _coconut_match_check_0 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #379 (line in Coconut source)




@_coconut_tco  #395 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #395 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #399 (line in Coconut source)
    return _coconut_tail_call(fmap, const(x), obj)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #402 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #403 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #408 (line in Coconut source)
    return _coconut_tail_call(fmap, func, obj)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #411 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #412 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #417 (line in Coconut source)
    return _coconut_tail_call(fmapConst, x, obj)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #420 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #421 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #425 (line in Coconut source)
    return _coconut_tail_call(fmapConst, (), obj)  #426 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #431 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #432 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #438 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #439 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #440 (line in Coconut source)
    if (hasattr)(resolved_fs, "__ap__"):  #441 (line in Coconut source)
        return _coconut_tail_call(resolved_fs.__ap__, resolved_xs)  #442 (line in Coconut source)
    return _coconut_tail_call((bind), resolved_fs, (lambda f: fmap(f, resolved_xs)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #445 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #446 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #446 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #449 (line in Coconut source)
    return _coconut_tail_call(fmap, func, xs)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #452 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #453 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #453 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #453 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #457 (line in Coconut source)
    return _coconut_tail_call((ap), fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #460 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #461 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #461 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #461 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #461 (line in Coconut source)

@_coconut_tco  #461 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #461 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #464 (line in Coconut source)
    return _coconut_tail_call((ap), (ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #467 (line in Coconut source)

@_coconut_tco  #468 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #468 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #472 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda _, y: y, xs, ys)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #475 (line in Coconut source)

@_coconut_tco  #476 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #476 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #480 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda x, _: x, xs, ys)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #483 (line in Coconut source)

@_coconut_tco  #484 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #484 (line in Coconut source)
    return _coconut_tail_call(f, x)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #486 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #487 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #491 (line in Coconut source)
    return _coconut_tail_call(liftA2, _apply_to, xs, fs)  #492 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #497 (line in Coconut source)

_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #498 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #498 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #498 (line in Coconut source)
    """Anything with a __bind__ method."""  #499 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2) -> _coconut_typevar_R_2:  #500 (line in Coconut source)
        return bot  #500 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #502 (line in Coconut source)
def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #503 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #506 (line in Coconut source)

def _foldable_items(xs: T.Any) -> T.Iterable[T.Any]:  #507 (line in Coconut source)
    return xs.__toList__() if (hasattr)(xs, "__toList__") else xs  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #510 (line in Coconut source)

def _is_polymorphic_monad(m: T.Any) -> bool:  #511 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (hasattr)(m, "__bind__")  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #514 (line in Coconut source)

@_coconut_tco  #515 (line in Coconut source)
def _bind(m: T.Any, func: T.Any) -> T.Any:  #515 (line in Coconut source)
    if _is_polymorphic_monad(m):  #516 (line in Coconut source)
        return _coconut_tail_call(m.__bind__, func)  #517 (line in Coconut source)
    resolving_func = lambda x: (asTypeOf)(func(x), m)  #518 (line in Coconut source)
    if (hasattr)(m, "__bind__"):  #519 (line in Coconut source)
        return _coconut_tail_call(m.__bind__, resolving_func)  #520 (line in Coconut source)
    if (hasattr)(m, "__join__"):  #521 (line in Coconut source)
        return _coconut_tail_call(_builtin_fmap(resolving_func, m).__join__)  #522 (line in Coconut source)
    if is_expected(m):  #523 (line in Coconut source)
        return _coconut_tail_call(m.and_then, resolving_func)  #524 (line in Coconut source)
    if _is_function(m):  #525 (line in Coconut source)
        return lambda r: func(m(r))(r)  #526 (line in Coconut source)
    if (isinstance)(m, _Iterator):  #527 (line in Coconut source)
        return _coconut_tail_call(_flat_items, m, func)  #528 (line in Coconut source)
    if (isinstance)(m, _Iterable):  #529 (line in Coconut source)
        return _coconut_tail_call(rebuild, m, _flat_items(m, func))  #530 (line in Coconut source)
    _no_instance("Monad", m)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #533 (line in Coconut source)

if TYPE_CHECKING:  #534 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #534 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #534 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #534 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #534 (line in Coconut source)
    @_coconut.typing.overload  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #534 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #534 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #534 (line in Coconut source)
    @_coconut.typing.overload  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #534 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #534 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #534 (line in Coconut source)
    @_coconut.typing.overload  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_5, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #534 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #534 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #534 (line in Coconut source)
    @_coconut.typing.overload  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #534 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #534 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def bind(*_coconut_args, **_coconut_kwargs):  #534 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #534 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #534 (line in Coconut source)
else:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    @_coconut_mark_as_match  #541 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #534 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #534 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #534 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #534 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #534 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #534 (line in Coconut source)
        if not _coconut_match_check_1:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #546 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #546 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                m = _coconut_sentinel  #546 (line in Coconut source)
                func = _coconut_sentinel  #546 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and (_coconut.sum((_coconut.len(_coconut_match_args) > 0, "m" in _coconut_match_kwargs)) == 1) and (_coconut.sum((_coconut.len(_coconut_match_args) > 1, "func" in _coconut_match_kwargs)) == 1):  #546 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #546 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #546 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #546 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #546 (line in Coconut source)
                if not _coconut_match_kwargs:  #546 (line in Coconut source)
                    _coconut_match_check_1 = True  #546 (line in Coconut source)
            if _coconut_match_check_1:  #546 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #546 (line in Coconut source)
                    m = _coconut_match_set_name_m  #546 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #546 (line in Coconut source)
                    func = _coconut_match_set_name_func  #546 (line in Coconut source)

            if _coconut_match_check_1:  #546 (line in Coconut source)

                    return _coconut_tail_call(_bind, m, func)  #546 (line in Coconut source)



        if _coconut_match_check_1 is False:  #534 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #534 (line in Coconut source)




@_coconut_tco  #549 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #549 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #553 (line in Coconut source)
    return _coconut_tail_call((bind), m, func)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #556 (line in Coconut source)

@_coconut_tco  #557 (line in Coconut source)
def seqM(m1: T.Any, m2: T.Any) -> T.Any:  #557 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #561 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda _: m2))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #564 (line in Coconut source)

def join(mm: T.Any) -> T.Any:  #565 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #570 (line in Coconut source)
    return mm.__join__() if (hasattr)(mm, "__join__") and not (hasattr)(mm, "__bind__") else (bind)(mm, ident)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #573 (line in Coconut source)

def kleisli(f: T.Any, g: T.Any) -> T.Callable[..., T.Any]:  #574 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #578 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #581 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> T.Callable[..., T.Any]:  #582 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #586 (line in Coconut source)
    return _coconut_tail_call(kleisli, f, g)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #589 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #590 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #590 (line in Coconut source)

@_coconut_tco  #590 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #590 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #593 (line in Coconut source)
    return _coconut_tail_call((bind), m, (lambda x: pure(func(x))))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #596 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #597 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #597 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #597 (line in Coconut source)

@_coconut_tco  #597 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #597 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #600 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #601 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #606 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def _mappend(x: T.Any, y: T.Any) -> T.Any:  #607 (line in Coconut source)
    if (isinstance)(x, Mempty):  #608 (line in Coconut source)
        return y  #609 (line in Coconut source)
    if (isinstance)(y, Mempty):  #610 (line in Coconut source)
        return x  #611 (line in Coconut source)
    rx = (asTypeOf)(x, y)  #612 (line in Coconut source)
    ry = (asTypeOf)(y, rx)  #613 (line in Coconut source)
    if (hasattr)(rx, "__mappend__"):  #614 (line in Coconut source)
        return _coconut_tail_call(rx.__mappend__, ry)  #615 (line in Coconut source)
    if rx is None:  #616 (line in Coconut source)
        return None  #617 (line in Coconut source)
    if _is_plain_tuple(rx):  #618 (line in Coconut source)
        if len(rx) != len(ry):  #619 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #620 (line in Coconut source)
        return _coconut_tail_call(tuple, (_mappend(a, b) for a, b in zip(rx, ry)))  #621 (line in Coconut source)
    if (isinstance)(rx, (bool, int, float, complex)):  #622 (line in Coconut source)
        raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #623 (line in Coconut source)
    if (isinstance)(rx, (str, bytes, list)):  #626 (line in Coconut source)
        return rx + ry  #627 (line in Coconut source)
    if (isinstance)(rx, (set, frozenset)):  #628 (line in Coconut source)
        return rx | ry  #629 (line in Coconut source)
    if (isinstance)(rx, _Mapping):  #630 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ry.items(), lambda: rx.items()))))  #631 (line in Coconut source)
    if _is_function(rx):  #632 (line in Coconut source)
        return lambda *args, **kwargs: _mappend(rx(*args, **kwargs), ry(*args, **kwargs))  #633 (line in Coconut source)
    if (isinstance)(rx, _Iterator):  #634 (line in Coconut source)
        return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry))))  #635 (line in Coconut source)
    if (isinstance)(rx, _Iterable):  #636 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry)))))  #637 (line in Coconut source)
    _no_instance("Semigroup", rx)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mappend)  #640 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #641 (line in Coconut source)

@_coconut_tco  #641 (line in Coconut source)
def mappend(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #641 (line in Coconut source)
    """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #649 (line in Coconut source)
    return _coconut_tail_call(_mappend, x, y)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappend)  #652 (line in Coconut source)

_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #653 (line in Coconut source)

@_coconut_tco  #653 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #653 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #656 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())), reversed(tuple(xs)))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #659 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #660 (line in Coconut source)

@_coconut_tco  #660 (line in Coconut source)
def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #660 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #663 (line in Coconut source)
    return _coconut_tail_call(reduce, mappend, xs)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #666 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #667 (line in Coconut source)

@_coconut_tco  #667 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #667 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #670 (line in Coconut source)
    if n <= 0:  #671 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #672 (line in Coconut source)
    return _coconut_tail_call((sconcat), (x,) * n)  #673 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #678 (line in Coconut source)

@_coconut_tco  #679 (line in Coconut source)
def alt(x: T.Any, y: T.Any) -> T.Any:  #679 (line in Coconut source)
    """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #685 (line in Coconut source)
    if (isinstance)(x, Empty):  #686 (line in Coconut source)
        return y  #687 (line in Coconut source)
    if (isinstance)(y, Empty):  #688 (line in Coconut source)
        return x  #689 (line in Coconut source)
    rx = (asTypeOf)(x, y)  #690 (line in Coconut source)
    ry = (asTypeOf)(y, rx)  #691 (line in Coconut source)
    if (hasattr)(rx, "__alt__"):  #692 (line in Coconut source)
        return _coconut_tail_call(rx.__alt__, ry)  #693 (line in Coconut source)
    if (isinstance)(rx, (Fail, Empty)):  #694 (line in Coconut source)
        return ry  #695 (line in Coconut source)
    if (isinstance)(rx, (str, bytes, list, tuple)):  #696 (line in Coconut source)
        return rx + ry  #697 (line in Coconut source)
    if (isinstance)(rx, _Iterator):  #698 (line in Coconut source)
        return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry))))  #699 (line in Coconut source)
    if (isinstance)(rx, _Iterable):  #700 (line in Coconut source)
        return _coconut_tail_call(rebuild, rx, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: rx), _coconut_eager_thunk(lambda: ry)))))  #701 (line in Coconut source)
    _no_instance("Alternative", rx)  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alt)  #704 (line in Coconut source)

mplus = alt  #705 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #708 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #708 (line in Coconut source)


def guard(cond: bool) -> T.Any:  #711 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #714 (line in Coconut source)
    return pure(()) if cond else empty  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #717 (line in Coconut source)

@_coconut_tco  #718 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #718 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #722 (line in Coconut source)
    from prelude.base.types import Just  #723 (line in Coconut source)
    from prelude.base.types import nothing  #723 (line in Coconut source)
    return _coconut_tail_call((alt), fmap(Just, xs), pure(nothing))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #726 (line in Coconut source)

__all__ = ["bot", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #727 (line in Coconut source)
