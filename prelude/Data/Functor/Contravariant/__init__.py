#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x61bea0f1

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/Functor/Contravariant/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.types import EQ  #11 (line in Coconut source)
from prelude.base.types import compare  #11 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.instances import noInstance  #13 (line in Coconut source)
from prelude.base.newtype import Wrapper  #14 (line in Coconut source)


class Contravariant(T.Protocol):  #17 (line in Coconut source)
    """
    class Contravariant f where
        contramap :: (a' -> a) -> f a -> f a'
    """  #21 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #22 (line in Coconut source)
        ...  #22 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #22 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)

@_coconut_tco  #25 (line in Coconut source)
def contramap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #25 (line in Coconut source)
    """
    contramap :: Contravariant f => (a' -> a) -> f a -> f a'
    """  #28 (line in Coconut source)
    if (defines)(x, "__contramap__"):  #29 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__contramap__"))(func)  #29 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Contravariant", x)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramap)  #25 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def contramapFlipped(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #32 (line in Coconut source)
    """
    (>$$<) :: Contravariant f => f b -> (a -> b) -> f a
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(contramap)(func, x)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapFlipped)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def contramapConst(b: T.Any, x: T.Any) -> T.Any:  #39 (line in Coconut source)
    """
    (>$) :: Contravariant f => b -> f b -> f a
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(contramap)(const(b), x)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapConst)  #39 (line in Coconut source)


_coconut_op_U3e_U24_U3c = contramap  #50 (line in Coconut source)
_coconut_op_U3e_U24_U24_U3c = contramapFlipped  #51 (line in Coconut source)
_coconut_op_U3e_U24 = contramapConst  #52 (line in Coconut source)
_coconut_op_U24_U3c = flip(contramapConst)  #53 (line in Coconut source)


class Predicate(_coconut.typing.NamedTuple("Predicate", [("getPredicate", '_coconut.typing.Callable[[T.Any], bool]')]), Wrapper):  #56 (line in Coconut source)
    """
    newtype Predicate a = Predicate {getPredicate :: a -> Bool}
    -- a Monoid under conjunction
    """  #60 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('getPredicate',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        getPredicate: _coconut.typing.Callable[[T.Any], bool]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPredicate,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Predicate:  #61 (line in Coconut source)
        return Predicate(_coconut_base_compose(func, (self.getPredicate, 0, False)))  #61 (line in Coconut source)


    def __mappend__(self, other: Predicate) -> Predicate:  #63 (line in Coconut source)
        return Predicate(lambda x: self.getPredicate(x) and other.getPredicate(x))  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __mempty__() -> Predicate:  #67 (line in Coconut source)
        return Predicate(lambda _: True)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __call__(self, x: T.Any) -> bool:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self.getPredicate)(x)  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPredicate',))  #69 (line in Coconut source)

class Comparison(_coconut.typing.NamedTuple("Comparison", [("getComparison", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')]), Wrapper):  #72 (line in Coconut source)
    """
    newtype Comparison a = Comparison {getComparison :: a -> a -> Ordering}
    -- a Monoid that compares lexicographically (by the first comparison,
    --  then the second on ties, ...)
    """  #77 (line in Coconut source)

    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('getComparison',)  #72 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        getComparison: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getComparison,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Comparison:  #79 (line in Coconut source)
        return Comparison(lambda x, y: self.getComparison(func(x), func(y)))  #80 (line in Coconut source)


    def __mappend__(self, other: Comparison) -> Comparison:  #82 (line in Coconut source)
        return Comparison(lambda x, y: mappend(self.getComparison(x, y), other.getComparison(x, y)))  #83 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    def __mempty__() -> Comparison:  #86 (line in Coconut source)
        return Comparison(lambda x, y: EQ())  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __call__(self, x: T.Any, y: T.Any) -> T.Any:  #88 (line in Coconut source)
        return _coconut_tail_call_of(self.getComparison)(x, y)  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getComparison',))  #88 (line in Coconut source)

class Equivalence(_coconut.typing.NamedTuple("Equivalence", [("getEquivalence", '_coconut.typing.Callable[[T.Any, T.Any], bool]')]), Wrapper):  #91 (line in Coconut source)
    """
    newtype Equivalence a = Equivalence {getEquivalence :: a -> a -> Bool}
    -- a Monoid under conjunction
    """  #95 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('getEquivalence',)  #91 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        getEquivalence: _coconut.typing.Callable[[T.Any, T.Any], bool]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getEquivalence,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Equivalence:  #97 (line in Coconut source)
        return Equivalence(lambda x, y: self.getEquivalence(func(x), func(y)))  #98 (line in Coconut source)


    def __mappend__(self, other: Equivalence) -> Equivalence:  #100 (line in Coconut source)
        return Equivalence(lambda x, y: self.getEquivalence(x, y) and other.getEquivalence(x, y))  #101 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    def __mempty__() -> Equivalence:  #104 (line in Coconut source)
        return Equivalence(lambda x, y: True)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __call__(self, x: T.Any, y: T.Any) -> bool:  #106 (line in Coconut source)
        return _coconut_tail_call_of(self.getEquivalence)(x, y)  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getEquivalence',))  #106 (line in Coconut source)

class Op(_coconut.typing.NamedTuple("Op", [("getOp", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #109 (line in Coconut source)
    """
    newtype Op a b = Op {getOp :: b -> a}
    -- a function, contravariant in its argument
    """  #113 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('getOp',)  #109 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        getOp: _coconut.typing.Callable[[T.Any], T.Any]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOp,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Op:  #114 (line in Coconut source)
        return Op(_coconut_base_compose(func, (self.getOp, 0, False)))  #114 (line in Coconut source)


    def __mappend__(self, other: Op) -> Op:  #116 (line in Coconut source)
        return Op(lambda x: mappend(self.getOp(x), other.getOp(x)))  #116 (line in Coconut source)


    @staticmethod  #118 (line in Coconut source)
    def __mempty__() -> Op:  #119 (line in Coconut source)
        return Op(lambda _: mempty)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(self.getOp)(x)  #121 (line in Coconut source)


#: defaultComparison :: Ord a => Comparison a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOp',))  #121 (line in Coconut source)

defaultComparison: Comparison = Comparison(compare)  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)

#: defaultEquivalence :: Eq a => Equivalence a
defaultEquivalence: Equivalence = Equivalence((_coconut.operator.eq))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


def comparisonEquivalence(c: Comparison) -> Equivalence:  #131 (line in Coconut source)
    """
    comparisonEquivalence :: Comparison a -> Equivalence a
    """  #134 (line in Coconut source)
    return Equivalence(lambda x, y: c.getComparison(x, y) == EQ())  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparisonEquivalence)  #131 (line in Coconut source)


getPredicate = ((lambda _coconut_obj: _coconut_obj.getPredicate) if TYPE_CHECKING else _coconut.operator.attrgetter("getPredicate"))  #138 (line in Coconut source)
getComparison = ((lambda _coconut_obj: _coconut_obj.getComparison) if TYPE_CHECKING else _coconut.operator.attrgetter("getComparison"))  #139 (line in Coconut source)
getEquivalence = ((lambda _coconut_obj: _coconut_obj.getEquivalence) if TYPE_CHECKING else _coconut.operator.attrgetter("getEquivalence"))  #140 (line in Coconut source)
getOp = ((lambda _coconut_obj: _coconut_obj.getOp) if TYPE_CHECKING else _coconut.operator.attrgetter("getOp"))  #141 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def phantom(x: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- anything that's both can't contain an a
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(contramap)(const(()), fmap(const(()), x))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phantom)  #144 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "Contravariant",  #153 (line in Coconut source)
    "contramap",  #154 (line in Coconut source)
    "contramapFlipped",  #155 (line in Coconut source)
    "contramapConst", "_coconut_op_U3e_U24_U3c", "_coconut_op_U3e_U24_U24_U3c",  #156 (line in Coconut source)
    "Predicate",  #159 (line in Coconut source)
    "Comparison",  #160 (line in Coconut source)
    "Equivalence",  #161 (line in Coconut source)
    "Op",  #162 (line in Coconut source)
    "defaultComparison",  #163 (line in Coconut source)
    "defaultEquivalence",  #164 (line in Coconut source)
    "comparisonEquivalence",  #165 (line in Coconut source)
    "getPredicate",  #166 (line in Coconut source)
    "getComparison",  #167 (line in Coconut source)
    "getEquivalence",  #168 (line in Coconut source)
    "getOp",  #169 (line in Coconut source)
    "phantom", "_coconut_op_U3e_U24", "_coconut_op_U24_U3c"]  #170 (line in Coconut source)
