#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4035f21a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Poly/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Poly (the poly package): polynomials.

    p = X ** 2 - 1                              # 1 * X^2 + 0 * X + (-1)
    p * (X + 2)                                 # 1 * X^3 + 2 * X^2 + (-1) * X + (-2)
    eval(p, 3), subst(p, X + 1), deriv(p)       # 8, 1 * X^2 + 2 * X + 0, 2 * X + 0
    gcd(p, X ** 2 + 2 * X + 1)                  # 1 * X + 1, by Data.Euclidean's gcd
    p // (X + Fraction(1, 2)), p % (X + 5)      # with a Field's coefficients, or if they divide

A Poly has all of its coefficients, starting with the constant one; Data.Poly.Sparse's have only
those that aren't zero, Data.Poly.Multi's have any number of variables, and Data.Poly.Laurent's
can have negative powers. Data.Poly.Orthogonal has the famous families.

Coefficients can be numbers, or anything else in Data.Semiring: bools, Mod(3, 7), and so on. An int
in a polynomial with other coefficients stands for that semiring's number, as a literal does in
Haskell, so there's one X for all of them, and Data.Poly.Semiring's functions are these ones.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
from itertools import takewhile as _takewhile  #20 (line in Coconut source)

from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Data.Poly.Internal import Arithmetic  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import Powers  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import alike  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import common_divisor  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import divided  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import horner  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import is_zero  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import over  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import plain  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import quot_rem  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import scaled  #24 (line in Coconut source)
from prelude.Data.Poly.Internal import shows_terms  #24 (line in Coconut source)
from prelude.Data.Euclidean import quotRem as _quotRem  #38 (line in Coconut source)
from prelude.Data.Semiring import plus  #39 (line in Coconut source)
from prelude.Data.Semiring import times  #39 (line in Coconut source)
from prelude.Data.Semiring import zero  #39 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Poly(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('unPoly',)  #43 (line in Coconut source)
        def __new__(cls, unPoly: 'T.Any') -> 'Poly[_coconut.typing.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def unPoly(self) -> 'T.Any':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Poly(_coconut.NamedTuple("Poly", [("unPoly", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
@derive_data_methods  #42 (line in Coconut source)
class Poly(_coconut_data_fields_Poly[_coconut_typevar_A_0], Arithmetic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
    """
    data Poly v a = Poly {unPoly :: v a}
    -- made by toPoly, X, and arithmetic; its field is a tuple of coefficients, from the constant
    --  one, whose last isn't zero
    """  #48 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('unPoly',)  #43 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        unPoly: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPoly,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #43 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #43 (line in Coconut source)
        __iter_getitem__ = None  #43 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #50 (line in Coconut source)
        return iter(self.unPoly)  #50 (line in Coconut source)


    def __len__(self) -> int:  #52 (line in Coconut source)
        return len(self.unPoly)  #52 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #54 (line in Coconut source)
        return self.unPoly[i]  #54 (line in Coconut source)


    def __contains__(self, c: T.Any) -> bool:  #56 (line in Coconut source)
        return c in self.unPoly  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def _constant(c: T.Any) -> Poly[T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(Poly)(() if is_zero(c) else (c,))  #59 (line in Coconut source)


    def _coefficients(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #61 (line in Coconut source)
        return self.unPoly  #61 (line in Coconut source)


    def _key(self) -> T.Any:  #63 (line in Coconut source)
        return (self.unPoly[0] if len(self) == 1 else self.unPoly if self else 0)  #64 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def _each(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(toPoly)((func(c) for c in self))  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self._equals)(other)  #69 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #71 (line in Coconut source)
        return not self == other  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __hash__(self) -> int:  #73 (line in Coconut source)
        return _coconut_tail_call_of(self._hash)()  #73 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #75 (line in Coconut source)
        return [*self,] < [*self._of(other),]  #75 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #77 (line in Coconut source)
        return [*self,] <= [*self._of(other),]  #77 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #79 (line in Coconut source)
        return [*self,] > [*self._of(other),]  #79 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #81 (line in Coconut source)
        return [*self,] >= [*self._of(other),]  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __repr__(self) -> str:  #83 (line in Coconut source)
        return _coconut_tail_call_of(self.__showsPrec__(0))("")  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(shows_terms)([([i,], c) for i, c in enumerate(self)], d)  #86 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> Poly[T.Any]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(toPoly)(xs)  #89 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #91 (line in Coconut source)
        return [*self,]  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __rnf__(self) -> Unit:  #93 (line in Coconut source)
        return _coconut_tail_call_of((const(())))(consume(self.unPoly))  #93 (line in Coconut source)

    # Semiring, Ring, GcdDomain, and Euclidean:


    @_coconut_tco  #97 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  #97 (line in Coconut source)
        xs, ys = alike(self.unPoly, other.unPoly)  #98 (line in Coconut source)
        shorter, longer = min(len(xs), len(ys)), max(xs, ys, key=len)  #99 (line in Coconut source)
        return _coconut_tail_call_of(toPoly)([*map((_coconut.operator.add) if plain(xs, ys) else plus, xs, ys), *longer[shorter:]])  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __times__(self, other: T.Any) -> T.Any:  #102 (line in Coconut source)
        return _coconut_tail_call_of(toPoly)(_convolution(*alike(self.unPoly, other.unPoly)))  #103 (line in Coconut source)


    def _powers(self) -> Powers:  #105 (line in Coconut source)
        return {i: c for i, c in enumerate(alike(self.unPoly)[0]) if not is_zero(c)}  #106 (line in Coconut source)


    def _both(self, other: T.Any) -> (_coconut.typing.Tuple[Powers, Powers]):  #108 (line in Coconut source)
        xs, ys = alike(self.unPoly, other.unPoly)  #109 (line in Coconut source)
        return (Poly(xs)._powers(), Poly(ys)._powers())  #110 (line in Coconut source)


    def __quotRem__(self, other: T.Any) -> T.Any:  #112 (line in Coconut source)
        q, r = quot_rem(*self._both(self._of(other)))  #113 (line in Coconut source)
        return (_from_powers(q), _from_powers(r))  #114 (line in Coconut source)


    def __degree__(self) -> int:  #116 (line in Coconut source)
        return max(len(self) - 1, 0)  #116 (line in Coconut source)


    def __divide__(self, other: T.Any) -> T.Any:  #118 (line in Coconut source)
        return fmap(  #118 (line in Coconut source)
            _from_powers, divided(*self._both(self._of(other))))  #119 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __gcd__(self, other: T.Any) -> T.Any:  #122 (line in Coconut source)
        common = _from_powers(common_divisor(*self._both(self._of(other))))  #123 (line in Coconut source)
        if common:  #124 (line in Coconut source)
            return _coconut_tail_call_of(common._signed)(common.unPoly[-1])  #124 (line in Coconut source)
        return common  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPoly',))  #124 (line in Coconut source)

def _convolution(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #127 (line in Coconut source)
    """The products of the coefficients whose powers have each sum."""  #128 (line in Coconut source)
    if not xs or not ys:  #129 (line in Coconut source)
        return []  #130 (line in Coconut source)
    backwards = ys[::-1]  #131 (line in Coconut source)
    top = len(ys) - 1  #132 (line in Coconut source)

    def total(k: int) -> T.Any:  #134 (line in Coconut source)
        first, last = max(k - top, 0), min(k + 1, len(xs))  #135 (line in Coconut source)
        products = (xs[first:last], backwards[top - k + first:top - k + last])  #136 (line in Coconut source)
        return sum(map((_coconut.operator.mul), *products)) if numbers else reduce(plus, map(times, *products))  #137 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"int": lambda: int, "T": lambda: T})  #134 (line in Coconut source)


    numbers = plain(xs, ys)  #139 (line in Coconut source)
    return [total(k) for k in range(len(xs) + top)]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convolution)  #127 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _from_powers(powers: Powers) -> Poly[T.Any]:  #143 (line in Coconut source)
    if not powers:  #144 (line in Coconut source)
        return _coconut_tail_call_of(Poly)(())  #145 (line in Coconut source)
    nought = (asTypeOf)(zero, next(iter(powers.values())))  #146 (line in Coconut source)
    return _coconut_tail_call_of(toPoly)((powers.get(i, nought) for i in range(max(powers) + 1)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_powers)  #143 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #150 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    VPoly = _coconut.TypeAliasType("VPoly", 'Poly[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    VPoly = _coconut_type_alias('VPoly', 'Poly[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #150 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #151 (line in Coconut source)
if TYPE_CHECKING:  #151 (line in Coconut source)
    UPoly = _coconut.TypeAliasType("UPoly", 'Poly[_coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    UPoly = _coconut_type_alias('UPoly', 'Poly[_coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #151 (line in Coconut source)



#: X :: (Eq a, Num a) => Poly v a
#: -- (compare with it to match it as Haskell's pattern does)
X: Poly[T.Any] = Poly((0, 1))  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def toPoly(cs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> Poly[_coconut_typevar_A_3]:  #159 (line in Coconut source)
    """
    toPoly :: (Eq a, Num a) => v a -> Poly v a
    -- from the coefficients, starting with the constant one; zeros at the end are dropped
    """  #163 (line in Coconut source)
    known, _ = alike([*cs,])  #164 (line in Coconut source)
    zeros = len([*_takewhile(is_zero, reversed(known)),])  #165 (line in Coconut source)
    return _coconut_tail_call_of(Poly)(tuple(known[:len(known) - zeros]))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPoly)  #159 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #169 (line in Coconut source)

def unPoly(p: Poly[_coconut_typevar_A_4]) -> _coconut.typing.Sequence[_coconut_typevar_A_4]:  #169 (line in Coconut source)
    """
    unPoly :: Poly v a -> v a
    """  #172 (line in Coconut source)
    return p.unPoly  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unPoly)  #169 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def leading(p: Poly[_coconut_typevar_A_5]) -> Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_A_5])]:  #176 (line in Coconut source)
    """
    leading :: Poly v a -> Maybe (Word, a)
    -- the highest power and its coefficient
    """  #180 (line in Coconut source)
    if p:  #181 (line in Coconut source)
        return _coconut_tail_call_of(Just)((len(p) - 1, p[-1]))  #181 (line in Coconut source)
    return nothing  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leading)  #176 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def monomial(power: int, c: _coconut_typevar_A_6) -> Poly[_coconut_typevar_A_6]:  #184 (line in Coconut source)
    """
    monomial :: (Eq a, Num a) => Word -> a -> Poly v a
    -- c * X^power
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(scale)(power, c, Poly((1,)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monomial)  #184 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #192 (line in Coconut source)

def scale(power: int, c: _coconut_typevar_A_7, p: Poly[_coconut_typevar_A_7]) -> Poly[_coconut_typevar_A_7]:  #192 (line in Coconut source)
    """
    scale :: (Eq a, Num a) => Word -> a -> Poly v a -> Poly v a
    -- p * c * X^power
    """  #196 (line in Coconut source)
    return T.cast(T.Any, toPoly)([0,] * power + [*(p * Poly._constant(c)),])  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #192 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def eval(p: Poly[_coconut_typevar_A_8], x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #200 (line in Coconut source)
    """
    eval :: Num a => Poly v a -> a -> a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(horner)(p.unPoly, x)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #200 (line in Coconut source)


def subst(p: Poly[T.Any], q: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    subst :: (Eq a, Num a) => Poly v a -> Poly w a -> Poly w a
    -- p with q in the place of X
    """  #211 (line in Coconut source)
    return reduce(lambda so_far, c: so_far * q + c, reversed(p.unPoly), q * 0)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #207 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def deriv(p: Poly[_coconut_typevar_A_9]) -> Poly[_coconut_typevar_A_9]:  #215 (line in Coconut source)
    """
    deriv :: (Eq a, Num a) => Poly v a -> Poly v a
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(toPoly)((scaled(i, c) for i, c in enumerate(p) if i))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriv)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def integral(p: Poly[T.Any]) -> Poly[T.Any]:  #222 (line in Coconut source)
    """
    integral :: (Eq a, Fractional a) => Poly v a -> Poly v a
    -- whose constant is zero. (Of ints, it has Fractions.)
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(toPoly)([0, *(over(c, i + 1) for i, c in enumerate(p))])  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def quotRemFractional(p: Poly[T.Any], q: Poly[T.Any]) -> (_coconut.typing.Tuple[Poly[T.Any], Poly[T.Any]]):  #230 (line in Coconut source)
    """
    quotRemFractional :: (Eq a, Fractional a) => Poly v a -> Poly v a -> (Poly v a, Poly v a)
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(_quotRem)(p, q)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRemFractional)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def denseToSparse(p: Poly[T.Any]) -> T.Any:  #237 (line in Coconut source)
    """
    denseToSparse :: (Eq a, Num a) => Poly v a -> Data.Poly.Sparse.Poly v a
    """  #240 (line in Coconut source)
    from prelude.Data.Poly.Sparse import toPoly as sparse  #241 (line in Coconut source)
    return _coconut_tail_call_of(sparse)(enumerate(p))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(denseToSparse)  #237 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def sparseToDense(p: T.Any) -> Poly[T.Any]:  #245 (line in Coconut source)
    """
    sparseToDense :: Num a => Data.Poly.Sparse.Poly v a -> Poly v a
    """  #248 (line in Coconut source)
    from prelude.Data.Poly.Sparse import unPoly as terms  #249 (line in Coconut source)
    return _coconut_tail_call_of(_from_powers)(dict(terms(p)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparseToDense)  #245 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "VPoly",  #254 (line in Coconut source)
    "UPoly",  #255 (line in Coconut source)
    "X",  #256 (line in Coconut source)
    "Poly",  #257 (line in Coconut source)
    "toPoly",  #258 (line in Coconut source)
    "unPoly",  #259 (line in Coconut source)
    "leading",  #260 (line in Coconut source)
    "monomial",  #261 (line in Coconut source)
    "scale",  #262 (line in Coconut source)
    "eval",  #263 (line in Coconut source)
    "subst",  #264 (line in Coconut source)
    "deriv",  #265 (line in Coconut source)
    "integral",  #266 (line in Coconut source)
    "quotRemFractional",  #267 (line in Coconut source)
    "denseToSparse",  #268 (line in Coconut source)
    "sparseToDense"]  #269 (line in Coconut source)
