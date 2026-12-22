#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78372ab8

# Compiled with Coconut version 3.4.0-post_dev13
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
_coconut_header_info = ('3.4.0-post_dev13', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import inspect as _inspect  #7 (line in Coconut source)


# Haskell-style function application:


def _arity(func: _coconut.typing.Callable[..., T.Any], args: T.Tuple[T.Any, ...], kwargs: T.Dict[str, T.Any]) -> _coconut.typing.Optional[int]:  #13 (line in Coconut source)
    """
    The number of the given positional args that func can take right now,
    if it's fewer than were given or func needs more than were given,
    or None if func should just be called with them.
    """  #18 (line in Coconut source)
    try:  #19 (line in Coconut source)
        sig = _inspect.signature(func)  #20 (line in Coconut source)
    except (TypeError, ValueError):  #21 (line in Coconut source)
        return None  #22 (line in Coconut source)
    params = (tuple)(sig.parameters.values())  #23 (line in Coconut source)
    if any((p.kind == p.VAR_POSITIONAL for p in params)):  #24 (line in Coconut source)
        return None  #25 (line in Coconut source)
    try:  #26 (line in Coconut source)
        sig.bind(*args, **kwargs)  #27 (line in Coconut source)
        return None  #28 (line in Coconut source)
    except TypeError:  #29 (line in Coconut source)
        pass  #30 (line in Coconut source)
    max_positional = ((len)((tuple)((filter)(lambda p: p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD), params))))  #31 (line in Coconut source)
    if len(args) > max_positional:  #37 (line in Coconut source)
        return max_positional  #38 (line in Coconut source)
    try:  #39 (line in Coconut source)
        sig.bind_partial(*args, **kwargs)  #40 (line in Coconut source)
    except TypeError:  #41 (line in Coconut source)
        return None  #42 (line in Coconut source)
    return -1  # needs more arguments  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arity)  #13 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def of(func: _coconut.typing.Callable[..., T.Any], *args: T.Any, **kwargs: T.Any) -> T.Any:  #46 (line in Coconut source)
    """
    of :: (a -> b) -> a -> b
    -- of(func, *args, **kwargs) applies func to the given arguments as in
    --  Haskell function application: if func needs more arguments than it was
    --  given, the result is func partially applied to them (which you can keep
    --  applying with of), and if func takes fewer arguments than it was given,
    --  the leftover arguments are passed to the function func returns
    """  #54 (line in Coconut source)
    def _coconut_mock_0(func, *args, **kwargs):  # type: (...) -> _coconut.typing.Any  #46 (line in Coconut source)
        return (func, args, kwargs,)  #46 (line in Coconut source)
    while True:  #46 (line in Coconut source)
        n = _arity(func, args, kwargs)  #55 (line in Coconut source)
        if n is None:  #56 (line in Coconut source)
            return _coconut_tail_call_of(func)(*args, **kwargs)  #57 (line in Coconut source)
        if n < 0:  #58 (line in Coconut source)
            return curried(_coconut_partial(func, *args, **kwargs))  #59 (line in Coconut source)
        try:  #60 (line in Coconut source)
            _coconut_tre_check_0 = of is _coconut_recursive_func_0  #60 (line in Coconut source)
        except _coconut.NameError:  #60 (line in Coconut source)
            _coconut_tre_check_0 = False  #60 (line in Coconut source)
        if _coconut_tre_check_0:  #60 (line in Coconut source)
            (func, args, kwargs,) = _coconut_mock_0(func(*args[:n]), *args[n:], **kwargs)  #60 (line in Coconut source)
            continue  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            return _coconut_tail_call_of(of)(func(*args[:n]), *args[n:], **kwargs)  #60 (line in Coconut source)
        return None  #46 (line in Coconut source)


_coconut_recursive_func_0 = of  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(of)  #46 (line in Coconut source)


class curried(_coconut.collections.namedtuple("curried", ('func',))):  #63 (line in Coconut source)
    """
    curried(func) is the Haskell-style curried version of the Python function
    func, which can be applied to its arguments one at a time
    (curried(f)(x)(y)), all at once (curried(f)(x, y)), or anything in
    between, as in Haskell function application (see also of)
    """  #69 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('func',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    @_coconut_tco  #71 (line in Coconut source)
    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #71 (line in Coconut source)
        return _coconut_tail_call_of(of)(self.func, *args, **kwargs)  #72 (line in Coconut source)


    def __repr__(self) -> str:  #74 (line in Coconut source)
        return "curried(" + repr(self.func) + ")"  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

def uncurried(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #78 (line in Coconut source)
    """
    uncurried(func) turns a Haskell-style curried function, which takes its
    arguments one at a time, into a Python function that takes them all at once
    """  #82 (line in Coconut source)
    return lambda *args: reduce(lambda f, x: f(x), args, func)  #83 (line in Coconut source)


# Deriving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurried)  #78 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _class_name(cls: T.Any) -> str:  #89 (line in Coconut source)
    if (isinstance)(cls, str):  #90 (line in Coconut source)
        return cls  #90 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(cls, "__name__", repr(cls))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_name)  #89 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _set_attr(obj: T.Any, name: str, val: T.Any) -> None:  #93 (line in Coconut source)
    """Set obj.name = val; used only to add instances to classes, as deriving does."""  #94 (line in Coconut source)
    return _coconut_tail_call_of(setattr)(obj, name, val)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attr)  #93 (line in Coconut source)


def _set_attrs(classes: _coconut.typing.Iterable[T.Any], **attrs: T.Any) -> None:  #98 (line in Coconut source)
    """Set each of attrs on each of classes."""  #99 (line in Coconut source)
    consume((_set_attr(cls, name, val) for cls in classes for name, val in attrs.items()))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attrs)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _union_of(cls: type) -> _coconut.typing.Optional[type]:  #103 (line in Coconut source)
    """The union that cls is a variant of (or is), if any."""  #104 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(cls, "__union__", None)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_of)  #103 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _union_variants(union: type) -> T.Tuple[type, ...]:  #108 (line in Coconut source)
    """The variants of a union, in the order they're defined (none for anything else)."""  #109 (line in Coconut source)
    return _coconut_tail_call_of(union.__dict__.get)("__union_variants__", ())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_variants)  #108 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _constructors_of(types: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #113 (line in Coconut source)
    """Expand unions into their variants."""  #114 (line in Coconut source)
    if len(types) == 1 and not (hasattr)(types[0], "_fields"):  #115 (line in Coconut source)
        return _coconut_tail_call_of(_union_variants)(types[0])  #116 (line in Coconut source)
    return types  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors_of)  #113 (line in Coconut source)


def _derive_ord(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #120 (line in Coconut source)
    index = constructors.index  #121 (line in Coconut source)

    def key(x: T.Any) -> (_coconut.typing.Tuple[int, T.Tuple[T.Any, ...]]):  #123 (line in Coconut source)
        return (index(type(x)), (tuple)(tuple.__iter__(x)))  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(key, None, {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int})  #123 (line in Coconut source)


    def same_family(x: T.Any, y: T.Any) -> bool:  #126 (line in Coconut source)
        return type(x) in constructors and type(y) in constructors  #127 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_family, None, {"T": lambda: T, "bool": lambda: bool})  #126 (line in Coconut source)


    def compare(op: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #129 (line in Coconut source)
        return lambda x, y: op(key(x), key(y)) if same_family(x, y) else NotImplemented  #130 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare, None, {"_coconut": lambda: _coconut, "T": lambda: T, "bool": lambda: bool})  #129 (line in Coconut source)


    _set_attrs(constructors, __lt__=compare((_coconut.operator.lt)), __le__=compare((_coconut.operator.le)), __gt__=compare((_coconut.operator.gt)), __ge__=compare((_coconut.operator.ge)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_ord)  #120 (line in Coconut source)


def _derive_enum(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #135 (line in Coconut source)
    if any((con._fields for con in constructors)):  #136 (line in Coconut source)
        raise TypeError("can only derive Enum for types whose constructors are all nullary")  #137 (line in Coconut source)

    @_coconut_tco  #139 (line in Coconut source)
    def to_enum(n: int) -> T.Any:  #139 (line in Coconut source)
        if not 0 <= n < len(constructors):  #140 (line in Coconut source)
            raise ValueError("toEnum: bad argument " + repr(n) + " for " + repr(constructors))  #141 (line in Coconut source)
        return _coconut_tail_call_of(constructors[n])()  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_enum, None, {"int": lambda: int, "T": lambda: T})  #139 (line in Coconut source)


    _set_attrs((base,) + constructors if base is not None else constructors, __fromEnum__=lambda x: constructors.index(type(x)), __toEnum__=staticmethod(to_enum))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_enum)  #135 (line in Coconut source)


def _derive_bounded(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #151 (line in Coconut source)
    if any((con._fields for con in constructors)):  #152 (line in Coconut source)
        raise TypeError("can only derive Bounded for types whose constructors are all nullary")  #153 (line in Coconut source)
    _set_attrs((base,) + constructors if base is not None else constructors, __minBound__=staticmethod(lambda: constructors[0]()), __maxBound__=staticmethod(lambda: constructors[-1]()))  #154 (line in Coconut source)


#: the constructors that read knows about (see deriving(Read)), as {name:
#:  constructors with that name, most recently registered first}; read tries
#:  each, since different types can have constructors with the same name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_bounded)  #151 (line in Coconut source)


readable_constructors: T.Dict[str, T.Tuple[T.Any, ...]] = {}  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)

#: infix constructors that read understands, as {operator: (precedence, constructor)}
readable_infix_constructors: T.Dict[str, (_coconut.typing.Tuple[int, T.Any])] = {}  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


def _derive_read(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #170 (line in Coconut source)
    readable_constructors.update({con.__name__: (con,) + tuple((c for c in readable_constructors.get(con.__name__, ()) if c is not con)) for con in constructors})  # NOQA (registering constructors is how deriving Read works)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_read)  #170 (line in Coconut source)


def _derive_nothing(base: _coconut.typing.Optional[T.Any], constructors: T.Tuple[T.Any, ...]) -> None:  #179 (line in Coconut source)
    pass  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_nothing)  #179 (line in Coconut source)


_derivers: T.Dict[str, _coconut.typing.Callable[[_coconut.typing.Optional[T.Any], T.Tuple[T.Any, ...]], None]] = {"Eq": _derive_nothing, "Show": _derive_nothing, "Ord": _derive_ord, "Enum": _derive_enum, "Bounded": _derive_bounded, "Read": _derive_read}  # show already works on all data types  # data types already have structural equality  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # show already works on all data types  # data types already have structural equality  #183 (line in Coconut source)


def deriving(*classes: T.Any) -> _coconut.typing.Callable[..., None]:  #193 (line in Coconut source)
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
    and Bounded, or as strings of their names.
    """  #206 (line in Coconut source)
    names = ((tuple)((map)(_class_name, classes)))  #207 (line in Coconut source)
    unknown = ((tuple)((filter)(lambda n: n not in _derivers, names)))  #212 (line in Coconut source)
    if unknown:  #217 (line in Coconut source)
        raise TypeError("cannot derive " + ", ".join(unknown) + " (can derive " + ", ".join(_derivers) + ")")  #218 (line in Coconut source)

    def derive(*types: T.Any) -> None:  #220 (line in Coconut source)
        constructors = _constructors_of(types)  #221 (line in Coconut source)
        base = types[0] if len(types) == 1 and not (hasattr)(types[0], "_fields") else None  #222 (line in Coconut source)
        consume((_derivers[name](base, constructors) for name in names))  #223 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(derive, None, {"T": lambda: T})  #220 (line in Coconut source)


    return derive  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriving)  #193 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def derivingOrd(*types: T.Any) -> None:  #228 (line in Coconut source)
    """derivingOrd(MyType) is equivalent to deriving(Ord)(MyType)"""  #229 (line in Coconut source)
    return _coconut_tail_call_of(deriving("Ord"))(*types)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivingOrd)  #228 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def derivingBoundedEnum(*types: T.Any) -> None:  #233 (line in Coconut source)
    """derivingBoundedEnum(MyType) is equivalent to deriving(Bounded, Enum)(MyType)"""  #234 (line in Coconut source)
    return _coconut_tail_call_of(deriving("Bounded", "Enum"))(*types)  #235 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivingBoundedEnum)  #233 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='type', infer_variance=True)  #241 (line in Coconut source)

def definesBind(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #241 (line in Coconut source)
    """
    Decorator to declare that a data type defines __bind__ (and __pure__)
    and should get an __fmap__ method derived from them, if it doesn't
    already have one (since Coconut's fmap needs __fmap__).
    """  #246 (line in Coconut source)
    if not (hasattr)(cls, "__bind__"):  #247 (line in Coconut source)
        raise TypeError("definesBind requires a __bind__ method")  #248 (line in Coconut source)
    if not (hasattr)(cls, "__fmap__"):  #249 (line in Coconut source)
        if not (hasattr)(cls, "__pure__"):  #250 (line in Coconut source)
            raise TypeError("data types which define __bind__ must define either __fmap__ or __pure__")  #251 (line in Coconut source)
        _set_attr(cls, "__fmap__", lambda self, func: self.__bind__(lambda x: cls.__pure__(func(x))))  # type: ignore  #252 (line in Coconut source)
    return cls  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesBind)  #241 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", bound='type', infer_variance=True)  #256 (line in Coconut source)

def definesReturn(cls: _coconut_typevar_C_1) -> _coconut_typevar_C_1:  #256 (line in Coconut source)
    """
    A simple decorator to set __pure__ equal to __return__.
    """  #259 (line in Coconut source)
    if (hasattr)(cls, "__pure__"):  #260 (line in Coconut source)
        raise TypeError("data types which define __return__ cannot define __pure__")  #261 (line in Coconut source)
    _set_attr(cls, "__pure__", cls.__dict__["__return__"])  #262 (line in Coconut source)
    return cls  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definesReturn)  #256 (line in Coconut source)


def is_alias(tp: T.Any) -> bool:  #266 (line in Coconut source)
    """
    Whether tp is a type alias made by a type statement (type X = ...),
    which compiles to a TypeAliasType (backported where Python lacks it,
    so each Coconut package has its own class).
    """  #271 (line in Coconut source)
    return type(tp).__name__.endswith("TypeAliasType") and (hasattr)(tp, "__value__")  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_alias)  #266 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    def unalias(tp: T.Any) -> T.Any:  #275 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    """  #275 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'T.Any'})  #282 (line in Coconut source)
    def unalias(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)
        """
    The type that a type alias statement stands for, through any number of
    aliases (type P = Pair[int] with type Pair[A] = (A; A) is
    T.Tuple[int, int]); anything else is returned unchanged. This lets the
    functions that take a type as a value (coerce, typeRep, cast, random,
    decode, arbitrary, …) take types written in Coconut's type syntax.
    """  #275 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #275 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #275 (line in Coconut source)
        while True:  #275 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #275 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #275 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #275 (line in Coconut source)
            if not _coconut_match_check_0:  #284 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #284 (line in Coconut source)
                    tp = _coconut_sentinel  #284 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #284 (line in Coconut source)
                    if (is_alias)(_coconut_match_temp_0):  #284 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_0  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_0 = True  #284 (line in Coconut source)
                if _coconut_match_check_0:  #284 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #284 (line in Coconut source)

                    try:  #284 (line in Coconut source)
                        _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #284 (line in Coconut source)
                    except _coconut.NameError:  #284 (line in Coconut source)
                        _coconut_tre_check_0 = False  #284 (line in Coconut source)
                    if _coconut_tre_check_0:  #284 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(tp.__value__)  #284 (line in Coconut source)
                        continue  #284 (line in Coconut source)
                    else:  #284 (line in Coconut source)
                        return _coconut_tail_call_of(unalias)(tp.__value__)  #284 (line in Coconut source)


            if not _coconut_match_check_0:  #285 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #285 (line in Coconut source)
                    tp = _coconut_sentinel  #285 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #285 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_1  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_0 = True  #285 (line in Coconut source)
                if _coconut_match_check_0:  #285 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #285 (line in Coconut source)
                    if is_alias(T.get_origin(tp)):  #285 (line in Coconut source)

                        try:  #285 (line in Coconut source)
                            _coconut_tre_check_0 = unalias is _coconut_recursive_func_1  #285 (line in Coconut source)
                        except _coconut.NameError:  #285 (line in Coconut source)
                            _coconut_tre_check_0 = False  #285 (line in Coconut source)
                        if _coconut_tre_check_0:  #285 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(unalias(T.get_origin(tp))[T.get_args(tp)])  #285 (line in Coconut source)
                            continue  #285 (line in Coconut source)
                        else:  #285 (line in Coconut source)
                            return _coconut_tail_call_of(unalias)(unalias(T.get_origin(tp))[T.get_args(tp)])  #285 (line in Coconut source)

                    else:  #285 (line in Coconut source)
                        _coconut_match_check_0 = False  #285 (line in Coconut source)

            if not _coconut_match_check_0:  #286 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
                if TYPE_CHECKING:  #286 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #286 (line in Coconut source)
                    tp = _coconut_sentinel  #286 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #286 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_0 = True  #286 (line in Coconut source)
                if _coconut_match_check_0:  #286 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #286 (line in Coconut source)

                    return tp  #286 (line in Coconut source)



            if _coconut_match_check_0 is False:  #275 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def unalias:', _coconut_match_args)  #275 (line in Coconut source)
            return None  #275 (line in Coconut source)

    _coconut_recursive_func_1 = unalias  #275 (line in Coconut source)



def type_parts(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #289 (line in Coconut source)
    """
    The origin and arguments of a type, resolving type aliases:
    type_parts(T.List[int]) == (list, (int,)) and type_parts(int) == (int, ()).
    """  #293 (line in Coconut source)
    return (lambda u: (T.get_origin(u) or u, T.get_args(u)))(unalias(tp))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(type_parts)  #289 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def _substitute(tp: T.Any, known: T.Mapping[T.Any, T.Any]) -> T.Any:  #297 (line in Coconut source)
        """tp with its type variables replaced (with T.Any for any that aren't known)."""  #297 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('0 tp, known', {"tp": 'T.Any', "known": 'T.Mapping[T.Any, T.Any]', "return": 'T.Any'})  #298 (line in Coconut source)
    def _substitute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """tp with its type variables replaced (with T.Any for any that aren't known)."""  #297 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        if TYPE_CHECKING:  #297 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #297 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
        if not _coconut_match_check_1:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #300 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_sentinel  #300 (line in Coconut source)
                tp = _coconut_sentinel  #300 (line in Coconut source)
                known = _coconut_sentinel  #300 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #300 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #300 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, T.TypeVar):  #300 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_3  #300 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_4  #300 (line in Coconut source)
                    if not _coconut_match_kwargs:  #300 (line in Coconut source)
                        _coconut_match_check_1 = True  #300 (line in Coconut source)
            if _coconut_match_check_1:  #300 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #300 (line in Coconut source)
                known = _coconut_match_set_name_known  #300 (line in Coconut source)

                return _coconut_tail_call_of(known.get)(tp, T.Any)  #300 (line in Coconut source)

        if not _coconut_match_check_1:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #301 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_sentinel  #301 (line in Coconut source)
                tp = _coconut_sentinel  #301 (line in Coconut source)
                known = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #301 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #301 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #301 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_6  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_1 = True  #301 (line in Coconut source)
            if _coconut_match_check_1:  #301 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #301 (line in Coconut source)
                known = _coconut_match_set_name_known  #301 (line in Coconut source)
                if T.get_origin(tp) is not None and getattr(tp, "__parameters__", ()):  #301 (line in Coconut source)

                    return tp[tuple((known.get(param, T.Any) for param in tp.__parameters__))]  #302 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    _coconut_match_check_1 = False  #301 (line in Coconut source)

        if not _coconut_match_check_1:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #303 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #303 (line in Coconut source)
                tp = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_1 = True  #303 (line in Coconut source)
            if _coconut_match_check_1:  #303 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #303 (line in Coconut source)

                return tp  #303 (line in Coconut source)



        if _coconut_match_check_1 is False:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _substitute:', _coconut_match_args)  #297 (line in Coconut source)




def field_types(cls: T.Any, args: T.Tuple[T.Any, ...]=(), owner: T.Any=None) -> T.Dict[str, T.Any]:  #306 (line in Coconut source)
    """
    The type of each field of a data type, from its annotations (T.Any for
    a field with none), given the arguments of the type if it's generic:
    with data Box[A](x: A, ys: list[A]), field_types(Box, (int,)) is
    {"x": int, "ys": list[int]}. For a variant of a union, args are those
    of the union, which is given as owner.
    """  #313 (line in Coconut source)
    _coconut_where_hints_0 = T.get_type_hints(cls) if (hasattr)(cls, "__annotations__") else {}  #315 (line in Coconut source)
    _coconut_where_known_0 = dict(zip(getattr((cls if owner is None else owner), "__parameters__", ()), args))  #316 (line in Coconut source)


    return {name: _substitute(unalias(_coconut_where_hints_0.get(name, T.Any)), _coconut_where_known_0) for name in cls._fields}  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_types)  #306 (line in Coconut source)


__all__ = ["field_types", "is_alias", "unalias", "type_parts", "of", "curried", "uncurried", "readable_constructors", "readable_infix_constructors", "deriving", "derivingOrd", "derivingBoundedEnum", "definesBind", "definesReturn"]  #319 (line in Coconut source)
