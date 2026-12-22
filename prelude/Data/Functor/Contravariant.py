#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x912e4d60

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Data/Functor/Contravariant.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Contravariant: contravariant functors, which map over
their inputs rather than their outputs.

Instances define __contramap__(self, func). (>$<) and (>$$<) are
available as custom operators.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.types import compare  #11 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.newtype import Wrapper  #13 (line in Coconut source)


class Contravariant(T.Protocol):  #16 (line in Coconut source)
    """
    class Contravariant f where
        contramap :: (a' -> a) -> f a -> f a'
    """  #20 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #21 (line in Coconut source)
        ...  #21 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #21 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def contramap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #24 (line in Coconut source)
    """
    contramap :: Contravariant f => (a' -> a) -> f a -> f a'
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(x.__contramap__)(func)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramap)  #24 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def contramapFlipped(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #31 (line in Coconut source)
    """
    (>$$<) :: Contravariant f => f b -> (a -> b) -> f a
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(x.__contramap__)(func)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapFlipped)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def contramapConst(b: T.Any, x: T.Any) -> T.Any:  #38 (line in Coconut source)
    """
    (>$) :: Contravariant f => b -> f b -> f a
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(x.__contramap__)(lambda _: b)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapConst)  #38 (line in Coconut source)


_coconut_op_U3e_U24_U3c = contramap  #49 (line in Coconut source)
_coconut_op_U3e_U24_U24_U3c = contramapFlipped  #50 (line in Coconut source)
_coconut_op_U3e_U24 = contramapConst  #51 (line in Coconut source)
_coconut_op_U24_U3c = flip(contramapConst)  #52 (line in Coconut source)


class Predicate(_coconut.typing.NamedTuple("Predicate", [("getPredicate", '_coconut.typing.Callable[[T.Any], bool]')]), Wrapper):  #55 (line in Coconut source)
    """
    newtype Predicate a = Predicate {getPredicate :: a -> Bool}
    -- a Monoid under conjunction
    """  #59 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('getPredicate',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        getPredicate: _coconut.typing.Callable[[T.Any], bool]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPredicate,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Predicate:  #60 (line in Coconut source)
        return Predicate(_coconut_base_compose(func, (self.getPredicate, 0, False)))  #60 (line in Coconut source)


    def __mappend__(self, other: Predicate) -> Predicate:  #62 (line in Coconut source)
        return Predicate(lambda x: self.getPredicate(x) and other.getPredicate(x))  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __mempty__() -> Predicate:  #66 (line in Coconut source)
        return Predicate(lambda _: True)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __call__(self, x: T.Any) -> bool:  #68 (line in Coconut source)
        return _coconut_tail_call_of(self.getPredicate)(x)  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPredicate',))  #68 (line in Coconut source)

class Comparison(_coconut.typing.NamedTuple("Comparison", [("getComparison", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')]), Wrapper):  #71 (line in Coconut source)
    """
    newtype Comparison a = Comparison {getComparison :: a -> a -> Ordering}
    -- a Monoid that compares lexicographically (by the first comparison,
    --  then the second on ties, ...)
    """  #76 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('getComparison',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        getComparison: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getComparison,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Comparison:  #78 (line in Coconut source)
        return Comparison(lambda x, y: self.getComparison(func(x), func(y)))  #79 (line in Coconut source)


    def __mappend__(self, other: Comparison) -> Comparison:  #81 (line in Coconut source)
        return Comparison(lambda x, y: mappend(self.getComparison(x, y), other.getComparison(x, y)))  #82 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    def __mempty__() -> Comparison:  #85 (line in Coconut source)
        return Comparison(lambda x, y: mempty_ordering)  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __call__(self, x: T.Any, y: T.Any) -> T.Any:  #87 (line in Coconut source)
        return _coconut_tail_call_of(self.getComparison)(x, y)  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getComparison',))  #87 (line in Coconut source)

class Equivalence(_coconut.typing.NamedTuple("Equivalence", [("getEquivalence", '_coconut.typing.Callable[[T.Any, T.Any], bool]')]), Wrapper):  #90 (line in Coconut source)
    """
    newtype Equivalence a = Equivalence {getEquivalence :: a -> a -> Bool}
    -- a Monoid under conjunction
    """  #94 (line in Coconut source)

    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('getEquivalence',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        getEquivalence: _coconut.typing.Callable[[T.Any, T.Any], bool]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getEquivalence,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Equivalence:  #96 (line in Coconut source)
        return Equivalence(lambda x, y: self.getEquivalence(func(x), func(y)))  #97 (line in Coconut source)


    def __mappend__(self, other: Equivalence) -> Equivalence:  #99 (line in Coconut source)
        return Equivalence(lambda x, y: self.getEquivalence(x, y) and other.getEquivalence(x, y))  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    def __mempty__() -> Equivalence:  #103 (line in Coconut source)
        return Equivalence(lambda x, y: True)  #103 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __call__(self, x: T.Any, y: T.Any) -> bool:  #105 (line in Coconut source)
        return _coconut_tail_call_of(self.getEquivalence)(x, y)  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getEquivalence',))  #105 (line in Coconut source)

class Op(_coconut.typing.NamedTuple("Op", [("getOp", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #108 (line in Coconut source)
    """
    newtype Op a b = Op {getOp :: b -> a}
    -- a function, contravariant in its argument
    """  #112 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('getOp',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        getOp: _coconut.typing.Callable[[T.Any], T.Any]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOp,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Op:  #113 (line in Coconut source)
        return Op(_coconut_base_compose(func, (self.getOp, 0, False)))  #113 (line in Coconut source)


    def __mappend__(self, other: Op) -> Op:  #115 (line in Coconut source)
        return Op(lambda x: mappend(self.getOp(x), other.getOp(x)))  #115 (line in Coconut source)


    @staticmethod  #117 (line in Coconut source)
    def __mempty__() -> Op:  #118 (line in Coconut source)
        return Op(lambda _: mempty)  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #120 (line in Coconut source)
        return _coconut_tail_call_of(self.getOp)(x)  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOp',))  #120 (line in Coconut source)

from prelude.base.types import EQ as _EQ  #123 (line in Coconut source)
mempty_ordering = _EQ()  #124 (line in Coconut source)

#: defaultComparison :: Ord a => Comparison a
defaultComparison: Comparison = Comparison(compare)  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)

#: defaultEquivalence :: Eq a => Equivalence a
defaultEquivalence: Equivalence = Equivalence((_coconut.operator.eq))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


def comparisonEquivalence(c: Comparison) -> Equivalence:  #133 (line in Coconut source)
    """
    comparisonEquivalence :: Comparison a -> Equivalence a
    """  #136 (line in Coconut source)
    return Equivalence(lambda x, y: c.getComparison(x, y) == mempty_ordering)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparisonEquivalence)  #133 (line in Coconut source)


getPredicate = ((lambda _coconut_obj: _coconut_obj.getPredicate) if TYPE_CHECKING else _coconut.operator.attrgetter("getPredicate"))  #140 (line in Coconut source)
getComparison = ((lambda _coconut_obj: _coconut_obj.getComparison) if TYPE_CHECKING else _coconut.operator.attrgetter("getComparison"))  #141 (line in Coconut source)
getEquivalence = ((lambda _coconut_obj: _coconut_obj.getEquivalence) if TYPE_CHECKING else _coconut.operator.attrgetter("getEquivalence"))  #142 (line in Coconut source)
getOp = ((lambda _coconut_obj: _coconut_obj.getOp) if TYPE_CHECKING else _coconut.operator.attrgetter("getOp"))  #143 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def phantom(x: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- anything that's both can't contain an a
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(contramap)(const(()), fmap(const(()), x))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phantom)  #146 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "Contravariant",  #155 (line in Coconut source)
    "contramap",  #156 (line in Coconut source)
    "contramapFlipped",  #157 (line in Coconut source)
    "contramapConst", "_coconut_op_U3e_U24_U3c", "_coconut_op_U3e_U24_U24_U3c",  #158 (line in Coconut source)
    "Predicate",  #161 (line in Coconut source)
    "Comparison",  #162 (line in Coconut source)
    "Equivalence",  #163 (line in Coconut source)
    "Op",  #164 (line in Coconut source)
    "defaultComparison",  #165 (line in Coconut source)
    "defaultEquivalence",  #166 (line in Coconut source)
    "comparisonEquivalence",  #167 (line in Coconut source)
    "getPredicate",  #168 (line in Coconut source)
    "getComparison",  #169 (line in Coconut source)
    "getEquivalence",  #170 (line in Coconut source)
    "getOp",  #171 (line in Coconut source)
    "phantom", "_coconut_op_U3e_U24", "_coconut_op_U24_U3c"]  #172 (line in Coconut source)
