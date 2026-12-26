#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3f465af

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Numeric/Sum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Sum (the math-functions package): sums of floats that keep what
rounding loses. (Python's math.fsum is exact, if that's all you need.)

    sum(kbn, xs)           # Kahan, Babuška, and Neumaier's
    sum(kahan, xs)

The function given first chooses the summation, by its argument's type, as in
Haskell. With any function other than kahan, kbn, and kb2, say where to start:

    sumWith(KBNSum(), func, xs)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.foldable import toList  #16 (line in Coconut source)


class Summation(T.Protocol):  #19 (line in Coconut source)
    """
    class Summation s where
        zero :: s
        add :: s -> Double -> s
    """  #24 (line in Coconut source)
    def add(self, x: float) -> T.Any:  #25 (line in Coconut source)
        ...  #25 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #25 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)

class KahanSum(_coconut.NamedTuple("KahanSum", [("total", 'float'), ("lost", 'float')])):  #28 (line in Coconut source)
    """
    data KahanSum = KahanSum Double Double
    """  #31 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('total', 'lost')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        total: float  #28 (line in Coconut source)
        lost: float  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, lost,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    def __new__(cls, total: float=0.0, lost: float=0.0):  #28 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (total, lost))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #28 (line in Coconut source)
        _field_defaults = {"total": __new__.__defaults__[0], "lost": __new__.__defaults__[1]}  #28 (line in Coconut source)

    def add(self, x: float) -> KahanSum:  #33 (line in Coconut source)
        _coconut_where_y_0 = x - self.lost  #35 (line in Coconut source)
        _coconut_where_new_0 = self.total + _coconut_where_y_0  #36 (line in Coconut source)

        return KahanSum(_coconut_where_new_0, (_coconut_where_new_0 - self.total) - _coconut_where_y_0)  #34 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __mempty__() -> KahanSum:  #39 (line in Coconut source)
        return KahanSum()  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __mappend__(self, other: KahanSum) -> KahanSum:  #41 (line in Coconut source)
        return _coconut_tail_call_of(self.add(other.total).add)(  #41 (line in Coconut source)
            -other.lost)  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'lost'))  #41 (line in Coconut source)

class KBNSum(_coconut.NamedTuple("KBNSum", [("total", 'float'), ("lost", 'float')])):  #46 (line in Coconut source)
    """
    data KBNSum = KBNSum Double Double
    """  #49 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('total', 'lost')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        total: float  #46 (line in Coconut source)
        lost: float  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, lost,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls, total: float=0.0, lost: float=0.0):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (total, lost))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #46 (line in Coconut source)
        _field_defaults = {"total": __new__.__defaults__[0], "lost": __new__.__defaults__[1]}  #46 (line in Coconut source)

    def add(self, x: float) -> KBNSum:  #51 (line in Coconut source)
        _coconut_where_new_1 = self.total + x  #53 (line in Coconut source)

        return KBNSum(_coconut_where_new_1, self.lost + _lost(self.total, x, _coconut_where_new_1))  #52 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __mempty__() -> KBNSum:  #56 (line in Coconut source)
        return KBNSum()  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __mappend__(self, other: KBNSum) -> KBNSum:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.add(other.total).add)(  #58 (line in Coconut source)
            other.lost)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'lost'))  #58 (line in Coconut source)

class KB2Sum(_coconut.NamedTuple("KB2Sum", [("total", 'float'), ("lost", 'float'), ("lost2", 'float')])):  #63 (line in Coconut source)
    """
    data KB2Sum = KB2Sum Double Double Double
    """  #66 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('total', 'lost', 'lost2')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        total: float  #63 (line in Coconut source)
        lost: float  #63 (line in Coconut source)
        lost2: float  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, lost, lost2,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    def __new__(cls, total: float=0.0, lost: float=0.0, lost2: float=0.0):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (total, lost, lost2))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #63 (line in Coconut source)
        _field_defaults = {"total": __new__.__defaults__[0], "lost": __new__.__defaults__[1], "lost2": __new__.__defaults__[2]}  #63 (line in Coconut source)

    def add(self, x: float) -> KB2Sum:  #68 (line in Coconut source)
        _coconut_where_new_2 = self.total + x  #70 (line in Coconut source)
        _coconut_where_k_0 = _lost(self.total, x, _coconut_where_new_2)  #71 (line in Coconut source)
        _coconut_where_new_lost_0 = self.lost + _coconut_where_k_0  #72 (line in Coconut source)

        return KB2Sum(_coconut_where_new_2, _coconut_where_new_lost_0, self.lost2 + _lost(self.lost, _coconut_where_k_0, _coconut_where_new_lost_0))  #69 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __mempty__() -> KB2Sum:  #75 (line in Coconut source)
        return KB2Sum()  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __mappend__(self, other: KB2Sum) -> KB2Sum:  #77 (line in Coconut source)
        return _coconut_tail_call_of(self.add(other.total).add(other.lost).add)(other.lost2)  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'lost', 'lost2'))  #77 (line in Coconut source)

def _lost(a: float, b: float, total: float) -> float:  #82 (line in Coconut source)
    """What rounding lost in a + b."""  #83 (line in Coconut source)
    return (a - total) + b if abs(a) >= abs(b) else (b - total) + a  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lost)  #82 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #87 (line in Coconut source)

def add(s: _coconut_typevar_S_0, x: float) -> _coconut_typevar_S_0:  #87 (line in Coconut source)
    """
    add :: Summation s => s -> Double -> s
    """  #90 (line in Coconut source)
    return T.cast(T.Any, s).add(x)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #87 (line in Coconut source)


def kahan(s: KahanSum) -> float:  #94 (line in Coconut source)
    """
    kahan :: KahanSum -> Double
    """  #97 (line in Coconut source)
    return s.total  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kahan)  #94 (line in Coconut source)


def kbn(s: KBNSum) -> float:  #101 (line in Coconut source)
    """
    kbn :: KBNSum -> Double
    """  #104 (line in Coconut source)
    return s.total + s.lost  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kbn)  #101 (line in Coconut source)


def kb2(s: KB2Sum) -> float:  #108 (line in Coconut source)
    """
    kb2 :: KB2Sum -> Double
    """  #111 (line in Coconut source)
    return s.total + s.lost + s.lost2  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kb2)  #108 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def sumWith(zero: _coconut_typevar_S_1, func: _coconut.typing.Callable[[_coconut_typevar_S_1], float], xs: T.Any) -> float:  #115 (line in Coconut source)
    """Any summation of xs, from its zero, and with what gets the sum from it."""  #116 (line in Coconut source)
    return _coconut_tail_call_of(func)(reduce(add, toList(xs), zero))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumWith)  #115 (line in Coconut source)


_zeros = {kahan: KahanSum(), kbn: KBNSum(), kb2: KB2Sum()}  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def sum(func: _coconut.typing.Callable[[T.Any], float], xs: T.Any) -> float:  #123 (line in Coconut source)
    """
    sum :: (Summation s, Foldable f) => (s -> Double) -> f Double -> Double
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(sumWith)(_zeros[func], func, xs)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #123 (line in Coconut source)


sumVector = sum  #130 (line in Coconut source)


def pairwiseSum(xs: _coconut.typing.Sequence[float]) -> float:  #133 (line in Coconut source)
    """
    pairwiseSum :: Vector v Double => v Double -> Double
    -- by halves, which loses less than adding from the start
    """  #137 (line in Coconut source)
    _coconut_where_half_0 = len(xs) // 2  #143 (line in Coconut source)


    return (  #138 (line in Coconut source)
        reduce((_coconut.operator.add), xs, 0.0)  #139 (line in Coconut source)
        if len(xs) <= 256  #140 (line in Coconut source)
        else pairwiseSum(xs[:_coconut_where_half_0]) + pairwiseSum(xs[_coconut_where_half_0:]))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairwiseSum)  #133 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "Summation",  #147 (line in Coconut source)
    "KahanSum",  #148 (line in Coconut source)
    "KBNSum",  #149 (line in Coconut source)
    "KB2Sum",  #150 (line in Coconut source)
    "add",  #151 (line in Coconut source)
    "kahan",  #152 (line in Coconut source)
    "kbn",  #153 (line in Coconut source)
    "kb2",  #154 (line in Coconut source)
    "sumWith",  #155 (line in Coconut source)
    "sum",  #156 (line in Coconut source)
    "sumVector",  #157 (line in Coconut source)
    "pairwiseSum"]  #158 (line in Coconut source)
