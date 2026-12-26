#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x333830a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/base/deriving.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Deriving type classes for data types: the classes that can be derived, and the
decorator that derives them.

    @deriving(Ord, Read, Functor, Foldable, Traversable)
    union Tree[A]:
        data Leaf()
        data Branch(left: Tree[A], value: A, right: Tree[A])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
import threading as _threading  #12 (line in Coconut source)

from prelude.base.classes import bot  #14 (line in Coconut source)


# The type classes:


class Eq(T.Protocol):  #20 (line in Coconut source)
    """
    class Eq a where
        (==), (/=) :: a -> a -> Bool
    -- Eq is just Python's __eq__ and __ne__
    """  #25 (line in Coconut source)
    def __eq__(self, other: T.Any, /) -> bool:  #26 (line in Coconut source)
        return bot  #26 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #26 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)

class Ord(Eq, T.Protocol):  #29 (line in Coconut source)
    """
    class Eq a => Ord a where
        compare :: a -> a -> Ordering
        (<), (<=), (>), (>=) :: a -> a -> Bool
        max, min :: a -> a -> a
    -- Ord is just Python's __lt__, __le__, __gt__, and __ge__
    """  #36 (line in Coconut source)
    def __lt__(self, other: T.Any, /) -> bool:  #37 (line in Coconut source)
        return bot  #37 (line in Coconut source)

    def __le__(self, other: T.Any, /) -> bool:  #38 (line in Coconut source)
        return bot  #38 (line in Coconut source)

    def __gt__(self, other: T.Any, /) -> bool:  #39 (line in Coconut source)
        return bot  #39 (line in Coconut source)

    def __ge__(self, other: T.Any, /) -> bool:  #40 (line in Coconut source)
        return bot  #40 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #40 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

class Show(T.Protocol):  #43 (line in Coconut source)
    """
    class Show a where
        showsPrec :: Int -> a -> ShowS
        show :: a -> String
        showList :: [a] -> ShowS
    -- show is overridden by either the __showsPrec__(self, d) method, which
    --  should return a ShowS, or the __show__(self) method, which should
    --  return a String; by default, data types are shown as constructor
    --  applications (e.g. show(Just(-1)) == "Just (-1)"), or in record
    --  syntax if the class sets __record_syntax__ = True (e.g.
    --  show(Sum(1)) == "Sum {getSum = 1}"), and Python's
    --  built-in types are shown in Haskell syntax (e.g. lists as
    --  "[1,2,3]", strs as Haskell string literals, None as "()", dicts as
    --  "fromList [(k,v)]", Fractions as "n % d", and complex numbers as
    --  "re :+ im")
    """  #59 (line in Coconut source)


class Read(T.Protocol):  #62 (line in Coconut source)
    """
    class Read a where
        readsPrec :: Int -> ReadS a
        readList :: ReadS [a]
    -- since Python can't dispatch on return types, read parses any Haskell
    --  syntax it knows: numbers, Chars and Strings (as strs), lists, tuples
    --  (with () as the empty tuple), Bools, Rationals ("n % d"), complex
    --  numbers ("re :+ im"), "fromList [...]" (as a dict or set), and the
    --  constructors of data types with deriving(Read), such as Maybe,
    --  Either, and Ordering (e.g. read("Just (-1)") == Just(-1)); read
    --  optionally takes the type to read, as in read("1", float) == 1.0
    """  #74 (line in Coconut source)


class Enum(T.Protocol):  #77 (line in Coconut source)
    """
    class Enum a where
        succ, pred :: a -> a
        toEnum :: Int -> a
        fromEnum :: a -> Int
        enumFrom :: a -> [a]                    -- [n..]
        enumFromThen :: a -> a -> [a]           -- [n,n'..]
        enumFromTo :: a -> a -> [a]             -- [n..m]
        enumFromThenTo :: a -> a -> a -> [a]    -- [n,n'..m]
    -- instances: bool, int, float, Fraction, str (Char), None (()), and
    --  data types with deriving(Enum) (or that define __fromEnum__ and
    --  __toEnum__)
    """  #90 (line in Coconut source)


class Bounded(T.Protocol):  #93 (line in Coconut source)
    """
    class Bounded a where
        minBound, maxBound :: a
    -- minBound and maxBound take either a type or a value of that type
    --  (e.g. minBound(Ordering) or minBound(eq)), since Python can't
    --  infer them from the type of their result; overridden by the
    --  __minBound__ and __maxBound__ static methods
    """  #101 (line in Coconut source)


class Functor(T.Protocol):  #104 (line in Coconut source)
    """
    class Functor f where
        fmap :: (a -> b) -> f a -> f b
        (<$) :: a -> f b -> f a
    -- overridden by __fmap__. (Python has no higher-kinded types, so this is
    --  for deriving(Functor); see SupportsFmap for annotations)
    """  #111 (line in Coconut source)


#: class Foldable t where ...
#: -- as a type, anything with elements of a type; overridden by __toList__
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    Foldable = _coconut.TypeAliasType("Foldable", '_coconut.typing.Iterable[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    Foldable = _coconut_type_alias('Foldable', '_coconut.typing.Iterable[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #116 (line in Coconut source)



#: class (Functor t, Foldable t) => Traversable t where ...
#: -- as a type, anything with elements of a type; overridden by __traverse__
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #121 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    Traversable = _coconut.TypeAliasType("Traversable", '_coconut.typing.Iterable[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    Traversable = _coconut_type_alias('Traversable', '_coconut.typing.Iterable[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #121 (line in Coconut source)



# Deriving them:

#: how to derive each class that can be, as (class, deriver) pairs (which are
#:  found by identity, since the classes can be type aliases)
_derivers: T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[type], None]])] = []  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _class_name(cls: T.Any) -> str:  #131 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(cls, "__name__", repr(cls))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_name)  #131 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #134 (line in Coconut source)

def derivable(cls: T.Any) -> (_coconut.typing.Callable[[_coconut_typevar_F_0], _coconut_typevar_F_0]):  #134 (line in Coconut source)
    """
    A decorator for the function that derives a type class, which makes
    deriving(cls) work. It's given the type, and gives it the class's methods:

        class Describe(T.Protocol):
            def describe(self) -> str = ...

        @derivable(Describe)
        def _(tp):
            tp.describe = self => f"a {type(self).__name__} with {len(self)} fields"

        @deriving(Describe)
        data Point(x: int, y: int)

    A union is given before its variants exist, which inherit what it gets;
    prelude.util's constructors_of(tp) finds them once a method is called.
    """  #151 (line in Coconut source)

    def register(deriver: _coconut_typevar_F_0) -> _coconut_typevar_F_0:  #153 (line in Coconut source)
        _derivers.append((cls, T.cast(T.Any, deriver)))  # NOQA (registering how the class is derived)  #154 (line in Coconut source)
        return deriver  #155 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(register, None, lambda: {"_coconut_typevar_F_0": lambda: _coconut_typevar_F_0})  #153 (line in Coconut source)


    return register  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivable)  #134 (line in Coconut source)


def _deriver_of(cls: T.Any) -> (_coconut.typing.Callable[[type], None]):  #160 (line in Coconut source)
    found = [deriver for known, deriver in _derivers if known is cls]  #161 (line in Coconut source)
    if not found:  #162 (line in Coconut source)
        hint = (  #163 (line in Coconut source)
            f" (import {cls}, and give that instead of its name)"  #164 (line in Coconut source)
            if (isinstance)(cls, str)  #165 (line in Coconut source)
            else "")  #166 (line in Coconut source)
        raise TypeError(  #168 (line in Coconut source)
            f"cannot derive {_class_name(cls)}{hint} (can derive {', '.join((_class_name(known) for known, _ in _derivers))})")  #169 (line in Coconut source)
    return found[-1]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deriver_of)  #160 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #174 (line in Coconut source)

def deriving(*classes: T.Any) -> (_coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_C_0]):  #174 (line in Coconut source)
    """
    A decorator that derives type classes for a data type or a union:

        @deriving(Ord, Enum, Bounded, Read)
        union Color:
            data Red()
            data Green()
            data Blue()

    is the Haskell

        data Color = Red | Green | Blue
            deriving (Eq, Show, Ord, Enum, Bounded, Read)

    (Eq and Show are always derived, since data types already support them.)
    The type classes are the prelude's own Eq, Ord, Show, Read, Enum, Bounded,
    Functor, Foldable, and Traversable, Data.Functor.Rep's Representable, and
    any that derivable has been used for.

    Functor, Foldable, and Traversable go by the fields' annotations: a type's
    elements are what has the type of its last parameter, whether it's a
    field, in a list (or any other Functor), in a tuple, or (for Functor) what
    a function gives.

    For a type that's already defined, call it: deriving(Ord)(MyType).
    """  #200 (line in Coconut source)
    derivers = [_deriver_of(cls) for cls in classes]  #201 (line in Coconut source)

    def derive(tp: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #203 (line in Coconut source)
        consume((deriver(T.cast(T.Any, tp)) for deriver in derivers))  #204 (line in Coconut source)
        return tp  #205 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(derive, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #203 (line in Coconut source)


    return derive  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriving)  #174 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def derivingOrd(tp: _coconut_typevar_C_1) -> _coconut_typevar_C_1:  #210 (line in Coconut source)
    """@derivingOrd is @deriving(Ord)"""  #211 (line in Coconut source)
    return _coconut_tail_call_of(deriving(Ord))(tp)  #212 (line in Coconut source)


# What derivers are made from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivingOrd)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _set_attr(obj: T.Any, name: str, val: T.Any) -> None:  #218 (line in Coconut source)
    """Set obj.name = val; used only to add instances to classes, as deriving does."""  #219 (line in Coconut source)
    return _coconut_tail_call_of(setattr)(obj, name, val)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attr)  #218 (line in Coconut source)


def _set_attrs(cls: type, **attrs: T.Any) -> None:  #223 (line in Coconut source)
    """Set each of attrs on a class."""  #224 (line in Coconut source)
    consume((_set_attr(cls, name, val) for name, val in attrs.items()))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attrs)  #223 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _union_of(cls: type) -> _coconut.typing.Optional[type]:  #228 (line in Coconut source)
    """The union that cls is a variant of (or is), if any."""  #229 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(cls, "__union__", None)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_of)  #228 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _union_variants(union: type) -> T.Tuple[type, ...]:  #233 (line in Coconut source)
    """The variants of a union, in the order they're defined (none for anything else)."""  #234 (line in Coconut source)
    return _coconut_tail_call_of(union.__dict__.get)("__union_variants__", ())  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_variants)  #233 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def constructors_of(tp: T.Any) -> T.Tuple[T.Any, ...]:  #238 (line in Coconut source)
    """A type's constructors: a union's variants, or just the type itself."""  #239 (line in Coconut source)
    if (hasattr)(tp, "_fields"):  #240 (line in Coconut source)
        return (tp,)  #240 (line in Coconut source)
    return _coconut_tail_call_of(_union_variants)(tp)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructors_of)  #238 (line in Coconut source)


def _nullary_constructors(cls: T.Any, tp: T.Any) -> T.Tuple[T.Any, ...]:  #243 (line in Coconut source)
    cons = constructors_of(tp)  #244 (line in Coconut source)
    if any((con._fields for con in cons)):  #245 (line in Coconut source)
        raise TypeError(  #246 (line in Coconut source)
            f"can only derive {_class_name(cls)} for types whose constructors are all nullary, unlike {tp.__name__}")  #247 (line in Coconut source)
    return cons  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullary_constructors)  #243 (line in Coconut source)


@derivable(Show)  #252 (line in Coconut source)
@derivable(Eq)  #253 (line in Coconut source)
def _derive_nothing(tp: T.Any) -> None:  #254 (line in Coconut source)
    """Data types already have structural equality, and show works on them all."""  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_nothing)  #252 (line in Coconut source)


@derivable(Ord)  #258 (line in Coconut source)
def _derive_ord(tp: T.Any) -> None:  #259 (line in Coconut source)
    def compare(op: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> _coconut.typing.Callable[[T.Any, T.Any], T.Any]:  #260 (line in Coconut source)
        """Compares the positions of the constructors, and then their fields."""  #261 (line in Coconut source)

        @_coconut_tco  #263 (line in Coconut source)
        def comparison(x: T.Any, y: T.Any) -> T.Any:  #263 (line in Coconut source)
            cons = constructors_of(tp)  #264 (line in Coconut source)
            if type(x) not in cons or type(y) not in cons:  #265 (line in Coconut source)
                return NotImplemented  #266 (line in Coconut source)
            return _coconut_tail_call_of(op)(  #267 (line in Coconut source)
                (cons.index(type(x)), tuple(tuple.__iter__(x))),  #268 (line in Coconut source)
                (cons.index(type(y)), tuple(tuple.__iter__(y))))  #269 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparison, None, lambda: {"T": lambda: T})  #263 (line in Coconut source)


        return comparison  #272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "bool": lambda: bool})  #260 (line in Coconut source)


    _set_attrs(  #274 (line in Coconut source)
        tp,  #275 (line in Coconut source)
        __lt__=compare((_coconut.operator.lt)),  #276 (line in Coconut source)
        __le__=compare((_coconut.operator.le)),  #277 (line in Coconut source)
        __gt__=compare((_coconut.operator.gt)),  #278 (line in Coconut source)
        __ge__=compare((_coconut.operator.ge)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_ord)  #258 (line in Coconut source)


@derivable(Enum)  #283 (line in Coconut source)
def _derive_enum(tp: T.Any) -> None:  #284 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def to_enum(n: int) -> T.Any:  #285 (line in Coconut source)
        cons = _nullary_constructors(Enum, tp)  #286 (line in Coconut source)
        if not 0 <= n < len(cons):  #287 (line in Coconut source)
            raise ValueError(f"toEnum: bad argument {n!r} for {cons!r}")  #288 (line in Coconut source)
        return _coconut_tail_call_of(cons[n])()  #289 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_enum, None, lambda: {"int": lambda: int, "T": lambda: T})  #285 (line in Coconut source)


    _nullary_constructors(Enum, tp)  #291 (line in Coconut source)
    _set_attrs(  #292 (line in Coconut source)
        tp,  #293 (line in Coconut source)
        __fromEnum__=lambda x: _nullary_constructors(Enum, tp).index(type(x)),  #294 (line in Coconut source)
        __toEnum__=staticmethod(to_enum))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_enum)  #283 (line in Coconut source)


@derivable(Bounded)  #299 (line in Coconut source)
def _derive_bounded(tp: T.Any) -> None:  #300 (line in Coconut source)
    _nullary_constructors(Bounded, tp)  #301 (line in Coconut source)
    _set_attrs(  #302 (line in Coconut source)
        tp,  #303 (line in Coconut source)
        __minBound__=staticmethod(lambda: _nullary_constructors(Bounded, tp)[0]()),  #304 (line in Coconut source)
        __maxBound__=staticmethod(lambda: _nullary_constructors(Bounded, tp)[-1]()))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_bounded)  #299 (line in Coconut source)


_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def derivingBoundedEnum(tp: _coconut_typevar_C_2) -> _coconut_typevar_C_2:  #309 (line in Coconut source)
    """@derivingBoundedEnum is @deriving(Bounded, Enum)"""  #310 (line in Coconut source)
    return _coconut_tail_call_of(deriving(Bounded, Enum))(tp)  #311 (line in Coconut source)


# Read:

#: the constructors that read knows about (see deriving(Read)), as {name:
#:  constructors with that name, most recently registered first}; read tries
#:  each, since different types can have constructors with the same name, but
#:  the prelude's own only if none of a program's can be read there
if not TYPE_CHECKING: _coconut_lazy_annotate_def(derivingBoundedEnum)  #309 (line in Coconut source)


_readable_constructors: T.Dict[str, T.Tuple[T.Any, ...]] = {}  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)

#: the types whose constructors aren't there yet, since a union derives Read
#:  before it has any
_readable_types: T.List[T.Any] = []  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)
_readable_lock = _threading.Lock()  #325 (line in Coconut source)

#: infix constructors that read understands, as {operator: (precedence, constructor)}
readable_infix_constructors: T.Dict[str, (_coconut.typing.Tuple[int, T.Any])] = {}  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)


def _is_library(module: str) -> bool:  #331 (line in Coconut source)
    """Whether a module is part of the prelude, rather than of a program that uses it."""  #332 (line in Coconut source)
    return module.startswith("prelude.") and not module.startswith(  #333 (line in Coconut source)
        ("prelude.tests.", "prelude.examples."))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_library)  #331 (line in Coconut source)


def _constructors_named(name: str) -> T.List[T.List[T.Any]]:  #338 (line in Coconut source)
    """The constructors that read takes a name for: a program's own, and then the prelude's."""  #339 (line in Coconut source)
    with _readable_lock:  #340 (line in Coconut source)
        consume(  #341 (line in Coconut source)
            (_add_readable(con) for tp in _readable_types for con in constructors_of(tp)))  #342 (line in Coconut source)
        _readable_types.clear()  # NOQA (they're all there now)  #344 (line in Coconut source)
    named = _readable_constructors.get(name, ())  #345 (line in Coconut source)
    return [  #346 (line in Coconut source)
        [con for con in named if _is_library(con.__module__) is library]  #347 (line in Coconut source)
        for library in (False, True)]  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors_named)  #338 (line in Coconut source)


def _add_readable(con: T.Any) -> None:  #352 (line in Coconut source)
    others = tuple(  #353 (line in Coconut source)
        (c for c in _readable_constructors.get(con.__name__, ()) if c is not con))  #354 (line in Coconut source)
    _readable_constructors[con.__name__] = (con,) + others  # NOQA (registering constructors is how deriving Read works)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_readable)  #352 (line in Coconut source)


@derivable(Read)  #359 (line in Coconut source)
def _derive_read(tp: T.Any) -> None:  #360 (line in Coconut source)
    with _readable_lock:  #361 (line in Coconut source)
        _readable_types.append(tp)  # NOQA (registering constructors is how deriving Read works)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_read)  #359 (line in Coconut source)


class _SmartConstructor():  #365 (line in Coconut source)
    """A function that read takes for the constructor of a type that's shown as a call of it."""  #366 (line in Coconut source)

    def __init__(self, func: _coconut.typing.Callable[..., T.Any], arity: int) -> None:  #368 (line in Coconut source)
        self.func = func  # NOQA (setting the fields of a new object)  #369 (line in Coconut source)
        self._fields = (None,) * arity  # NOQA (setting the fields of a new object)  #370 (line in Coconut source)
        self.__name__ = func.__name__  # NOQA (setting the fields of a new object)  #371 (line in Coconut source)


    @_coconut_tco  #373 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #373 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(*args)  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #373 (line in Coconut source)

def readable_function(func: _coconut.typing.Callable[..., T.Any], arity: int) -> None:  #376 (line in Coconut source)
    """
    Make read understand calls of a function, for types that are shown as one
    rather than as their constructor (as an fgl graph is, as mkGraph ...).
    """  #380 (line in Coconut source)
    _derive_read(_SmartConstructor(func, arity))  #381 (line in Coconut source)


# Functor, Foldable, and Traversable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable_function)  #376 (line in Coconut source)


def _derive_for_elements(cls: T.Any, method: str) -> None:  #387 (line in Coconut source)
    """Makes a class derivable whose method works on a type's elements, which are found once they're needed."""  #388 (line in Coconut source)

    @derivable(cls)  #390 (line in Coconut source)
    def _(tp: T.Any) -> None:  #391 (line in Coconut source)
        @memoize()  #392 (line in Coconut source)
        @_coconut_tco  #393 (line in Coconut source)
        def shapes(con: T.Any) -> T.Any:  #393 (line in Coconut source)
            from prelude.base.fields import shapes_of  #394 (line in Coconut source)
            return _coconut_tail_call_of(shapes_of)(con)  #395 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(shapes, None, lambda: {"T": lambda: T})  #392 (line in Coconut source)


        @_coconut_tco  #397 (line in Coconut source)
        def derived_method(self: T.Any, *args: T.Any) -> T.Any:  #397 (line in Coconut source)
            from prelude.base.fields import derived  #398 (line in Coconut source)
            return _coconut_tail_call_of(derived(_class_name(cls), lambda: shapes(type(self))))(self, *args)  #399 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(derived_method, None, lambda: {"T": lambda: T})  #397 (line in Coconut source)


        _set_attr(tp, method, derived_method)  #401 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_, None, lambda: {"T": lambda: T})  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_for_elements)  #387 (line in Coconut source)


_derive_for_elements(Functor, "__fmap__")  #404 (line in Coconut source)
_derive_for_elements(Foldable, "__toList__")  #405 (line in Coconut source)
_derive_for_elements(Traversable, "__traverse__")  #406 (line in Coconut source)


__all__ = [  #409 (line in Coconut source)
    "Eq",  #410 (line in Coconut source)
    "Ord",  #411 (line in Coconut source)
    "Show",  #412 (line in Coconut source)
    "Read",  #413 (line in Coconut source)
    "Enum",  #414 (line in Coconut source)
    "Bounded",  #415 (line in Coconut source)
    "Functor",  #416 (line in Coconut source)
    "Foldable",  #417 (line in Coconut source)
    "Traversable",  #418 (line in Coconut source)
    "deriving",  #419 (line in Coconut source)
    "derivable",  #420 (line in Coconut source)
    "derivingOrd",  #421 (line in Coconut source)
    "derivingBoundedEnum",  #422 (line in Coconut source)
    "constructors_of",  #423 (line in Coconut source)
    "readable_function",  #424 (line in Coconut source)
    "readable_infix_constructors"]  #425 (line in Coconut source)
