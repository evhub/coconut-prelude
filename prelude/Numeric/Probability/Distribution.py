#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d629879

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Numeric/Probability/Distribution.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Probability.Distribution (the probability package): values, and how likely each is.

    import prelude.Numeric.Probability.Distribution as Dist
    from prelude import over

    die = Dist.uniform(range(1, 7))
    Dist.probability((x => x > 3), die)         # 1 % 2
    both = Dist.norm(die + die)                 # the sum of two dice
    Dist.filter((x => x > 10), both)            # fromFreqs [(11,2 % 3),(12,1 % 3)]
    Dist.choose(over(1, 10), "rain", "sun")

Probabilities are Fractions, for exact results, wherever only ints and Fractions go into them, and
floats where a float does. A Dist is a monad, whose binds multiply probabilities; the same
value can be in it several times until norm (or map, unfold, or arithmetic) adds them up.

It has to be imported qualified, for its map and filter. The type is Haskell's T, and the function
that Haskell calls ?? is probability, since that's another operator in Coconut. Two
distributions are == if they're the same once they're normalized, which in Haskell is an error.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.classes import Monadic  #24 (line in Coconut source)
from prelude.base.classes import asTypeOf  #24 (line in Coconut source)
from prelude.base.deriving import deriving  #25 (line in Coconut source)
from prelude.base.deriving import Ord  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.io import putStr  #26 (line in Coconut source)
from prelude.base.num import over  #27 (line in Coconut source)
from prelude.base.num import signum  #27 (line in Coconut source)
from prelude.base.num import sqrt  #27 (line in Coconut source)
from prelude.base.show import show  #28 (line in Coconut source)
from prelude.base.show import showParen  #28 (line in Coconut source)
from prelude.base.show import showString  #28 (line in Coconut source)
from prelude.base.show import showsPrec  #28 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import error  #29 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #30 (line in Coconut source)
from prelude.Numeric.Probability import Shape as _Shape  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    Event = _coconut.TypeAliasType("Event", '_coconut.typing.Callable[[_coconut_typevar_A_0], bool]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Event = _coconut_type_alias('Event', '_coconut.typing.Callable[[_coconut_typevar_A_0], bool]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #36 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Spread = _coconut.TypeAliasType("Spread", '_coconut.typing.Callable[[_coconut.typing.Iterable[_coconut_typevar_A_1]], Dist[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Spread = _coconut_type_alias('Spread', '_coconut.typing.Callable[[_coconut.typing.Iterable[_coconut_typevar_A_1]], Dist[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #37 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Dist(_coconut.data_ops, _coconut.typing.Tuple['T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #40 (line in Coconut source)
        __match_args__ = ('decons',)  #40 (line in Coconut source)
        def __new__(cls, decons: 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any])]'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def decons(self) -> 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any])]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Dist(_coconut.NamedTuple("Dist", [("decons", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any])]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Dist(_coconut_data_fields_Dist[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #40 (line in Coconut source)
    """
    newtype T prob a = Cons {decons :: [(a, prob)]}
    -- values with their probabilities, which add up to 1
    """  #44 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('decons',)  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        decons: T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any])]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decons,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)

    @staticmethod  #46 (line in Coconut source)
    def __pure__(x: _coconut_typevar_X_0) -> Dist[_coconut_typevar_X_0]:  #47 (line in Coconut source)
        return Dist([(x, 1),])  #47 (line in Coconut source)


    def __fmap__(  #49 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0]) -> Dist[_coconut_typevar_B_0]:  #50 (line in Coconut source)
        return Dist(  #49 (line in Coconut source)
            [(func(x), p) for x, p in self.decons])  #50 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], Dist[_coconut_typevar_B_1]]) -> Dist[_coconut_typevar_B_1]:  #53 (line in Coconut source)
        return Dist([(y, q * p) for x, p in self.decons for y, q in _dist(func(x)).decons])  #54 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Dist[T.Any]:  #56 (line in Coconut source)
        return Dist([  #57 (line in Coconut source)
                (f(x), q * p)  #59 (line in Coconut source)
                for f, p in T.cast(T.List[T.Any], self.decons)  #60 (line in Coconut source)
                for x, q in _dist(other).decons])  #61 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __fromFrequencies__(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Dist[T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(fromFreqs)(xs)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            return ((_coconut.isinstance)(other, Dist) and (equal)(self, other))  #69 (line in Coconut source)
        else:  #69 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, Dist)  #69 (line in Coconut source)
            if not _coconut_tail_operand_0:  #69 (line in Coconut source)
                return _coconut_tail_operand_0  #69 (line in Coconut source)
            return _coconut_tail_call_of((equal))(self, other)  #69 (line in Coconut source)



    __hash__: T.Any = None  #72 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __showsPrec__(self, d: int) -> T.Any:  #74 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(_then(self), showString("fromFreqs ")))  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __add__(self, other: T.Any) -> Dist[T.Any]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(_with)((_coconut.operator.add), self, other)  #77 (line in Coconut source)

    @_coconut_tco  #78 (line in Coconut source)
    def __radd__(self, other: T.Any) -> Dist[T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(_with)((_coconut.operator.add), other, self)  #78 (line in Coconut source)

    @_coconut_tco  #79 (line in Coconut source)
    def __sub__(self, other: T.Any) -> Dist[T.Any]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(_with)((_coconut_minus), self, other)  #79 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> Dist[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(_with)((_coconut_minus), other, self)  #80 (line in Coconut source)

    @_coconut_tco  #81 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Dist[T.Any]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(_with)((_coconut.operator.mul), self, other)  #81 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> Dist[T.Any]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_with)((_coconut.operator.mul), other, self)  #82 (line in Coconut source)

    @_coconut_tco  #83 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Dist[T.Any]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_over, self, other)  #83 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> Dist[T.Any]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_over, other, self)  #84 (line in Coconut source)

    @_coconut_tco  #85 (line in Coconut source)
    def __neg__(self) -> Dist[T.Any]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(lambda x: -T.cast(T.Any, x))  #85 (line in Coconut source)

    @_coconut_tco  #86 (line in Coconut source)
    def __abs__(self) -> Dist[T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(map)(T.cast(T.Any, abs), self)  #86 (line in Coconut source)

    @_coconut_tco  #87 (line in Coconut source)
    def __signum__(self) -> Dist[T.Any]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(map)(T.cast(T.Any, signum), self)  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decons',))  #87 (line in Coconut source)

def _dist(x: T.Any) -> Dist[T.Any]:  #90 (line in Coconut source)
    """A distribution, also from a placeholder such as pure(x)."""  #91 (line in Coconut source)
    return T.cast(T.Any, (asTypeOf)(x, certainly(())))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dist)  #90 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _over(x: T.Any, y: T.Any) -> T.Any:  #95 (line in Coconut source)
    """Division that's exact if it can be."""  #96 (line in Coconut source)
    if (_coconut.isinstance)(x, int) and (_coconut.isinstance)(y, int):  #97 (line in Coconut source)
        return _coconut_tail_call_of(over)(x, y)  #97 (line in Coconut source)
    return x / y  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #95 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _with(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> Dist[T.Any]:  #100 (line in Coconut source)
    """What an operator makes of two distributions, or of one and a number."""  #101 (line in Coconut source)
    return _coconut_tail_call_of(norm)(Dist([  #102 (line in Coconut source)
        (func(a, b), q * p)  #103 (line in Coconut source)
        for a, p in _either(x).decons  #104 (line in Coconut source)
        for b, q in _either(y).decons]))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #100 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _either(x: T.Any) -> Dist[T.Any]:  #109 (line in Coconut source)
    if (_coconut.isinstance)(x, Dist):  #109 (line in Coconut source)
        return x  #109 (line in Coconut source)
    return _coconut_tail_call_of(certainly)(x)  #109 (line in Coconut source)


# Events, and what is always so:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #109 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #115 (line in Coconut source)

def oneOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> Event[_coconut_typevar_A_3]:  #115 (line in Coconut source)
    """
    oneOf :: Eq a => [a] -> Event a
    """  #118 (line in Coconut source)
    known = list(xs)  #119 (line in Coconut source)
    return lambda x: x in known  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #115 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #123 (line in Coconut source)

def just(x: _coconut_typevar_A_4) -> Event[_coconut_typevar_A_4]:  #123 (line in Coconut source)
    """
    just :: Eq a => a -> Event a
    """  #126 (line in Coconut source)
    return (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ()))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(just)  #123 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #130 (line in Coconut source)

def certainly(x: _coconut_typevar_A_5) -> Dist[_coconut_typevar_A_5]:  #130 (line in Coconut source)
    """
    certainly :: Num prob => a -> T prob a
    """  #133 (line in Coconut source)
    return Dist([(x, 1),])  #134 (line in Coconut source)


# Making sure of them:

#: how far a total can be from 1
if not TYPE_CHECKING: _coconut_lazy_annotate_def(certainly)  #130 (line in Coconut source)


errorMargin: float = 10 * 2.0**-53  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


def approx(x: Dist[T.Any], y: Dist[T.Any]) -> bool:  #143 (line in Coconut source)
    """
    approx :: (RealFloat prob, Ord a) => T prob a -> T prob a -> Bool
    -- if they are the same but for rounding
    """  #147 (line in Coconut source)
    _coconut_where_xs_0, _coconut_where_ys_0 = normP(x.decons), normP(y.decons)  #152 (line in Coconut source)


    return (  #148 (line in Coconut source)
        [a for a, _ in _coconut_where_xs_0] == [b for b, _ in _coconut_where_ys_0]  #149 (line in Coconut source)
        and all((abs(p - q) < errorMargin for (_, p), (_, q) in zip(_coconut_where_xs_0, _coconut_where_ys_0))))  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(approx)  #143 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #155 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #155 (line in Coconut source)

def lift(  #155 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[_coconut_typevar_A_6, T.Any])]], T.List[(_coconut.typing.Tuple[_coconut_typevar_B_2, T.Any])]],  #156 (line in Coconut source)
    dist: Dist[_coconut_typevar_A_6]  #157 (line in Coconut source)
    ) -> Dist[_coconut_typevar_B_2]:  #158 (line in Coconut source)
    """
    lift :: Num prob => ([(a, prob)] -> [(b, prob)]) -> T prob a -> T prob b
    """  #161 (line in Coconut source)
    return Dist(func(dist.decons))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #155 (line in Coconut source)


def size(dist: Dist[T.Any]) -> int:  #165 (line in Coconut source)
    """
    size :: T prob a -> Int
    """  #168 (line in Coconut source)
    return len(dist.decons)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #165 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def check(dist: Dist[_coconut_typevar_A_7]) -> Dist[_coconut_typevar_A_7]:  #172 (line in Coconut source)
    """
    check :: (RealFloat prob, Show prob) => T prob a -> T prob a
    -- an error unless the probabilities add up to 1
    """  #176 (line in Coconut source)
    _coconut_where_total_0 = sumP(dist.decons)  #182 (line in Coconut source)


    if abs(1 - _coconut_where_total_0) < errorMargin:  #179 (line in Coconut source)
        return dist  #178 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Illegal distribution: total probability = {show(_coconut_where_total_0)}")  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #172 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def cons(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_8, T.Any])]) -> Dist[_coconut_typevar_A_8]:  #185 (line in Coconut source)
    """
    cons :: (RealFloat prob, Show prob) => [(a, prob)] -> T prob a
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(check)(Dist(list(xs)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #185 (line in Coconut source)


def sumP(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #192 (line in Coconut source)
    """
    sumP :: Num prob => [(a, prob)] -> prob
    """  #195 (line in Coconut source)
    return sum((p for _, p in xs))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumP)  #192 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #199 (line in Coconut source)

def sortP(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_9, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_9, T.Any])]:  #199 (line in Coconut source)
    """
    sortP :: Ord prob => [(a, prob)] -> [(a, prob)]
    """  #202 (line in Coconut source)
    return sorted(xs, key=_coconut.operator.itemgetter((1)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortP)  #199 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #206 (line in Coconut source)

def sortPDesc(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_10, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_10, T.Any])]:  #206 (line in Coconut source)
    """
    sortPDesc :: Ord prob => [(a, prob)] -> [(a, prob)]
    -- the most likely first
    """  #210 (line in Coconut source)
    return sorted(xs, key=_coconut.operator.itemgetter((1)), reverse=True)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortPDesc)  #206 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #214 (line in Coconut source)

def sortElem(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_11, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_11, T.Any])]:  #214 (line in Coconut source)
    """
    sortElem :: Ord a => [(a, prob)] -> [(a, prob)]
    """  #217 (line in Coconut source)
    return sorted(xs, key=T.cast(T.Any, _coconut.operator.itemgetter((0))))  #218 (line in Coconut source)


# Adding up what's there several times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortElem)  #214 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #224 (line in Coconut source)

def norm(dist: Dist[_coconut_typevar_A_12]) -> Dist[_coconut_typevar_A_12]:  #224 (line in Coconut source)
    """
    norm :: (Num prob, Ord a) => T prob a -> T prob a
    -- with each value once, in order (or in the order they came in, if they have none)
    """  #228 (line in Coconut source)
    return Dist(normP(dist.decons))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #224 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def normP(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_13, T.Any])]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_13, T.Any])]:  #232 (line in Coconut source)
    """
    norm' :: (Num prob, Ord a) => [(a, prob)] -> [(a, prob)]
    """  #235 (line in Coconut source)
    pairs = list(xs)  #236 (line in Coconut source)
    added: Expected[T.Any] = safe_call(  #237 (line in Coconut source)
        collectby, _coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1)), reduce_func=(_coconut.operator.add))  #238 (line in Coconut source)
    # (lists, for example, can't be keys)
    together = list(T.cast(T.Any, added.result).items()) if added else _by_order(pairs)  #241 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(sortElem, together).result_or)(together)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normP)  #232 (line in Coconut source)


def _by_order(pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #245 (line in Coconut source)
    return reduce(_put, sortElem(pairs), [])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_order)  #245 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    def _put(done: T.List[(_coconut.typing.Tuple[T.Any, T.Any])], pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #249 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #251 (line in Coconut source)
        _coconut_case_item_0 = done  #251 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pair,)))  #251 (line in Coconut source)
        _coconut_case_item_1 = pair  #251 (line in Coconut source)
        if _coconut.bool():  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #251 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #251 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[-1]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #251 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #251 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #251 (line in Coconut source)
            x = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            p = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            before = _coconut.list(_coconut_case_item_0)[0:-1]  #251 (line in Coconut source)
            y = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            q = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            if x == y:  #251 (line in Coconut source)
                return before + [(x, p + q),]  #251 (line in Coconut source)
        return done + [pair,]  #252 (line in Coconut source)


else:  #249 (line in Coconut source)
    @_coconut_match_params('0 done, pair', {"done": 'T.List[(_coconut.typing.Tuple[T.Any, T.Any])]', "pair": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'T.List[(_coconut.typing.Tuple[T.Any, T.Any])]'})  #249 (line in Coconut source)
    def _put(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #249 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        if not _coconut_match_check_0:  #251 (line in Coconut source)
            if _coconut_match_args_len == 2:  #251 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #251 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #251 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #251 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_0) >= 1) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #251 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[-1]  #251 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1[0]  #251 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_1[1]  #251 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #251 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #251 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_2[1]  #251 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0[:-1]  #251 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_3  #251 (line in Coconut source)
                            if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  #251 (line in Coconut source)
                p = _coconut_match_set_name_p  #251 (line in Coconut source)
                before = _coconut_match_set_name_before  #251 (line in Coconut source)
                y = _coconut_match_set_name_y  #251 (line in Coconut source)
                q = _coconut_match_set_name_q  #251 (line in Coconut source)
                if x == y:  #251 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #251 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #251 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #251 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([*before, (x, p)], (y, q), if x == y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)

                    return before + [(x, p + q),]  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_0 = False  #251 (line in Coconut source)

        if not _coconut_match_check_0:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pair" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #252 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pair")  #252 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_4  #252 (line in Coconut source)
                _coconut_match_set_name_pair = _coconut_match_temp_5  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_0 = True  #252 (line in Coconut source)
            if _coconut_match_check_0:  #252 (line in Coconut source)
                done = _coconut_match_set_name_done  #252 (line in Coconut source)
                pair = _coconut_match_set_name_pair  #252 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #252 (line in Coconut source)
                    done, = _coconut_match_iterators_0.finish((0,), done)  #252 (line in Coconut source)

                return done + [pair,]  #252 (line in Coconut source)



        if _coconut_match_check_0 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




def equal(x: Dist[T.Any], y: Dist[T.Any]) -> bool:  #255 (line in Coconut source)
    """
    equal :: (Num prob, Eq prob, Ord a) => T prob a -> T prob a -> Bool
    """  #258 (line in Coconut source)
    return normP(x.decons) == normP(y.decons)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equal)  #255 (line in Coconut source)


def pretty(show_prob: _coconut.typing.Callable[[T.Any], str], dist: Dist[T.Any]) -> str:  #262 (line in Coconut source)
    """
    pretty :: (Ord a, Show a, Num prob, Ord prob) => (prob -> String) -> T prob a -> String
    -- a line for each value, the most likely first
    """  #266 (line in Coconut source)
    _coconut_where_shown_0 = [(show(x), p) for x, p in sortPDesc(normP(dist.decons))]  #272 (line in Coconut source)
    _coconut_where_width_0 = max((len(x) for x, _ in _coconut_where_shown_0), default=0)  #273 (line in Coconut source)


    return (  #267 (line in Coconut source)
        "".join([f"{x:>{_coconut_where_width_0}} {show_prob(p)}\n" for x, p in _coconut_where_shown_0]) if  #268 (line in Coconut source)
        _coconut_where_shown_0 else "Impossible")  #270 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #262 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def display(dist: Dist[T.Any]) -> IO[T.Any]:  #276 (line in Coconut source)
    """
    (//%) :: (Ord a, Show a) => T Rational a -> () -> IO ()
    -- prints a distribution, as pretty makes it
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(pretty(show, dist))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(display)  #276 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _then(dist: Dist[T.Any]) -> T.Any:  #284 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(11, sortPDesc(normP(dist.decons)))  #284 (line in Coconut source)


# Spreading probabilities over a list of values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #284 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #290 (line in Coconut source)

def choose(p: T.Any, x: _coconut_typevar_A_14, y: _coconut_typevar_A_14) -> Dist[_coconut_typevar_A_14]:  #290 (line in Coconut source)
    """
    choose :: Num prob => prob -> a -> a -> T prob a
    -- the first with that probability, or else the second
    """  #294 (line in Coconut source)
    return Dist([(x, p), (y, 1 - p)])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #290 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #298 (line in Coconut source)

def fromFreqs(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_15, T.Any])]) -> Dist[_coconut_typevar_A_15]:  #298 (line in Coconut source)
    """
    fromFreqs :: Fractional prob => [(a, prob)] -> T prob a
    -- from how often each value is found
    """  #302 (line in Coconut source)
    _coconut_where_pairs_0 = list(xs)  #304 (line in Coconut source)
    _coconut_where_total_1 = sumP(_coconut_where_pairs_0)  #305 (line in Coconut source)


    return Dist([(x, _over(p, _coconut_where_total_1)) for x, p in _coconut_where_pairs_0])  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFreqs)  #298 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def relative(ns: _coconut.typing.Iterable[T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> Dist[_coconut_typevar_A_16]:  #308 (line in Coconut source)
    """
    relative :: Fractional prob => [prob] -> Spread prob a
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(fromFreqs)(zip(xs, ns))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #308 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def enum(ns: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Dist[_coconut_typevar_A_17]:  #315 (line in Coconut source)
    """
    enum :: Fractional prob => [Int] -> Spread prob a
    -- enum([90, 9, 1], ["common", "rare", "unique"])
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(relative)(ns, xs)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #315 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def shape(func: _Shape.Shape, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Dist[_coconut_typevar_A_18]:  #323 (line in Coconut source)
    """
    shape :: Fractional prob => (prob -> prob) -> Spread prob a
    -- by a function of where each value is, from 0 for the first to 1 for the last
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(fromFreqs)(shaped(func, xs))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shape)  #323 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def shaped(func: _Shape.Shape, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_19, T.Any])]:  #331 (line in Coconut source)
    """What shape makes a distribution from: values, and how often each is found."""  #332 (line in Coconut source)
    _coconut_where_values_0 = list(xs)  #340 (line in Coconut source)


    if not _coconut_where_values_0:  # (it's certain, where in Haskell it's at 0)  #334 (line in Coconut source)
        return _coconut_tail_call_of(error)("Probability.shape: empty list")  # (it's certain, where in Haskell it's at 0)  #334 (line in Coconut source)
    return [(x, 1) for x in _coconut_where_values_0] if len(_coconut_where_values_0) == 1 else [  # (it's certain, where in Haskell it's at 0)  #336 (line in Coconut source)
        (x, func(over(i, len(_coconut_where_values_0) - 1))) for i, x in enumerate(_coconut_where_values_0)]  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shaped)  #331 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def linear(xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> Dist[_coconut_typevar_A_20]:  #343 (line in Coconut source)
    """
    linear :: Fractional prob => Spread prob a
    -- each more likely than the one before it, from 0
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.linear, xs)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linear)  #343 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def uniform(xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> Dist[_coconut_typevar_A_21]:  #351 (line in Coconut source)
    """
    uniform :: Fractional prob => Spread prob a
    -- all as likely
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.uniform, xs)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #351 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def negExp(xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> Dist[_coconut_typevar_A_22]:  #359 (line in Coconut source)
    """
    negExp :: Floating prob => Spread prob a
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.negExp, xs)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negExp)  #359 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #366 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def normal(xs: _coconut.typing.Iterable[_coconut_typevar_A_23]) -> Dist[_coconut_typevar_A_23]:  #366 (line in Coconut source)
    """
    normal :: Floating prob => Spread prob a
    -- the middle is the most likely
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.normal, xs)  #371 (line in Coconut source)


# Taking them apart, and changing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normal)  #366 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #377 (line in Coconut source)

def extract(dist: Dist[_coconut_typevar_A_24]) -> T.List[_coconut_typevar_A_24]:  #377 (line in Coconut source)
    """
    extract :: T prob a -> [a]
    """  #380 (line in Coconut source)
    return [x for x, _ in dist.decons]  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #377 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #384 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut_typevar_B_3], dist: Dist[_coconut_typevar_A_25]) -> Dist[_coconut_typevar_B_3]:  #384 (line in Coconut source)
    """
    map :: (Num prob, Ord b) => (a -> b) -> T prob a -> T prob b
    -- fmap, and then norm
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(norm)(dist.__fmap__(func))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #384 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def unfold(dist: Dist[Dist[_coconut_typevar_A_26]]) -> Dist[_coconut_typevar_A_26]:  #392 (line in Coconut source)
    """
    unfold :: (Num prob, Ord a) => T prob (T prob a) -> T prob a
    -- join, and then norm
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(norm)(dist.__bind__(ident))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #392 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def cond(test: Dist[bool], yes: Dist[_coconut_typevar_A_27], no: Dist[_coconut_typevar_A_27]) -> Dist[_coconut_typevar_A_27]:  #400 (line in Coconut source)
    """
    cond :: Num prob => T prob Bool -> T prob a -> T prob a -> T prob a
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(test.__bind__)(lambda b: yes if b else no)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cond)  #400 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def truth(dist: Dist[bool]) -> T.Any:  #407 (line in Coconut source)
    """
    truth :: Num prob => T prob Bool -> prob
    -- how likely it's True
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(probability)(ident, dist)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truth)  #407 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def filter(event: Event[_coconut_typevar_A_28], dist: Dist[_coconut_typevar_A_28]) -> Dist[_coconut_typevar_A_28]:  #415 (line in Coconut source)
    """
    filter :: Fractional prob => (a -> Bool) -> T prob a -> T prob a
    -- given that something happened
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(fromFreqs)([(x, p) for x, p in dist.decons if event(x)])  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #415 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def _coconut_op_U3f_U3d_U3c_U3c(event: T.Any, dist: Dist[T.Any]) -> Dist[T.Any]:  #423 (line in Coconut source)
    """
    (?=<<) :: Fractional prob => (a -> Bool) -> T prob a -> T prob a
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(filter)(event, dist)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U3d_U3c_U3c)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _coconut_op_U3e_U3e_U3d_U3f(dist: Dist[T.Any], event: T.Any) -> Dist[T.Any]:  #430 (line in Coconut source)
    """
    (>>=?) :: Fractional prob => T prob a -> (a -> Bool) -> T prob a
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(filter)(event, dist)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3e_U3d_U3f)  #430 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #437 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #437 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_29], Maybe[_coconut_typevar_B_4]], dist: Dist[_coconut_typevar_A_29]) -> Dist[_coconut_typevar_B_4]:  #437 (line in Coconut source)
    """
    mapMaybe :: Fractional prob => (a -> Maybe b) -> T prob a -> T prob b
    """  #440 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            p = x = _coconut.typing.cast(_coconut.typing.Any, None)  #441 (line in Coconut source)
        else:  #441 (line in Coconut source)
            try: p = _coconut_lambda_locals_0['p'] if 'p' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #441 (line in Coconut source)
            except _coconut.NameError: pass  #441 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #441 (line in Coconut source)
            except _coconut.NameError: pass  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_lambda_0 = (lambda y: ((y, p)))  #441 (line in Coconut source)
        else:  #441 (line in Coconut source)
            def _coconut_lambda_0(y):  #441 (line in Coconut source)
                return (y, p)  #441 (line in Coconut source)

        return _coconut_lambda_0  #441 (line in Coconut source)
    return _coconut_tail_call_of(fromFreqs)(catMaybes([func(x).__fmap__(((lambda y: ((y, p))) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, lambda: x, ))))) for x, p in dist.decons]))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #437 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #445 (line in Coconut source)
@deriving(Ord)  #444 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Select'))  #445 (line in Coconut source)
class _coconut_union_Select(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_30]):  #445 (line in Coconut source)
    """
    data Select a = Case a | Other
    """  #448 (line in Coconut source)
    __slots__ = ()  #445 (line in Coconut source)
    if TYPE_CHECKING:  #445 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Select[_coconut.typing.Any]], ...]]'  #445 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Select[_coconut.typing.Any]]]'  #445 (line in Coconut source)
    else:  #445 (line in Coconut source)
        _coconut_union_variants = ('Case', 'Other')  #445 (line in Coconut source)
if TYPE_CHECKING:  #449 (line in Coconut source)
    class _coconut_data_fields_Case(_coconut.typing.Tuple['_coconut_typevar_A_30'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #449 (line in Coconut source)
        __match_args__ = ('x',)  #449 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_30'):  #449 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #449 (line in Coconut source)
        @_coconut.property  #449 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_30':  #449 (line in Coconut source)
            raise _coconut.NotImplementedError()  #449 (line in Coconut source)
else:  #449 (line in Coconut source)
    class _coconut_data_fields_Case(_coconut.NamedTuple("Case", [("x", '_coconut_typevar_A_30')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #449 (line in Coconut source)
        __slots__ = ()  #449 (line in Coconut source)
class Case(_coconut_union_Select[_coconut_typevar_A_30], _coconut_data_fields_Case[_coconut_typevar_A_30], _coconut.union_variant):  #449 (line in Coconut source)
    __slots__ = ()  #449 (line in Coconut source)
    _coconut_is_data = True  #449 (line in Coconut source)
    __match_args__ = ('x',)  #449 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #449 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #449 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #449 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #449 (line in Coconut source)
    def __eq__(self, other):  #449 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #449 (line in Coconut source)
    def __hash__(self):  #449 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #449 (line in Coconut source)
    if not TYPE_CHECKING:  #449 (line in Coconut source)
        x: _coconut_typevar_A_30  #449 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #449 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #449 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #449 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #449 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #449 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #449 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #449 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #449 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #449 (line in Coconut source)
class Other(_coconut_union_Select[_coconut_typevar_A_30], _coconut.collections.namedtuple("Other", ()), _coconut.union_variant):  #450 (line in Coconut source)
    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ()  #450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)



if TYPE_CHECKING:  #445 (line in Coconut source)
    Select: _coconut.typing.TypeAlias = _coconut.typing.Union[Case[_coconut_typevar_A_30], Other[_coconut_typevar_A_30]]  #445 (line in Coconut source)
else:  #445 (line in Coconut source)
    _coconut_union_Select.__union_variants__ = (Case, Other)  #445 (line in Coconut source)
    _coconut_union_Select.__union__ = _coconut_union_Select  #445 (line in Coconut source)
    Select = _coconut_union_Select  #445 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #453 (line in Coconut source)

def select(test: _coconut.typing.Callable[[T.Any], bool], dist: Dist[_coconut_typevar_A_31]) -> Dist[Select[_coconut_typevar_A_31]]:  #453 (line in Coconut source)
    """
    select :: (Num prob, Ord prob, Ord a) => (prob -> Bool) -> T prob a -> T prob (Select a)
    -- only the values whose probability is right, with the rest as one
    """  #457 (line in Coconut source)
    _coconut_where_pairs_1 = normP(dist.decons)  #459 (line in Coconut source)
    _coconut_where_chosen_0: T.List[(_coconut.typing.Tuple[Select[_coconut_typevar_A_31], T.Any])] = [(Case(x), p) for x, p in _coconut_where_pairs_1 if test(p)]  #460 (line in Coconut source)
    _coconut_where_rest_0: (_coconut.typing.Tuple[Select[_coconut_typevar_A_31], T.Any]) = (  #461 (line in Coconut source)
        Other(),  #462 (line in Coconut source)
        sumP([(x, p) for x, p in _coconut_where_pairs_1 if not test(p)]))  #463 (line in Coconut source)


    return Dist([_coconut_where_rest_0,] + _coconut_where_chosen_0)  #458 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #453 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def above(p: T.Any, dist: Dist[_coconut_typevar_A_32]) -> Dist[Select[_coconut_typevar_A_32]]:  #467 (line in Coconut source)
    """
    above :: (Num prob, Ord prob, Ord a) => prob -> T prob a -> T prob (Select a)
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(select)((_coconut_complex_partial(_coconut.operator.ge, {1: p}, 2, ())), dist)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #467 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def below(p: T.Any, dist: Dist[_coconut_typevar_A_33]) -> Dist[Select[_coconut_typevar_A_33]]:  #474 (line in Coconut source)
    """
    below :: (Num prob, Ord prob, Ord a) => prob -> T prob a -> T prob (Select a)
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(select)((_coconut_complex_partial(_coconut.operator.le, {1: p}, 2, ())), dist)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(below)  #474 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def selectP(dist: Dist[_coconut_typevar_A_34], p: T.Any) -> _coconut_typevar_A_34:  #481 (line in Coconut source)
    """
    selectP :: (Num prob, Ord prob) => T prob a -> prob -> a
    -- the value that's at a point from 0 to 1
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(scanP)(p, dist.decons)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectP)  #481 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def scanP(p: T.Any, xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_35, T.Any])]) -> _coconut_typevar_A_35:  #489 (line in Coconut source)
    """
    scanP :: (Num prob, Ord prob) => prob -> [(a, prob)] -> a
    """  #492 (line in Coconut source)
    _coconut_where_pairs_2 = list(xs)  #500 (line in Coconut source)
    _coconut_where_ends_0 = scan((_coconut.operator.add), [q for _, q in _coconut_where_pairs_2])  #501 (line in Coconut source)
    _coconut_where_found_0 = [pair for pair, end in zip(_coconut_where_pairs_2, _coconut_where_ends_0) if p <= end]  #502 (line in Coconut source)


    if _coconut_where_found_0:  #496 (line in Coconut source)
        return _coconut_where_found_0[0][0]  #496 (line in Coconut source)
    if _coconut_where_pairs_2:  #496 (line in Coconut source)
        return _coconut_where_pairs_2[-1][0]  #496 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #496 (line in Coconut source)
            "Probability.scanP: distribution must be non-empty")  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanP)  #489 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #509 (line in Coconut source)
def probability(event: Event[_coconut_typevar_A_36], dist: Dist[_coconut_typevar_A_36]) -> T.Any:  #505 (line in Coconut source)
    """
    (??) :: Num prob => Event a -> T prob a -> prob
    -- how likely something is
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(sumP)([(x, p) for x, p in dist.decons if event(x)])  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(probability)  #505 (line in Coconut source)


def expected(dist: Dist[T.Any]) -> T.Any:  #513 (line in Coconut source)
    """
    expected :: Num a => T a a -> a
    """  #516 (line in Coconut source)
    return sum((x * p for x, p in dist.decons))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expected)  #513 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def variance(dist: Dist[T.Any]) -> T.Any:  #520 (line in Coconut source)
    """
    variance :: Num a => T a a -> a
    """  #523 (line in Coconut source)
    _coconut_where_mean_0 = expected(dist)  #525 (line in Coconut source)


    return _coconut_tail_call_of(expected)(dist.__fmap__(lambda x: (x - _coconut_where_mean_0)**2))  #524 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #520 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def stdDev(dist: Dist[T.Any]) -> T.Any:  #528 (line in Coconut source)
    """
    stdDev :: Floating a => T a a -> a
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(variance(dist))  #532 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdDev)  #528 (line in Coconut source)
