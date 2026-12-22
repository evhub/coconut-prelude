#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6bfeb44

# Compiled with Coconut version 3.4.0-post_dev10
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
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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


_coconut_op_U3e_U24_U3c = contramap  #47 (line in Coconut source)
_coconut_op_U3e_U24_U24_U3c = contramapFlipped  #48 (line in Coconut source)


class Predicate(_coconut.typing.NamedTuple("Predicate", [("getPredicate", '_coconut.typing.Callable[[T.Any], bool]')]), Wrapper):  #51 (line in Coconut source)
    """
    newtype Predicate a = Predicate {getPredicate :: a -> Bool}
    -- a Monoid under conjunction
    """  #55 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('getPredicate',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        getPredicate: _coconut.typing.Callable[[T.Any], bool]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPredicate,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Predicate:  #56 (line in Coconut source)
        return _coconut_tail_call_of(Predicate)(_coconut_base_compose(func, (self.getPredicate, 0, False)))  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __mappend__(self, other: Predicate) -> Predicate:  #58 (line in Coconut source)
        return _coconut_tail_call_of(Predicate)(lambda x: self.getPredicate(x) and other.getPredicate(x))  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __mempty__() -> Predicate:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Predicate)(lambda _: True)  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __call__(self, x: T.Any) -> bool:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self.getPredicate)(x)  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPredicate',))  #64 (line in Coconut source)

class Comparison(_coconut.typing.NamedTuple("Comparison", [("getComparison", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')]), Wrapper):  #67 (line in Coconut source)
    """
    newtype Comparison a = Comparison {getComparison :: a -> a -> Ordering}
    -- a Monoid that compares lexicographically (by the first comparison,
    --  then the second on ties, ...)
    """  #72 (line in Coconut source)

    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('getComparison',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        getComparison: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getComparison,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Comparison:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Comparison)(lambda x, y: self.getComparison(func(x), func(y)))  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __mappend__(self, other: Comparison) -> Comparison:  #77 (line in Coconut source)
        return _coconut_tail_call_of(Comparison)(lambda x, y: mappend(self.getComparison(x, y), other.getComparison(x, y)))  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def __mempty__() -> Comparison:  #81 (line in Coconut source)
        return _coconut_tail_call_of(Comparison)(lambda x, y: mempty_ordering)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __call__(self, x: T.Any, y: T.Any) -> T.Any:  #83 (line in Coconut source)
        return _coconut_tail_call_of(self.getComparison)(x, y)  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getComparison',))  #83 (line in Coconut source)

class Equivalence(_coconut.typing.NamedTuple("Equivalence", [("getEquivalence", '_coconut.typing.Callable[[T.Any, T.Any], bool]')]), Wrapper):  #86 (line in Coconut source)
    """
    newtype Equivalence a = Equivalence {getEquivalence :: a -> a -> Bool}
    -- a Monoid under conjunction
    """  #90 (line in Coconut source)

    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('getEquivalence',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        getEquivalence: _coconut.typing.Callable[[T.Any, T.Any], bool]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getEquivalence,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

    @_coconut_tco  #92 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Equivalence:  #92 (line in Coconut source)
        return _coconut_tail_call_of(Equivalence)(lambda x, y: self.getEquivalence(func(x), func(y)))  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __mappend__(self, other: Equivalence) -> Equivalence:  #95 (line in Coconut source)
        return _coconut_tail_call_of(Equivalence)(lambda x, y: self.getEquivalence(x, y) and other.getEquivalence(x, y))  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __mempty__() -> Equivalence:  #99 (line in Coconut source)
        return _coconut_tail_call_of(Equivalence)(lambda x, y: True)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __call__(self, x: T.Any, y: T.Any) -> bool:  #101 (line in Coconut source)
        return _coconut_tail_call_of(self.getEquivalence)(x, y)  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getEquivalence',))  #101 (line in Coconut source)

class Op(_coconut.typing.NamedTuple("Op", [("getOp", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #104 (line in Coconut source)
    """
    newtype Op a b = Op {getOp :: b -> a}
    -- a function, contravariant in its argument
    """  #108 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('getOp',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        getOp: _coconut.typing.Callable[[T.Any], T.Any]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOp,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

    @_coconut_tco  #109 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Op:  #109 (line in Coconut source)
        return _coconut_tail_call_of(Op)(_coconut_base_compose(func, (self.getOp, 0, False)))  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __mappend__(self, other: Op) -> Op:  #111 (line in Coconut source)
        return _coconut_tail_call_of(Op)(lambda x: mappend(self.getOp(x), other.getOp(x)))  #111 (line in Coconut source)


    @staticmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __mempty__() -> Op:  #114 (line in Coconut source)
        return _coconut_tail_call_of(Op)(lambda _: mempty)  #114 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #116 (line in Coconut source)
        return _coconut_tail_call_of(self.getOp)(x)  #116 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOp',))  #116 (line in Coconut source)

from prelude.base.types import EQ as _EQ  #119 (line in Coconut source)
mempty_ordering = _EQ()  #120 (line in Coconut source)

#: defaultComparison :: Ord a => Comparison a
defaultComparison: Comparison = Comparison(compare)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)

#: defaultEquivalence :: Eq a => Equivalence a
defaultEquivalence: Equivalence = Equivalence((_coconut.operator.eq))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def comparisonEquivalence(c: Comparison) -> Equivalence:  #129 (line in Coconut source)
    """
    comparisonEquivalence :: Comparison a -> Equivalence a
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(Equivalence)(lambda x, y: c.getComparison(x, y) == mempty_ordering)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparisonEquivalence)  #129 (line in Coconut source)


getPredicate = ((lambda _coconut_obj: _coconut_obj.getPredicate) if TYPE_CHECKING else _coconut.operator.attrgetter("getPredicate"))  #136 (line in Coconut source)
getComparison = ((lambda _coconut_obj: _coconut_obj.getComparison) if TYPE_CHECKING else _coconut.operator.attrgetter("getComparison"))  #137 (line in Coconut source)
getEquivalence = ((lambda _coconut_obj: _coconut_obj.getEquivalence) if TYPE_CHECKING else _coconut.operator.attrgetter("getEquivalence"))  #138 (line in Coconut source)
getOp = ((lambda _coconut_obj: _coconut_obj.getOp) if TYPE_CHECKING else _coconut.operator.attrgetter("getOp"))  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def phantom(x: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- anything that's both can't contain an a
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(contramap)(const(()), fmap(const(()), x))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phantom)  #142 (line in Coconut source)


__all__ = ["Contravariant", "contramap", "contramapFlipped", "contramapConst", "_coconut_op_U3e_U24_U3c", "_coconut_op_U3e_U24_U24_U3c", "Predicate", "Comparison", "Equivalence", "Op", "defaultComparison", "defaultEquivalence", "comparisonEquivalence", "getPredicate", "getComparison", "getEquivalence", "getOp", "phantom"]  #150 (line in Coconut source)
