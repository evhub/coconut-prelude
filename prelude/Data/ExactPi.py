#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb005b1c7

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Data/ExactPi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ExactPi (the exact-pi package): numbers that are kept exactly, as a
Rational times a power of pi, for as long as they can be.

    half_turn = 180 * Exact(1, over(1, 180))    # Exactly pi * 1
    approximateValue(half_turn)                 # 3.141592653589793

An ExactPi works with +, *, /, and **, whose results are exact if there's one,
and with exp, sin, and the rest of Floating's functions, whose results are
Approximate.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import math as _math  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
from decimal import Decimal as _Decimal  #15 (line in Coconut source)
from fractions import Fraction as _Fraction  #16 (line in Coconut source)

import prelude.base.num as _num  #18 (line in Coconut source)
from prelude.base.num import FloatingNumber  #19 (line in Coconut source)
from prelude.base.num import Rational  #19 (line in Coconut source)
from prelude.base.num import over  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)


class _coconut_union_ExactPi(_coconut.union_base, FloatingNumber):  #23 (line in Coconut source)
    """
    data ExactPi = Exact Integer Rational | Approximate (forall a. Floating a => a)
    -- Exact(z, q) is q * pi^z
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Exact], _coconut.typing.Type[Approximate]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExactPi]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Exact', 'Approximate')  #23 (line in Coconut source)

    def __repr__(self: ExactPi) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)
        return "Exactly " + _shown(self) if isExact(self) else f"Approximately {float(self)}"  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __float__(self: ExactPi) -> float:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
        return _coconut_tail_call_of(approximateValue)(self)  #34 (line in Coconut source)


    def __eq__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
        that = _coerced(other)  #37 (line in Coconut source)
        return that is not None and (areExactlyEqual(self, that) or (  #38 (line in Coconut source)
            not (isExact(self) and isExact(that) and self.power == that.power) and float(self) == float(that)))  #39 (line in Coconut source)


    def __ne__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
        return not self == other  #42 (line in Coconut source)


    def __hash__(self: ExactPi) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
        return hash(float(self))  #44 (line in Coconut source)


    def __bool__(self: ExactPi) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return not isZero(self)  #46 (line in Coconut source)


    def __lt__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return float(self) < float(asExactPi(other))  #48 (line in Coconut source)


    def __le__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
        return self < other or self == other  #50 (line in Coconut source)


    def __gt__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return float(self) > float(asExactPi(other))  #52 (line in Coconut source)


    def __ge__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return self > other or self == other  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __mul__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        that = _coerced(other)  #57 (line in Coconut source)
        if that is None:  #58 (line in Coconut source)
            return NotImplemented  #58 (line in Coconut source)
        return _coconut_tail_call_of((_times))(self, that)  #58 (line in Coconut source)


    def __rmul__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return self * other  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __add__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        that = _coerced(other)  #63 (line in Coconut source)
        if that is None:  #64 (line in Coconut source)
            return NotImplemented  #64 (line in Coconut source)
        return _coconut_tail_call_of((_plus))(self, that)  #64 (line in Coconut source)


    def __radd__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        return self + other  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __neg__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)
        return _coconut_tail_call_of((_times))(self, Exact(0, over(-1, 1)))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __sub__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        that = _coerced(other)  #71 (line in Coconut source)
        if that is None:  #72 (line in Coconut source)
            return NotImplemented  #72 (line in Coconut source)
        return _coconut_tail_call_of((_plus))(self, -that)  #72 (line in Coconut source)


    def __rsub__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return -self + other  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __truediv__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
        that = _coerced(other)  #77 (line in Coconut source)
        if that is None:  #78 (line in Coconut source)
            return NotImplemented  #78 (line in Coconut source)
        return _coconut_tail_call_of((_times))(self, _inverse(that))  #78 (line in Coconut source)


    def __rtruediv__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return _inverse(self) * other  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __pow__(self: ExactPi, n: T.Any) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, n)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __rpow__(self: ExactPi, x: T.Any) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
        return _coconut_tail_call_of(_power)(asExactPi(x), self)  #84 (line in Coconut source)


    def __abs__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return -self if float(self) < 0 else self  #86 (line in Coconut source)


    def __signum__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        found = _num.signum(float(self))  #89 (line in Coconut source)
        return Exact(0, _Fraction(found)) if isExact(self) else Approximate(found)  #90 (line in Coconut source)


    def __mappend__(self: ExactPi, other: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
        return self * other  #92 (line in Coconut source)


    @staticmethod  #94 (line in Coconut source)
    def __mempty__() -> ExactPi:  #95 (line in Coconut source)
        return Exact(0, over(1, 1))  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __exp__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
        if isExactZero(self):  #97 (line in Coconut source)
            return _one  #97 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.exp, self)  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __log__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)
        if isExactOne(self):  #99 (line in Coconut source)
            return Exact(0, over(0, 1))  #99 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.log, self)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __sqrt__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.sqrt, self)  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __sin__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.sin, self)  #103 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __cos__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.cos, self)  #105 (line in Coconut source)


    @_coconut_tco  #107 (line in Coconut source)
    def __tan__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.tan, self)  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __asin__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.asin, self)  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __acos__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.acos, self)  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __atan__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.atan, self)  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __sinh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.sinh, self)  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __cosh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.cosh, self)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __tanh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.tanh, self)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __asinh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.asinh, self)  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __acosh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.acosh, self)  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __atanh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.atanh, self)  #125 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ExactPi'))(_coconut_union_ExactPi)  #23 (line in Coconut source)
class Exact(_coconut_union_ExactPi, _coconut.typing.NamedTuple("Exact", [("power", 'int'), ("coefficient", 'Rational')]), _coconut.union_variant, FloatingNumber):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('power', 'coefficient')  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        power: int  #28 (line in Coconut source)
        coefficient: Rational  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (power, coefficient,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('power', 'coefficient'))  #28 (line in Coconut source)
class Approximate(_coconut_union_ExactPi, _coconut.typing.NamedTuple("Approximate", [("value", 'float')]), _coconut.union_variant, FloatingNumber):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('value',)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        value: float  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #29 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    ExactPi = Exact | Approximate  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_ExactPi.__union_variants__ = (Exact, Approximate)  #23 (line in Coconut source)
    _coconut_union_ExactPi.__union__ = _coconut_union_ExactPi  #23 (line in Coconut source)
    ExactPi = _coconut_union_ExactPi  #23 (line in Coconut source)

_one: ExactPi = Exact(0, over(1, 1))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


def _approximately(func: T.Any, x: ExactPi) -> ExactPi:  #131 (line in Coconut source)
    return Approximate(func(approximateValue(x)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_approximately)  #131 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    def _shown(x: ExactPi) -> str:  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(x)  #134 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 0:  #136 (line in Coconut source)
            _coconut_case_q_0 = x.coefficient  #136 (line in Coconut source)
            return str(_coconut_case_q_0)  #136 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 1:  #137 (line in Coconut source)
            _coconut_case_q_1 = x.coefficient  #137 (line in Coconut source)
            return f"pi * {_coconut_case_q_1}"  #137 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #138 (line in Coconut source)
            z = x.power  #138 (line in Coconut source)
            _coconut_case_q_2 = x.coefficient  #138 (line in Coconut source)
            return f"pi^{z} * {_coconut_case_q_2}"  #138 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #139 (line in Coconut source)
            _coconut_case_x_0 = x.value  #139 (line in Coconut source)
            return str(_coconut_case_x_0)  #139 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'str'})  #134 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Exact):  #136 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Exact, 'Exact', 2)  #136 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == 0):  #136 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_1[1]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                q = _coconut_match_set_name_q  #136 (line in Coconut source)

                return str(q)  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if not TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Exact)) if _coconut_match_args_len == 1 else False  #137 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #137 (line in Coconut source)
                if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Exact):  #137 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Exact, 'Exact', 2)  #137 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == 1):  #137 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_3[1]  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    q = _coconut_match_set_name_q  #137 (line in Coconut source)

                    return f"pi * {q}"  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Exact):  #138 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Exact, 'Exact', 2)  #138 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_5[0]  #138 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_5[1]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    z = _coconut_match_set_name_z  #138 (line in Coconut source)
                    q = _coconut_match_set_name_q  #138 (line in Coconut source)

                    return f"pi^{z} * {q}"  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Approximate):  #139 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Approximate, 'Approximate', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)

                return str(x)  #139 (line in Coconut source)



        if _coconut_match_check_0 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown:', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




if TYPE_CHECKING:  #142 (line in Coconut source)
    def asExactPi(x: _coconut.typing.Union[ExactPi, int, float, _Fraction, _Decimal]) -> ExactPi:  #142 (line in Coconut source)
        """
    The number that x is written as: asExactPi(0.1) is exactly 1/10, as
    0.1 :: ExactPi is in Haskell.
    """  #142 (line in Coconut source)

        if _coconut.bool():  #148 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #148 (line in Coconut source)
            return _coconut_case_x_1  #148 (line in Coconut source)
        if _coconut.isinstance(x, float):  #149 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #149 (line in Coconut source)
            if not _math.isfinite(_coconut_case_x_2):  #149 (line in Coconut source)
                return Approximate(_coconut_case_x_2)  #149 (line in Coconut source)
        if _coconut.isinstance(x, float):  #150 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #150 (line in Coconut source)
            return Exact(0, _Fraction(repr(_coconut_case_x_3)))  #150 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #151 (line in Coconut source)
        return Exact(0, _Fraction(_coconut_case_x_4))  #151 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[ExactPi, int, float, _Fraction, _Decimal]', "return": 'ExactPi'})  #142 (line in Coconut source)
    def asExactPi(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    The number that x is written as: asExactPi(0.1) is exactly 1/10, as
    0.1 :: ExactPi is in Haskell.
    """  #142 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, (Exact, Approximate)):  #148 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return x  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, float):  #149 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)
                if not _math.isfinite(x):  #149 (line in Coconut source)

                    return Approximate(x)  #149 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_1 = False  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, float):  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)

                return Exact(0, _Fraction(repr(x)))  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)

                return Exact(0, _Fraction(x))  #151 (line in Coconut source)



        if _coconut_match_check_1 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asExactPi:', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




@_coconut_tco  #154 (line in Coconut source)
def _coerced(x: T.Any) -> _coconut.typing.Optional[ExactPi]:  #154 (line in Coconut source)
    if (isinstance)(x, (Exact, Approximate, int, float, _Fraction)):  #155 (line in Coconut source)
        return _coconut_tail_call_of(asExactPi)(x)  #155 (line in Coconut source)
    return None  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coerced)  #154 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    def _times(x: ExactPi, y: ExactPi) -> ExactPi:  #158 (line in Coconut source)

        if _coconut.isinstance(x, Exact) and _coconut.isinstance(y, Exact):  #160 (line in Coconut source)
            z = x.power  #160 (line in Coconut source)
            p = x.coefficient  #160 (line in Coconut source)
            w = y.power  #160 (line in Coconut source)
            q = y.coefficient  #160 (line in Coconut source)
            return Exact(z + w, p * q)  #160 (line in Coconut source)
        if isExactZero(x) or isExactZero(y):  #161 (line in Coconut source)
            return Exact(0, over(0, 1))  #161 (line in Coconut source)
        _coconut_case_x_5 = _coconut_case_y_0 = _coconut_sentinel  #162 (line in Coconut source)
        return Approximate(approximateValue(_coconut_case_x_5) * approximateValue(_coconut_case_y_0))  #162 (line in Coconut source)


else:  #158 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'ExactPi', "y": 'ExactPi', "return": 'ExactPi'})  #158 (line in Coconut source)
    def _times(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 2:  #160 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #160 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, Exact)) and (_coconut.isinstance(_coconut_match_temp_13, Exact)):  #160 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Exact, 'Exact', 2)  #160 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Exact, 'Exact', 2)  #160 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #160 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_14[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_14[1]  #160 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_15[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_15[1]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                z = _coconut_match_set_name_z  #160 (line in Coconut source)
                p = _coconut_match_set_name_p  #160 (line in Coconut source)
                w = _coconut_match_set_name_w  #160 (line in Coconut source)
                q = _coconut_match_set_name_q  #160 (line in Coconut source)

                return Exact(z + w, p * q)  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #161 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_17  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                y = _coconut_match_set_name_y  #161 (line in Coconut source)
                if isExactZero(x) or isExactZero(y):  #161 (line in Coconut source)

                    return Exact(0, over(0, 1))  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_2 = False  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #162 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_19  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                y = _coconut_match_set_name_y  #162 (line in Coconut source)

                return Approximate(approximateValue(x) * approximateValue(y))  #162 (line in Coconut source)



        if _coconut_match_check_2 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _times:', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




if TYPE_CHECKING:  #165 (line in Coconut source)
    def _plus(x: ExactPi, y: ExactPi) -> ExactPi:  #165 (line in Coconut source)

        if _coconut.isinstance(x, Exact) and _coconut.isinstance(y, Exact) and _coconut.bool():  #167 (line in Coconut source)
            z = x.power  #167 (line in Coconut source)
            _coconut_case_p_0 = x.coefficient  #167 (line in Coconut source)
            _coconut_case_q_3 = y.coefficient  #167 (line in Coconut source)
            return Exact(z, _coconut_case_p_0 + _coconut_case_q_3)  #167 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #168 (line in Coconut source)
            _coconut_case_p_1 = x.coefficient  #168 (line in Coconut source)
            _coconut_case_x_6 = x  #168 (line in Coconut source)
            if not _coconut_case_p_1:  #168 (line in Coconut source)
                return y  #168 (line in Coconut source)
        if _coconut.isinstance(y, Exact):  #169 (line in Coconut source)
            _coconut_case_q_4 = y.coefficient  #169 (line in Coconut source)
            if not _coconut_case_q_4:  #169 (line in Coconut source)
                return x  #169 (line in Coconut source)
        return Approximate(approximateValue(x) + approximateValue(y))  #170 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'ExactPi', "y": 'ExactPi', "return": 'ExactPi'})  #165 (line in Coconut source)
    def _plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if _coconut_match_args_len == 2:  #167 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #167 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Exact)) and (_coconut.isinstance(_coconut_match_temp_21, Exact)):  #167 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Exact, 'Exact', 2)  #167 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Exact, 'Exact', 2)  #167 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #167 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_22[0]  #167 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_22[1]  #167 (line in Coconut source)
                        z = _coconut_match_set_name_z  #167 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_23[1]  #167 (line in Coconut source)
                        if _coconut_match_temp_23[0] == z:  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                z = _coconut_match_set_name_z  #167 (line in Coconut source)
                p = _coconut_match_set_name_p  #167 (line in Coconut source)
                q = _coconut_match_set_name_q  #167 (line in Coconut source)

                return Exact(z, p + q)  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Exact):  #168 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #168 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Exact, 'Exact', 2)  #168 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_25  #168 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_26[1]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)
                p = _coconut_match_set_name_p  #168 (line in Coconut source)
                y = _coconut_match_set_name_y  #168 (line in Coconut source)
                if not p:  #168 (line in Coconut source)

                    return y  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_3 = False  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Exact):  #169 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Exact, 'Exact', 2)  #169 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_28[1]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)
                q = _coconut_match_set_name_q  #169 (line in Coconut source)
                if not q:  #169 (line in Coconut source)

                    return x  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_3 = False  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #170 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #170 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #170 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_30  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_3 = True  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                x = _coconut_match_set_name_x  #170 (line in Coconut source)
                y = _coconut_match_set_name_y  #170 (line in Coconut source)

                return Approximate(approximateValue(x) + approximateValue(y))  #170 (line in Coconut source)



        if _coconut_match_check_3 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plus:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




if TYPE_CHECKING:  #173 (line in Coconut source)
    def _inverse(x: ExactPi) -> ExactPi:  #173 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #173 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #173 (line in Coconut source)
                pass  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                _coconut.match_must_be_total(x)  #173 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #175 (line in Coconut source)
            z = x.power  #175 (line in Coconut source)
            q = x.coefficient  #175 (line in Coconut source)
            return Exact(-z, 1 / q)  #175 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #176 (line in Coconut source)
            _coconut_case_x_7 = x.value  #176 (line in Coconut source)
            return Approximate(1 / _coconut_case_x_7)  #176 (line in Coconut source)


        raise _coconut.NotImplementedError  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'ExactPi'})  #173 (line in Coconut source)
    def _inverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        if not _coconut_match_check_4:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Exact):  #175 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Exact, 'Exact', 2)  #175 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_32[0]  #175 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_32[1]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_4 = True  #175 (line in Coconut source)
            if _coconut_match_check_4:  #175 (line in Coconut source)
                z = _coconut_match_set_name_z  #175 (line in Coconut source)
                q = _coconut_match_set_name_q  #175 (line in Coconut source)

                return Exact(-z, 1 / q)  #175 (line in Coconut source)

        if not _coconut_match_check_4:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Approximate):  #176 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, Approximate, 'Approximate', 1)  #176 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_4 = True  #176 (line in Coconut source)
            if _coconut_match_check_4:  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)

                return Approximate(1 / x)  #176 (line in Coconut source)



        if _coconut_match_check_4 is False:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inverse:', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)




if TYPE_CHECKING:  #179 (line in Coconut source)
    def _power(x: ExactPi, n: T.Any) -> ExactPi:  #179 (line in Coconut source)

        _coconut_case_item_0 = n  #181 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and _coconut.bool():  #181 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #181 (line in Coconut source)
            z = x.power  #181 (line in Coconut source)
            q = x.coefficient  #181 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_0  #181 (line in Coconut source)
            return Exact(z * _coconut_case_n_0, _Fraction(q**_coconut_case_n_0))  #181 (line in Coconut source)
        return Approximate(float(x)**float(n))  #182 (line in Coconut source)


else:  #179 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'ExactPi', "n": 'T.Any', "return": 'ExactPi'})  #179 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_5:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Exact):  #181 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_35, Exact, 'Exact', 2)  #181 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_37[0]  #181 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_37[1]  #181 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_36, int):  #181 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_36  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_5 = True  #181 (line in Coconut source)
            if _coconut_match_check_5:  #181 (line in Coconut source)
                z = _coconut_match_set_name_z  #181 (line in Coconut source)
                q = _coconut_match_set_name_q  #181 (line in Coconut source)
                n = _coconut_match_set_name_n  #181 (line in Coconut source)

                return Exact(z * n, _Fraction(q**n))  #181 (line in Coconut source)

        if not _coconut_match_check_5:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #182 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_39  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_5 = True  #182 (line in Coconut source)
            if _coconut_match_check_5:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                n = _coconut_match_set_name_n  #182 (line in Coconut source)

                return Approximate(float(x)**float(n))  #182 (line in Coconut source)



        if _coconut_match_check_5 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power:', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




if TYPE_CHECKING:  #185 (line in Coconut source)
    def approximateValue(x: ExactPi) -> float:  #185 (line in Coconut source)
        """
    approximateValue :: Floating a => ExactPi -> a
    """  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(x)  #185 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 0:  #190 (line in Coconut source)
            _coconut_case_q_5 = x.coefficient  #190 (line in Coconut source)
            return float(_coconut_case_q_5)  #190 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #191 (line in Coconut source)
            z = x.power  #191 (line in Coconut source)
            _coconut_case_q_6 = x.coefficient  #191 (line in Coconut source)
            return _math.pi**z * float(_coconut_case_q_6)  #191 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #192 (line in Coconut source)
            _coconut_case_x_8 = x.value  #192 (line in Coconut source)
            return _coconut_case_x_8  #192 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'float'})  #185 (line in Coconut source)
    def approximateValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    approximateValue :: Floating a => ExactPi -> a
    """  #185 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_6:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Exact):  #190 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Exact, 'Exact', 2)  #190 (line in Coconut source)
                    if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_41[0] == 0):  #190 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_41[1]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_6 = True  #190 (line in Coconut source)
            if _coconut_match_check_6:  #190 (line in Coconut source)
                q = _coconut_match_set_name_q  #190 (line in Coconut source)

                return float(q)  #190 (line in Coconut source)

        if not _coconut_match_check_6:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Exact):  #191 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Exact, 'Exact', 2)  #191 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_43[0]  #191 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_43[1]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_6 = True  #191 (line in Coconut source)
            if _coconut_match_check_6:  #191 (line in Coconut source)
                z = _coconut_match_set_name_z  #191 (line in Coconut source)
                q = _coconut_match_set_name_q  #191 (line in Coconut source)

                return _math.pi**z * float(q)  #191 (line in Coconut source)

        if not _coconut_match_check_6:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Approximate):  #192 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, Approximate, 'Approximate', 1)  #192 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_6 = True  #192 (line in Coconut source)
            if _coconut_match_check_6:  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)

                return x  #192 (line in Coconut source)



        if _coconut_match_check_6 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def approximateValue:', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




if TYPE_CHECKING:  #195 (line in Coconut source)
    def isZero(x: ExactPi) -> bool:  #195 (line in Coconut source)
        """
    isZero :: ExactPi -> Bool
    -- also if it's only approximately 0
    """  #195 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #195 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(x)  #195 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #201 (line in Coconut source)
            q = x.coefficient  #201 (line in Coconut source)
            return q == 0  #201 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #202 (line in Coconut source)
            _coconut_case_x_9 = x.value  #202 (line in Coconut source)
            return _coconut_case_x_9 == 0  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'bool'})  #195 (line in Coconut source)
    def isZero(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    isZero :: ExactPi -> Bool
    -- also if it's only approximately 0
    """  #195 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_7:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Exact):  #201 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, Exact, 'Exact', 2)  #201 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_47[1]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_7 = True  #201 (line in Coconut source)
            if _coconut_match_check_7:  #201 (line in Coconut source)
                q = _coconut_match_set_name_q  #201 (line in Coconut source)

                return q == 0  #201 (line in Coconut source)

        if not _coconut_match_check_7:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Approximate):  #202 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_48, Approximate, 'Approximate', 1)  #202 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_49[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_7 = True  #202 (line in Coconut source)
            if _coconut_match_check_7:  #202 (line in Coconut source)
                x = _coconut_match_set_name_x  #202 (line in Coconut source)

                return x == 0  #202 (line in Coconut source)



        if _coconut_match_check_7 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isZero:', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




def isExact(x: ExactPi) -> T.TypeGuard[Exact]:  #205 (line in Coconut source)
    """
    isExact :: ExactPi -> Bool
    """  #208 (line in Coconut source)
    return (isinstance)(x, Exact)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExact)  #205 (line in Coconut source)


def isExactZero(x: ExactPi) -> bool:  #212 (line in Coconut source)
    """
    isExactZero :: ExactPi -> Bool
    """  #215 (line in Coconut source)
    return isExact(x) and x.coefficient == 0  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactZero)  #212 (line in Coconut source)


def isExactOne(x: ExactPi) -> bool:  #219 (line in Coconut source)
    """
    isExactOne :: ExactPi -> Bool
    """  #222 (line in Coconut source)
    return isExact(x) and x.power == 0 and x.coefficient == 1  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactOne)  #219 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    def areExactlyEqual(x: ExactPi, y: ExactPi) -> bool:  #226 (line in Coconut source)
        """
    areExactlyEqual :: ExactPi -> ExactPi -> Bool
    -- approximate values never are
    """  #226 (line in Coconut source)

        if _coconut.isinstance(x, Exact) and _coconut.isinstance(y, Exact):  #232 (line in Coconut source)
            z = x.power  #232 (line in Coconut source)
            p = x.coefficient  #232 (line in Coconut source)
            w = y.power  #232 (line in Coconut source)
            q = y.coefficient  #232 (line in Coconut source)
            return p == q and (z == w or p == 0)  #232 (line in Coconut source)
        return False  #233 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'ExactPi', "y": 'ExactPi', "return": 'bool'})  #226 (line in Coconut source)
    def areExactlyEqual(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    areExactlyEqual :: ExactPi -> ExactPi -> Bool
    -- approximate values never are
    """  #226 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        if not _coconut_match_check_8:  #232 (line in Coconut source)
            if _coconut_match_args_len == 2:  #232 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #232 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_50, Exact)) and (_coconut.isinstance(_coconut_match_temp_51, Exact)):  #232 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_50, Exact, 'Exact', 2)  #232 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, Exact, 'Exact', 2)  #232 (line in Coconut source)
                    if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #232 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_52[0]  #232 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_52[1]  #232 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_53[0]  #232 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_53[1]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_8 = True  #232 (line in Coconut source)
            if _coconut_match_check_8:  #232 (line in Coconut source)
                z = _coconut_match_set_name_z  #232 (line in Coconut source)
                p = _coconut_match_set_name_p  #232 (line in Coconut source)
                w = _coconut_match_set_name_w  #232 (line in Coconut source)
                q = _coconut_match_set_name_q  #232 (line in Coconut source)

                return p == q and (z == w or p == 0)  #232 (line in Coconut source)

        if not _coconut_match_check_8:  #233 (line in Coconut source)
            if _coconut_match_args_len == 2:  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_8 = True  #233 (line in Coconut source)
            if _coconut_match_check_8:  #233 (line in Coconut source)

                return False  #233 (line in Coconut source)



        if _coconut_match_check_8 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def areExactlyEqual:', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




def isExactInteger(x: ExactPi) -> bool:  #236 (line in Coconut source)
    """
    isExactInteger :: ExactPi -> Bool
    """  #239 (line in Coconut source)
    return isExactRational(x) and x.coefficient.denominator == 1  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactInteger)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def toExactInteger(x: ExactPi) -> Maybe[int]:  #243 (line in Coconut source)
    """
    toExactInteger :: ExactPi -> Maybe Integer
    """  #246 (line in Coconut source)
    if isExactRational(x) and x.coefficient.denominator == 1:  #247 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x.coefficient.numerator)  #247 (line in Coconut source)
    return nothing  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExactInteger)  #243 (line in Coconut source)


def isExactRational(x: ExactPi) -> T.TypeGuard[Exact]:  #250 (line in Coconut source)
    """
    isExactRational :: ExactPi -> Bool
    """  #253 (line in Coconut source)
    return isExact(x) and x.power == 0  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactRational)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def toExactRational(x: ExactPi) -> Maybe[Rational]:  #257 (line in Coconut source)
    """
    toExactRational :: ExactPi -> Maybe Rational
    """  #260 (line in Coconut source)
    if isExactRational(x):  #261 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x.coefficient)  #261 (line in Coconut source)
    return nothing  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExactRational)  #257 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    def rationalApproximations(x: ExactPi) -> _coconut.typing.Iterable[Rational]:  #264 (line in Coconut source)
        """
    rationalApproximations :: ExactPi -> [Rational]
    -- closer and closer rationals: at least 2 more digits are right each time, in an
    --  infinite iterator (if it's exactly a rational, that's the only one)
    """  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(x, Approximate) or _coconut.isinstance(x, Exact):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(x)  #264 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #271 (line in Coconut source)
            _coconut_case_x_10 = x.value  #271 (line in Coconut source)
            return [_Fraction(_coconut_case_x_10),]  #271 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #272 (line in Coconut source)
            _coconut_case_q_7 = x.coefficient  #272 (line in Coconut source)
            if not _coconut_case_q_7:  #272 (line in Coconut source)
                return [_coconut_case_q_7,]  #272 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 0:  #273 (line in Coconut source)
            _coconut_case_q_8 = _coconut_sentinel  #273 (line in Coconut source)
            return [_coconut_case_q_8,]  #273 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #274 (line in Coconut source)
            _coconut_case_q_9 = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_case_z_0 = x.power  #274 (line in Coconut source)
            if _coconut_case_z_0 % 2 == 0:  #274 (line in Coconut source)
                return (_coconut_case_q_9 * _Fraction(10005)**(_coconut_case_z_0 // 2) * c**_coconut_case_z_0 for c in _chudnovsky())  #274 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #275 (line in Coconut source)
            _coconut_case_q_10 = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_case_z_1 = x.power  #275 (line in Coconut source)
            return (_coconut_case_q_10 * _Fraction(10005)**(_coconut_case_z_1 // 2) * c**_coconut_case_z_1 * r for c, r in zip(_chudnovsky(), _roots()))  #275 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": '_coconut.typing.Iterable[Rational]'})  #264 (line in Coconut source)
    def rationalApproximations(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
        """
    rationalApproximations :: ExactPi -> [Rational]
    -- closer and closer rationals: at least 2 more digits are right each time, in an
    --  infinite iterator (if it's exactly a rational, that's the only one)
    """  #264 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_9:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Approximate):  #271 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, Approximate, 'Approximate', 1)  #271 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_9 = True  #271 (line in Coconut source)
            if _coconut_match_check_9:  #271 (line in Coconut source)
                x = _coconut_match_set_name_x  #271 (line in Coconut source)

                return [_Fraction(x),]  #271 (line in Coconut source)

        if not _coconut_match_check_9:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Exact):  #272 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, Exact, 'Exact', 2)  #272 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_57[1]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_9 = True  #272 (line in Coconut source)
            if _coconut_match_check_9:  #272 (line in Coconut source)
                q = _coconut_match_set_name_q  #272 (line in Coconut source)
                if not q:  #272 (line in Coconut source)

                    return [q,]  #272 (line in Coconut source)
                else:  #272 (line in Coconut source)
                    _coconut_match_check_9 = False  #272 (line in Coconut source)

        if not _coconut_match_check_9:  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Exact):  #273 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, Exact, 'Exact', 2)  #273 (line in Coconut source)
                    if (_coconut_match_temp_59 is not None) and (_coconut_match_temp_59[0] == 0):  #273 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_59[1]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_9 = True  #273 (line in Coconut source)
            if _coconut_match_check_9:  #273 (line in Coconut source)
                q = _coconut_match_set_name_q  #273 (line in Coconut source)

                return [q,]  #273 (line in Coconut source)

        if not _coconut_match_check_9:  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Exact):  #274 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Exact, 'Exact', 2)  #274 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_61[0]  #274 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_61[1]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_9 = True  #274 (line in Coconut source)
            if _coconut_match_check_9:  #274 (line in Coconut source)
                z = _coconut_match_set_name_z  #274 (line in Coconut source)
                q = _coconut_match_set_name_q  #274 (line in Coconut source)
                if z % 2 == 0:  #274 (line in Coconut source)

                    return (q * _Fraction(10005)**(z // 2) * c**z for c in _chudnovsky())  #274 (line in Coconut source)
                else:  #274 (line in Coconut source)
                    _coconut_match_check_9 = False  #274 (line in Coconut source)

        if not _coconut_match_check_9:  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Exact):  #275 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Exact, 'Exact', 2)  #275 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_63[0]  #275 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_63[1]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_9 = True  #275 (line in Coconut source)
            if _coconut_match_check_9:  #275 (line in Coconut source)
                z = _coconut_match_set_name_z  #275 (line in Coconut source)
                q = _coconut_match_set_name_q  #275 (line in Coconut source)

                return (q * _Fraction(10005)**(z // 2) * c**z * r for c, r in zip(_chudnovsky(), _roots()))  #275 (line in Coconut source)



        if _coconut_match_check_9 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rationalApproximations:', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




def _chudnovsky() -> _coconut.typing.Iterable[Rational]:  #278 (line in Coconut source)
    """The Chudnovsky brothers' series, for pi over the square root of 10005."""  #279 (line in Coconut source)

    def step(state):  #281 (line in Coconut source)
        n, k, m, ell, x = state  #282 (line in Coconut source)
        return (n + 1, k + 12, m * over(k**3 - 16 * k, (n + 1)**3), ell + 545140134, x * -262537412640768000)  #283 (line in Coconut source)


    terms = (m * over(ell, x) for _, _, m, ell, x in (iterate)(step, (0, 6, over(1, 1), 13591409, 1)))  #285 (line in Coconut source)
    return (426880 / s for s in scan((_coconut.operator.add), terms))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chudnovsky)  #278 (line in Coconut source)


def _roots() -> _coconut.typing.Iterable[Rational]:  #289 (line in Coconut source)
    """The square root of 10005, from its continued fraction."""  #290 (line in Coconut source)

    def step(state):  #292 (line in Coconut source)
        (p, q), (p2, q2), a = state  #293 (line in Coconut source)
        return ((p2, q2), (p + a * p2, q + a * q2), 240 - a)  #294 (line in Coconut source)


    found = (over(p, q) for _, (p, q), _ in (iterate)(step, ((1, 0), (100, 1), 40)))  #296 (line in Coconut source)
    return _coconut_iter_getitem(found, _coconut.slice(None, None, 4))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_roots)  #289 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def getRationalLimit(same: _coconut.typing.Callable[[float, float], bool], xs: _coconut.typing.Iterable[Rational]) -> float:  #300 (line in Coconut source)
    """
    getRationalLimit :: Fractional a => (a -> a -> Bool) -> [Rational] -> a
    -- the first that's the same as the one before it
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_limit)(same, map(float, xs))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRationalLimit)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _limit(same: T.Any, xs: T.Any) -> float:  #308 (line in Coconut source)
    _coconut_case_match_to_0 = xs  #309 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #310 (line in Coconut source)
    if TYPE_CHECKING:  #310 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #310 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #310 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #310 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #310 (line in Coconut source)
        x = _coconut_sentinel  #310 (line in Coconut source)
        y = _coconut_sentinel  #310 (line in Coconut source)
        rest = _coconut_sentinel  #310 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #310 (line in Coconut source)
        _coconut_match_temp_64 = _coconut.iter(_coconut_case_match_to_0)  #310 (line in Coconut source)
        _coconut_match_temp_65 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_64, _coconut.slice(None, 2)))  #310 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_65) == 2:  #310 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_65[0]  #310 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_65[1]  #310 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_64  #310 (line in Coconut source)
            _coconut_case_match_check_0 = True  #310 (line in Coconut source)
    if _coconut_case_match_check_0:  #310 (line in Coconut source)
        x = _coconut_match_set_name_x  #310 (line in Coconut source)
        y = _coconut_match_set_name_y  #310 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #310 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #310 (line in Coconut source)
        if same(x, y):  #311 (line in Coconut source)
            return y  #311 (line in Coconut source)
        return _coconut_tail_call_of(_limit)(same, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y,)), _coconut_eager_thunk(lambda: rest)))))  #311 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #312 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #312 (line in Coconut source)
            x = _coconut_sentinel  #312 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #312 (line in Coconut source)
            _coconut_match_temp_66 = _coconut.iter(_coconut_case_match_to_0)  #312 (line in Coconut source)
            _coconut_match_temp_67 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_66, _coconut.slice(None, 1)))  #312 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_67) == 1:  #312 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67[0]  #312 (line in Coconut source)
                _coconut_case_match_check_0 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_0:  #312 (line in Coconut source)
            x = _coconut_match_set_name_x  #312 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #312 (line in Coconut source)
            return x  #313 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #314 (line in Coconut source)
        raise ValueError("did not converge")  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #308 (line in Coconut source)


__all__ = [  #318 (line in Coconut source)
    "ExactPi",  #319 (line in Coconut source)
    "Exact",  #320 (line in Coconut source)
    "Approximate",  #321 (line in Coconut source)
    "asExactPi",  #322 (line in Coconut source)
    "approximateValue",  #323 (line in Coconut source)
    "isZero",  #324 (line in Coconut source)
    "isExact",  #325 (line in Coconut source)
    "isExactZero",  #326 (line in Coconut source)
    "isExactOne",  #327 (line in Coconut source)
    "areExactlyEqual",  #328 (line in Coconut source)
    "isExactInteger",  #329 (line in Coconut source)
    "toExactInteger",  #330 (line in Coconut source)
    "isExactRational",  #331 (line in Coconut source)
    "toExactRational",  #332 (line in Coconut source)
    "rationalApproximations",  #333 (line in Coconut source)
    "getRationalLimit"]  #334 (line in Coconut source)
