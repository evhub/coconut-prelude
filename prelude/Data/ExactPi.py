#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x726a5bef

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import math as _math  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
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
        return ("Exactly " + _shown(self)  #33 (line in Coconut source)
            if isExact(self)  #34 (line in Coconut source)
            else f"Approximately {float(self)}")  #35 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __float__(self: ExactPi) -> float:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)
        return _coconut_tail_call_of(approximateValue)(self)  #38 (line in Coconut source)


    def __eq__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
        that = _coerced(other)  #41 (line in Coconut source)
        return that is not None and (areExactlyEqual(self, that) or (  #42 (line in Coconut source)
            not (isExact(self) and isExact(that) and self.power == that.power)  #43 (line in Coconut source)
            and float(self) == float(that)))  #44 (line in Coconut source)


    def __ne__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
        return not self == other  #47 (line in Coconut source)


    def __hash__(self: ExactPi) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)
        return hash(float(self))  #49 (line in Coconut source)


    def __bool__(self: ExactPi) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return not isZero(self)  #51 (line in Coconut source)


    def __lt__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return float(self) < float(asExactPi(other))  #53 (line in Coconut source)


    def __le__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return self < other or self == other  #55 (line in Coconut source)


    def __gt__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
        return float(self) > float(asExactPi(other))  #57 (line in Coconut source)


    def __ge__(self: ExactPi, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return self > other or self == other  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __mul__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        that = _coerced(other)  #62 (line in Coconut source)
        if that is None:  #63 (line in Coconut source)
            return NotImplemented  #63 (line in Coconut source)
        return _coconut_tail_call_of((_times))(self, that)  #63 (line in Coconut source)


    def __rmul__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return self * other  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __add__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        that = _coerced(other)  #68 (line in Coconut source)
        if that is None:  #69 (line in Coconut source)
            return NotImplemented  #69 (line in Coconut source)
        return _coconut_tail_call_of((_plus))(self, that)  #69 (line in Coconut source)


    def __radd__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return self + other  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __neg__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call_of((_times))(self, Exact(0, over(-1, 1)))  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __sub__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        that = _coerced(other)  #76 (line in Coconut source)
        if that is None:  #77 (line in Coconut source)
            return NotImplemented  #77 (line in Coconut source)
        return _coconut_tail_call_of((_plus))(self, -that)  #77 (line in Coconut source)


    def __rsub__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        return -self + other  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __truediv__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
        that = _coerced(other)  #82 (line in Coconut source)
        if that is None:  #83 (line in Coconut source)
            return NotImplemented  #83 (line in Coconut source)
        return _coconut_tail_call_of((_times))(self, _inverse(that))  #83 (line in Coconut source)


    def __rtruediv__(self: ExactPi, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
        return _inverse(self) * other  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __pow__(self: ExactPi, n: T.Any) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, n)  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __rpow__(self: ExactPi, x: T.Any) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return _coconut_tail_call_of(_power)(asExactPi(x), self)  #89 (line in Coconut source)


    def __abs__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
        return -self if float(self) < 0 else self  #91 (line in Coconut source)


    def __signum__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
        found = _num.signum(float(self))  #94 (line in Coconut source)
        return Exact(0, _Fraction(found)) if isExact(self) else Approximate(found)  #95 (line in Coconut source)


    def __mappend__(self: ExactPi, other: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
        return self * other  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    def __mempty__() -> ExactPi:  #100 (line in Coconut source)
        return Exact(0, over(1, 1))  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __exp__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #102 (line in Coconut source)
        if isExactZero(self):  #103 (line in Coconut source)
            return _one  #103 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.exp, self)  #103 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __log__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
        if isExactOne(self):  #107 (line in Coconut source)
            return Exact(0, over(0, 1))  #107 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.log, self)  #107 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __sqrt__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.sqrt, self)  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __sin__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.sin, self)  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __cos__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.cos, self)  #114 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def __tan__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.tan, self)  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __asin__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.asin, self)  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __acos__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.acos, self)  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __atan__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.atan, self)  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __sinh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.sinh, self)  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __cosh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.cosh, self)  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __tanh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.tanh, self)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __asinh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.asinh, self)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __acosh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.acosh, self)  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __atanh__(self: ExactPi) -> ExactPi:  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
        return _coconut_tail_call_of(_approximately)(_num.atanh, self)  #134 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExactPi = _coconut.class_named(_coconut_py_str('ExactPi'))(_coconut_union_ExactPi)  #23 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Exact(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Exact", [("power", 'int'), ("coefficient", 'Rational')])):  #28 (line in Coconut source)
        pass  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_data_fields_Exact = _coconut.NamedTuple("Exact", [("power", 'int'), ("coefficient", 'Rational')])  #28 (line in Coconut source)
class Exact(_coconut_union_ExactPi, _coconut_data_fields_Exact, _coconut.union_variant, FloatingNumber):  #28 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #28 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #28 (line in Coconut source)
        __iter_getitem__ = None  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('power', 'coefficient'))  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Approximate(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Approximate", [("value", 'float')])):  #29 (line in Coconut source)
        pass  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_data_fields_Approximate = _coconut.NamedTuple("Approximate", [("value", 'float')])  #29 (line in Coconut source)
class Approximate(_coconut_union_ExactPi, _coconut_data_fields_Approximate, _coconut.union_variant, FloatingNumber):  #29 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #29 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    ExactPi: _coconut.typing.TypeAlias = Exact | Approximate  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_ExactPi.__union_variants__ = (Exact, Approximate)  #23 (line in Coconut source)
    _coconut_union_ExactPi.__union__ = _coconut_union_ExactPi  #23 (line in Coconut source)
    ExactPi = _coconut_union_ExactPi  #23 (line in Coconut source)

_one: ExactPi = Exact(0, over(1, 1))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)


def _approximately(func: T.Any, x: ExactPi) -> ExactPi:  #140 (line in Coconut source)
    return Approximate(  #140 (line in Coconut source)
        func(approximateValue(x)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_approximately)  #140 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    def _shown(x: ExactPi) -> str:  #145 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #145 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #145 (line in Coconut source)
                pass  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                _coconut.match_must_be_total(x)  #145 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 0:  #147 (line in Coconut source)
            _coconut_case_q_0 = x.coefficient  #147 (line in Coconut source)
            return str(_coconut_case_q_0)  #147 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 1:  #148 (line in Coconut source)
            _coconut_case_q_1 = x.coefficient  #148 (line in Coconut source)
            return f"pi * {_coconut_case_q_1}"  #148 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #149 (line in Coconut source)
            z = x.power  #149 (line in Coconut source)
            _coconut_case_q_2 = x.coefficient  #149 (line in Coconut source)
            return f"pi^{z} * {_coconut_case_q_2}"  #149 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #150 (line in Coconut source)
            _coconut_case_x_0 = x.value  #150 (line in Coconut source)
            return str(_coconut_case_x_0)  #150 (line in Coconut source)


        raise _coconut.NotImplementedError  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'str'})  #145 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_0:  #147 (line in Coconut source)
            if not TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Exact)) if _coconut_match_args_len == 1 else False  #147 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #147 (line in Coconut source)
                if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #147 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, Exact)):  #147 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Exact, 'Exact', 2)  #147 (line in Coconut source)
                        if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == 0):  #147 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_1[1]  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    q = _coconut_match_set_name_q  #147 (line in Coconut source)

                    return str(q)  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #148 (line in Coconut source)
                if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #148 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, Exact)):  #148 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Exact, 'Exact', 2)  #148 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == 1):  #148 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_3[1]  #148 (line in Coconut source)
                            if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    q = _coconut_match_set_name_q  #148 (line in Coconut source)

                    return f"pi * {q}"  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #149 (line in Coconut source)
                if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #149 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Exact)):  #149 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Exact, 'Exact', 2)  #149 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #149 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_5[0]  #149 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_5[1]  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    z = _coconut_match_set_name_z  #149 (line in Coconut source)
                    q = _coconut_match_set_name_q  #149 (line in Coconut source)

                    return f"pi^{z} * {q}"  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Approximate):  #150 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Approximate, 'Approximate', 1)  #150 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)

                return str(x)  #150 (line in Coconut source)



        if _coconut_match_check_0 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




if TYPE_CHECKING:  #153 (line in Coconut source)
    def asExactPi(x: _coconut.typing.Union[ExactPi, int, float, _Fraction, _Decimal]) -> ExactPi:  #153 (line in Coconut source)
        """
    The number that x is written as: asExactPi(0.1) is exactly 1/10, as
    0.1 :: ExactPi is in Haskell.
    """  #153 (line in Coconut source)

        if _coconut.bool():  #159 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #159 (line in Coconut source)
            return _coconut_case_x_1  #159 (line in Coconut source)
        if _coconut.isinstance(x, float):  #160 (line in Coconut source)
            _coconut_case_x_2 = x  #160 (line in Coconut source)
            if not _math.isfinite(_coconut_case_x_2):  #160 (line in Coconut source)
                return Approximate(_coconut_case_x_2)  #160 (line in Coconut source)
        if _coconut.isinstance(x, float):  #161 (line in Coconut source)
            _coconut_case_x_3 = x  #161 (line in Coconut source)
            return Exact(0, _Fraction(repr(_coconut_case_x_3)))  #161 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #162 (line in Coconut source)
        return Exact(0, _Fraction(_coconut_case_x_4))  #162 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[ExactPi, int, float, _Fraction, _Decimal]', "return": 'ExactPi'})  #153 (line in Coconut source)
    def asExactPi(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """
    The number that x is written as: asExactPi(0.1) is exactly 1/10, as
    0.1 :: ExactPi is in Haskell.
    """  #153 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, (Exact, Approximate)):  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)

                return x  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, float):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                if not _math.isfinite(x):  #160 (line in Coconut source)

                    return Approximate(x)  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_1 = False  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_10, float):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return Exact(0, _Fraction(repr(x)))  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)

                return Exact(0, _Fraction(x))  #162 (line in Coconut source)



        if _coconut_match_check_1 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asExactPi', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




@_coconut_tco  #165 (line in Coconut source)
def _coerced(x: T.Any) -> _coconut.typing.Optional[ExactPi]:  #165 (line in Coconut source)
    if (isinstance)(x, (Exact, Approximate, int, float, _Fraction)):  #166 (line in Coconut source)
        return _coconut_tail_call_of(asExactPi)(x)  #166 (line in Coconut source)
    return None  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coerced)  #165 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    def _times(x: ExactPi, y: ExactPi) -> ExactPi:  #169 (line in Coconut source)

        if _coconut.isinstance(x, Exact) and _coconut.isinstance(y, Exact):  #171 (line in Coconut source)
            z = x.power  #171 (line in Coconut source)
            p = x.coefficient  #171 (line in Coconut source)
            w = y.power  #171 (line in Coconut source)
            q = y.coefficient  #171 (line in Coconut source)
            return Exact(z + w, p * q)  #171 (line in Coconut source)
        _coconut_case_x_5 = _coconut_case_y_0 = _coconut_sentinel  #172 (line in Coconut source)
        if isExactZero(_coconut_case_x_5) or isExactZero(_coconut_case_y_0):  #172 (line in Coconut source)
            return Exact(0, over(0, 1))  #172 (line in Coconut source)
        _coconut_case_x_6 = _coconut_case_y_1 = _coconut_sentinel  #173 (line in Coconut source)
        return Approximate(approximateValue(_coconut_case_x_6) * approximateValue(_coconut_case_y_1))  #173 (line in Coconut source)


else:  #169 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'ExactPi', "y": 'ExactPi', "return": 'ExactPi'})  #169 (line in Coconut source)
    def _times(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        if not _coconut_match_check_2:  #171 (line in Coconut source)
            if _coconut_match_args_len == 2:  #171 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #171 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, Exact)) and (_coconut.isinstance(_coconut_match_temp_13, Exact)):  #171 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Exact, 'Exact', 2)  #171 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Exact, 'Exact', 2)  #171 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #171 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_14[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_14[1]  #171 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_15[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_15[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                z = _coconut_match_set_name_z  #171 (line in Coconut source)
                p = _coconut_match_set_name_p  #171 (line in Coconut source)
                w = _coconut_match_set_name_w  #171 (line in Coconut source)
                q = _coconut_match_set_name_q  #171 (line in Coconut source)

                return Exact(z + w, p * q)  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #172 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #172 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_17  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                x = _coconut_match_set_name_x  #172 (line in Coconut source)
                y = _coconut_match_set_name_y  #172 (line in Coconut source)
                if isExactZero(x) or isExactZero(y):  #172 (line in Coconut source)

                    return Exact(0, over(0, 1))  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_2 = False  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #173 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_19  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)
                y = _coconut_match_set_name_y  #173 (line in Coconut source)

                return Approximate(approximateValue(x) * approximateValue(y))  #173 (line in Coconut source)



        if _coconut_match_check_2 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _times', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




if TYPE_CHECKING:  #176 (line in Coconut source)
    def _plus(x: ExactPi, y: ExactPi) -> ExactPi:  #176 (line in Coconut source)

        if _coconut.isinstance(x, Exact) and _coconut.isinstance(y, Exact) and _coconut.bool():  #178 (line in Coconut source)
            z = x.power  #178 (line in Coconut source)
            _coconut_case_p_0 = x.coefficient  #178 (line in Coconut source)
            _coconut_case_q_3 = y.coefficient  #178 (line in Coconut source)
            return Exact(z, _coconut_case_p_0 + _coconut_case_q_3)  #178 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #179 (line in Coconut source)
            _coconut_case_p_1 = x.coefficient  #179 (line in Coconut source)
            _coconut_case_x_7 = x  #179 (line in Coconut source)
            if not _coconut_case_p_1:  #179 (line in Coconut source)
                return y  #179 (line in Coconut source)
        if _coconut.isinstance(y, Exact):  #180 (line in Coconut source)
            _coconut_case_q_4 = y.coefficient  #180 (line in Coconut source)
            if not _coconut_case_q_4:  #180 (line in Coconut source)
                return x  #180 (line in Coconut source)
        return Approximate(approximateValue(x) + approximateValue(y))  #181 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'ExactPi', "y": 'ExactPi', "return": 'ExactPi'})  #176 (line in Coconut source)
    def _plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #176 (line in Coconut source)
        if not _coconut_match_check_3:  #178 (line in Coconut source)
            if _coconut_match_args_len == 2:  #178 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #178 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Exact)) and (_coconut.isinstance(_coconut_match_temp_21, Exact)):  #178 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Exact, 'Exact', 2)  #178 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Exact, 'Exact', 2)  #178 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #178 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_22[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_22[1]  #178 (line in Coconut source)
                        z = _coconut_match_set_name_z  #178 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_23[1]  #178 (line in Coconut source)
                        if _coconut_match_temp_23[0] == z:  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                z = _coconut_match_set_name_z  #178 (line in Coconut source)
                p = _coconut_match_set_name_p  #178 (line in Coconut source)
                q = _coconut_match_set_name_q  #178 (line in Coconut source)

                return Exact(z, p + q)  #178 (line in Coconut source)

        if not _coconut_match_check_3:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #179 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Exact):  #179 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #179 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Exact, 'Exact', 2)  #179 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_25  #179 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_26[1]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_3 = True  #179 (line in Coconut source)
            if _coconut_match_check_3:  #179 (line in Coconut source)
                x = _coconut_match_set_name_x  #179 (line in Coconut source)
                p = _coconut_match_set_name_p  #179 (line in Coconut source)
                y = _coconut_match_set_name_y  #179 (line in Coconut source)
                if not p:  #179 (line in Coconut source)

                    return y  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_3 = False  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Exact):  #180 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Exact, 'Exact', 2)  #180 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #180 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_28[1]  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_3 = True  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)
                q = _coconut_match_set_name_q  #180 (line in Coconut source)
                if not q:  #180 (line in Coconut source)

                    return x  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_3 = False  #180 (line in Coconut source)

        if not _coconut_match_check_3:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #181 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #181 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_30  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_3 = True  #181 (line in Coconut source)
            if _coconut_match_check_3:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)
                y = _coconut_match_set_name_y  #181 (line in Coconut source)

                return Approximate(approximateValue(x) + approximateValue(y))  #181 (line in Coconut source)



        if _coconut_match_check_3 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plus', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




if TYPE_CHECKING:  #184 (line in Coconut source)
    def _inverse(x: ExactPi) -> ExactPi:  #184 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #184 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #184 (line in Coconut source)
                pass  #184 (line in Coconut source)
            else:  #184 (line in Coconut source)
                _coconut.match_must_be_total(x)  #184 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #186 (line in Coconut source)
            z = x.power  #186 (line in Coconut source)
            q = x.coefficient  #186 (line in Coconut source)
            return Exact(-z, 1 / q)  #186 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #187 (line in Coconut source)
            _coconut_case_x_8 = x.value  #187 (line in Coconut source)
            return Approximate(1 / _coconut_case_x_8)  #187 (line in Coconut source)


        raise _coconut.NotImplementedError  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'ExactPi'})  #184 (line in Coconut source)
    def _inverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_4:  #186 (line in Coconut source)
            if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Exact):  #186 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Exact, 'Exact', 2)  #186 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_32[0]  #186 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_32[1]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_4 = True  #186 (line in Coconut source)
            if _coconut_match_check_4:  #186 (line in Coconut source)
                z = _coconut_match_set_name_z  #186 (line in Coconut source)
                q = _coconut_match_set_name_q  #186 (line in Coconut source)

                return Exact(-z, 1 / q)  #186 (line in Coconut source)

        if not _coconut_match_check_4:  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Approximate):  #187 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, Approximate, 'Approximate', 1)  #187 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_4 = True  #187 (line in Coconut source)
            if _coconut_match_check_4:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)

                return Approximate(1 / x)  #187 (line in Coconut source)



        if _coconut_match_check_4 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inverse', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    def _power(x: ExactPi, n: T.Any) -> ExactPi:  #190 (line in Coconut source)

        _coconut_case_item_0 = n  #192 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and _coconut.bool():  #192 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #192 (line in Coconut source)
            z = x.power  #192 (line in Coconut source)
            q = x.coefficient  #192 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_0  #192 (line in Coconut source)
            return Exact(z * _coconut_case_n_0, _Fraction(q**_coconut_case_n_0))  #192 (line in Coconut source)
        return Approximate(float(x)**float(n))  #193 (line in Coconut source)


else:  #190 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'ExactPi', "n": 'T.Any', "return": 'ExactPi'})  #190 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_5:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Exact):  #192 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_35, Exact, 'Exact', 2)  #192 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_37[0]  #192 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_37[1]  #192 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_36, int):  #192 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_36  #192 (line in Coconut source)
                            if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                _coconut_match_check_5 = True  #192 (line in Coconut source)
            if _coconut_match_check_5:  #192 (line in Coconut source)
                z = _coconut_match_set_name_z  #192 (line in Coconut source)
                q = _coconut_match_set_name_q  #192 (line in Coconut source)
                n = _coconut_match_set_name_n  #192 (line in Coconut source)

                return Exact(z * n, _Fraction(q**n))  #192 (line in Coconut source)

        if not _coconut_match_check_5:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #193 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_39  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_5 = True  #193 (line in Coconut source)
            if _coconut_match_check_5:  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                n = _coconut_match_set_name_n  #193 (line in Coconut source)

                return Approximate(float(x)**float(n))  #193 (line in Coconut source)



        if _coconut_match_check_5 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




if TYPE_CHECKING:  #196 (line in Coconut source)
    def approximateValue(x: ExactPi) -> float:  #196 (line in Coconut source)
        """
    approximateValue :: Floating a => ExactPi -> a
    """  #196 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #196 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #196 (line in Coconut source)
                pass  #196 (line in Coconut source)
            else:  #196 (line in Coconut source)
                _coconut.match_must_be_total(x)  #196 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 0:  #201 (line in Coconut source)
            _coconut_case_q_5 = x.coefficient  #201 (line in Coconut source)
            return float(_coconut_case_q_5)  #201 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #202 (line in Coconut source)
            z = x.power  #202 (line in Coconut source)
            _coconut_case_q_6 = x.coefficient  #202 (line in Coconut source)
            return _math.pi**z * float(_coconut_case_q_6)  #202 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #203 (line in Coconut source)
            _coconut_case_x_9 = x.value  #203 (line in Coconut source)
            return _coconut_case_x_9  #203 (line in Coconut source)


        raise _coconut.NotImplementedError  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'float'})  #196 (line in Coconut source)
    def approximateValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """
    approximateValue :: Floating a => ExactPi -> a
    """  #196 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        if not _coconut_match_check_6:  #201 (line in Coconut source)
            if not TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Exact)) if _coconut_match_args_len == 1 else False  #201 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #201 (line in Coconut source)
                if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #201 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, Exact)):  #201 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Exact, 'Exact', 2)  #201 (line in Coconut source)
                        if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_41[0] == 0):  #201 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_41[1]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_6 = True  #201 (line in Coconut source)
                if _coconut_match_check_6:  #201 (line in Coconut source)
                    q = _coconut_match_set_name_q  #201 (line in Coconut source)

                    return float(q)  #201 (line in Coconut source)

        if not _coconut_match_check_6:  #202 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #202 (line in Coconut source)
                if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #202 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, Exact)):  #202 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Exact, 'Exact', 2)  #202 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #202 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_43[0]  #202 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_43[1]  #202 (line in Coconut source)
                            if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                _coconut_match_check_6 = True  #202 (line in Coconut source)
                if _coconut_match_check_6:  #202 (line in Coconut source)
                    z = _coconut_match_set_name_z  #202 (line in Coconut source)
                    q = _coconut_match_set_name_q  #202 (line in Coconut source)

                    return _math.pi**z * float(q)  #202 (line in Coconut source)

        if not _coconut_match_check_6:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Approximate):  #203 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, Approximate, 'Approximate', 1)  #203 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_6 = True  #203 (line in Coconut source)
            if _coconut_match_check_6:  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)

                return x  #203 (line in Coconut source)



        if _coconut_match_check_6 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def approximateValue', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    def isZero(x: ExactPi) -> bool:  #206 (line in Coconut source)
        """
    isZero :: ExactPi -> Bool
    -- also if it's only approximately 0
    """  #206 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #206 (line in Coconut source)
            if _coconut.isinstance(x, Exact) or _coconut.isinstance(x, Approximate):  #206 (line in Coconut source)
                pass  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(x)  #206 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #212 (line in Coconut source)
            q = x.coefficient  #212 (line in Coconut source)
            return q == 0  #212 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #213 (line in Coconut source)
            _coconut_case_x_10 = x.value  #213 (line in Coconut source)
            return _coconut_case_x_10 == 0  #213 (line in Coconut source)


        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": 'bool'})  #206 (line in Coconut source)
    def isZero(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """
    isZero :: ExactPi -> Bool
    -- also if it's only approximately 0
    """  #206 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_7:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Exact):  #212 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, Exact, 'Exact', 2)  #212 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_47[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_7 = True  #212 (line in Coconut source)
            if _coconut_match_check_7:  #212 (line in Coconut source)
                q = _coconut_match_set_name_q  #212 (line in Coconut source)

                return q == 0  #212 (line in Coconut source)

        if not _coconut_match_check_7:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Approximate):  #213 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_match_temp_48, Approximate, 'Approximate', 1)  #213 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_49[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_7 = True  #213 (line in Coconut source)
            if _coconut_match_check_7:  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)

                return x == 0  #213 (line in Coconut source)



        if _coconut_match_check_7 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isZero', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




def isExact(x: ExactPi) -> T.TypeGuard[Exact]:  #216 (line in Coconut source)
    """
    isExact :: ExactPi -> Bool
    """  #219 (line in Coconut source)
    return (_coconut.isinstance)(x, Exact)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExact)  #216 (line in Coconut source)


def isExactZero(x: ExactPi) -> bool:  #223 (line in Coconut source)
    """
    isExactZero :: ExactPi -> Bool
    """  #226 (line in Coconut source)
    return isExact(x) and x.coefficient == 0  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactZero)  #223 (line in Coconut source)


def isExactOne(x: ExactPi) -> bool:  #230 (line in Coconut source)
    """
    isExactOne :: ExactPi -> Bool
    """  #233 (line in Coconut source)
    return isExact(x) and x.power == 0 and x.coefficient == 1  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactOne)  #230 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    def areExactlyEqual(x: ExactPi, y: ExactPi) -> bool:  #237 (line in Coconut source)
        """
    areExactlyEqual :: ExactPi -> ExactPi -> Bool
    -- approximate values never are
    """  #237 (line in Coconut source)

        if _coconut.isinstance(x, Exact) and _coconut.isinstance(y, Exact):  #243 (line in Coconut source)
            z = x.power  #243 (line in Coconut source)
            p = x.coefficient  #243 (line in Coconut source)
            w = y.power  #243 (line in Coconut source)
            q = y.coefficient  #243 (line in Coconut source)
            return p == q and (z == w or p == 0)  #243 (line in Coconut source)
        return False  #244 (line in Coconut source)


else:  #237 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'ExactPi', "y": 'ExactPi', "return": 'bool'})  #237 (line in Coconut source)
    def areExactlyEqual(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)
        """
    areExactlyEqual :: ExactPi -> ExactPi -> Bool
    -- approximate values never are
    """  #237 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        if not _coconut_match_check_8:  #243 (line in Coconut source)
            if _coconut_match_args_len == 2:  #243 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #243 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_50, Exact)) and (_coconut.isinstance(_coconut_match_temp_51, Exact)):  #243 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_50, Exact, 'Exact', 2)  #243 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, Exact, 'Exact', 2)  #243 (line in Coconut source)
                    if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #243 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_52[0]  #243 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_52[1]  #243 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_53[0]  #243 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_53[1]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_8 = True  #243 (line in Coconut source)
            if _coconut_match_check_8:  #243 (line in Coconut source)
                z = _coconut_match_set_name_z  #243 (line in Coconut source)
                p = _coconut_match_set_name_p  #243 (line in Coconut source)
                w = _coconut_match_set_name_w  #243 (line in Coconut source)
                q = _coconut_match_set_name_q  #243 (line in Coconut source)

                return p == q and (z == w or p == 0)  #243 (line in Coconut source)

        if not _coconut_match_check_8:  #244 (line in Coconut source)
            if _coconut_match_args_len == 2:  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_8 = True  #244 (line in Coconut source)
            if _coconut_match_check_8:  #244 (line in Coconut source)

                return False  #244 (line in Coconut source)



        if _coconut_match_check_8 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def areExactlyEqual', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




def isExactInteger(x: ExactPi) -> bool:  #247 (line in Coconut source)
    """
    isExactInteger :: ExactPi -> Bool
    """  #250 (line in Coconut source)
    return isExactRational(x) and x.coefficient.denominator == 1  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactInteger)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def toExactInteger(x: ExactPi) -> Maybe[int]:  #254 (line in Coconut source)
    """
    toExactInteger :: ExactPi -> Maybe Integer
    """  #257 (line in Coconut source)
    if isExactRational(x) and x.coefficient.denominator == 1:  #260 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x.coefficient.numerator)  #259 (line in Coconut source)
    return nothing  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExactInteger)  #254 (line in Coconut source)


def isExactRational(x: ExactPi) -> T.TypeGuard[Exact]:  #265 (line in Coconut source)
    """
    isExactRational :: ExactPi -> Bool
    """  #268 (line in Coconut source)
    return isExact(x) and x.power == 0  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExactRational)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def toExactRational(x: ExactPi) -> Maybe[Rational]:  #272 (line in Coconut source)
    """
    toExactRational :: ExactPi -> Maybe Rational
    """  #275 (line in Coconut source)
    if isExactRational(x):  #276 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x.coefficient)  #276 (line in Coconut source)
    return nothing  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExactRational)  #272 (line in Coconut source)


if TYPE_CHECKING:  #279 (line in Coconut source)
    def rationalApproximations(x: ExactPi) -> _coconut.typing.Iterable[Rational]:  #279 (line in Coconut source)
        """
    rationalApproximations :: ExactPi -> [Rational]
    -- closer and closer rationals: at least 2 more digits are right each time, in an
    --  infinite iterator (if it's exactly a rational, that's the only one)
    """  #279 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #279 (line in Coconut source)
            if _coconut.isinstance(x, Approximate) or _coconut.isinstance(x, Exact):  #279 (line in Coconut source)
                pass  #279 (line in Coconut source)
            else:  #279 (line in Coconut source)
                _coconut.match_must_be_total(x)  #279 (line in Coconut source)
        if _coconut.isinstance(x, Approximate):  #286 (line in Coconut source)
            _coconut_case_x_11 = x.value  #286 (line in Coconut source)
            return [_Fraction(_coconut_case_x_11),]  #286 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #287 (line in Coconut source)
            _coconut_case_q_7 = x.coefficient  #287 (line in Coconut source)
            if not _coconut_case_q_7:  #287 (line in Coconut source)
                return [_coconut_case_q_7,]  #287 (line in Coconut source)
        if _coconut.isinstance(x, Exact) and x.power == 0:  #288 (line in Coconut source)
            _coconut_case_q_8 = _coconut_sentinel  #288 (line in Coconut source)
            return [_coconut_case_q_8,]  #288 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #289 (line in Coconut source)
            _coconut_case_q_9 = _coconut_sentinel  #289 (line in Coconut source)
            _coconut_case_z_0 = x.power  #290 (line in Coconut source)
            if _coconut_case_z_0 % 2 == 0:  #290 (line in Coconut source)
                return (_coconut_case_q_9 * _Fraction(10005)**(_coconut_case_z_0 // 2) * c**_coconut_case_z_0 for c in _chudnovsky())  #290 (line in Coconut source)
        if _coconut.isinstance(x, Exact):  #292 (line in Coconut source)
            _coconut_case_q_10 = _coconut_sentinel  #292 (line in Coconut source)
            _coconut_case_z_1 = x.power  #293 (line in Coconut source)
            return (_coconut_case_q_10 * _Fraction(10005)**(_coconut_case_z_1 // 2) * c**_coconut_case_z_1 * r  #293 (line in Coconut source)
                for c, r in zip(_chudnovsky(), _roots()))  #294 (line in Coconut source)


        raise _coconut.NotImplementedError  #279 (line in Coconut source)
else:  #279 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ExactPi', "return": '_coconut.typing.Iterable[Rational]'})  #279 (line in Coconut source)
    def rationalApproximations(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)
        """
    rationalApproximations :: ExactPi -> [Rational]
    -- closer and closer rationals: at least 2 more digits are right each time, in an
    --  infinite iterator (if it's exactly a rational, that's the only one)
    """  #279 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        if not _coconut_match_check_9:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Approximate):  #286 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, Approximate, 'Approximate', 1)  #286 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_9 = True  #286 (line in Coconut source)
            if _coconut_match_check_9:  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)

                return [_Fraction(x),]  #286 (line in Coconut source)

        if not _coconut_match_check_9:  #287 (line in Coconut source)
            if not TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Exact)) if _coconut_match_args_len == 1 else False  #287 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #287 (line in Coconut source)
                if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #287 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_56, Exact)):  #287 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, Exact, 'Exact', 2)  #287 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #287 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_57[1]  #287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                _coconut_match_check_9 = True  #287 (line in Coconut source)
                if _coconut_match_check_9:  #287 (line in Coconut source)
                    q = _coconut_match_set_name_q  #287 (line in Coconut source)
                    if not q:  #287 (line in Coconut source)

                        return [q,]  #287 (line in Coconut source)
                    else:  #287 (line in Coconut source)
                        _coconut_match_check_9 = False  #287 (line in Coconut source)
                        if not TYPE_CHECKING:  #287 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Exact)) if _coconut_match_args_len == 1 else False  #287 (line in Coconut source)

        if not _coconut_match_check_9:  #288 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #288 (line in Coconut source)
                if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #288 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_58, Exact)):  #288 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, Exact, 'Exact', 2)  #288 (line in Coconut source)
                        if (_coconut_match_temp_59 is not None) and (_coconut_match_temp_59[0] == 0):  #288 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_59[1]  #288 (line in Coconut source)
                            if not _coconut_match_kwargs:  #288 (line in Coconut source)
                                _coconut_match_check_9 = True  #288 (line in Coconut source)
                if _coconut_match_check_9:  #288 (line in Coconut source)
                    q = _coconut_match_set_name_q  #288 (line in Coconut source)

                    return [q,]  #288 (line in Coconut source)

        if not _coconut_match_check_9:  #289 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #289 (line in Coconut source)
                if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #289 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_60, Exact)):  #289 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Exact, 'Exact', 2)  #289 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #289 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_61[0]  #289 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_61[1]  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_9 = True  #289 (line in Coconut source)
                if _coconut_match_check_9:  #289 (line in Coconut source)
                    z = _coconut_match_set_name_z  #289 (line in Coconut source)
                    q = _coconut_match_set_name_q  #289 (line in Coconut source)
                    if z % 2 == 0:  #289 (line in Coconut source)

                        return (q * _Fraction(10005)**(z // 2) * c**z for c in _chudnovsky())  #290 (line in Coconut source)
                    else:  #289 (line in Coconut source)
                        _coconut_match_check_9 = False  #289 (line in Coconut source)
                        if not TYPE_CHECKING:  #289 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Exact)) if _coconut_match_args_len == 1 else False  #289 (line in Coconut source)

        if not _coconut_match_check_9:  #292 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #293 (line in Coconut source)
                if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #292 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_62, Exact)):  #292 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Exact, 'Exact', 2)  #292 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #292 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_63[0]  #292 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_63[1]  #292 (line in Coconut source)
                            if not _coconut_match_kwargs:  #292 (line in Coconut source)
                                _coconut_match_check_9 = True  #292 (line in Coconut source)
                if _coconut_match_check_9:  #292 (line in Coconut source)
                    z = _coconut_match_set_name_z  #292 (line in Coconut source)
                    q = _coconut_match_set_name_q  #292 (line in Coconut source)

                    return (q * _Fraction(10005)**(z // 2) * c**z * r  #293 (line in Coconut source)
                        for c, r in zip(_chudnovsky(), _roots()))  #294 (line in Coconut source)



        if _coconut_match_check_9 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rationalApproximations', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)




def _chudnovsky() -> _coconut.typing.Iterable[Rational]:  #298 (line in Coconut source)
    """The Chudnovsky brothers' series, for pi over the square root of 10005."""  #299 (line in Coconut source)

    def step(state):  #301 (line in Coconut source)
        n, k, m, ell, x = state  #302 (line in Coconut source)
        return (  #303 (line in Coconut source)
            n + 1,  #304 (line in Coconut source)
            k + 12,  #305 (line in Coconut source)
            m * over(k**3 - 16 * k, (n + 1)**3),  #306 (line in Coconut source)
            ell + 545140134,  #307 (line in Coconut source)
            x * -262537412640768000)  #308 (line in Coconut source)


    terms = (  #311 (line in Coconut source)
        m * over(ell, x)  #312 (line in Coconut source)
        for _, _, m, ell, x in (iterate)(step, (0, 6, over(1, 1), 13591409, 1)))  #313 (line in Coconut source)
    return (426880 / s for s in scan((_coconut.operator.add), terms))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chudnovsky)  #298 (line in Coconut source)


def _roots() -> _coconut.typing.Iterable[Rational]:  #318 (line in Coconut source)
    """The square root of 10005, from its continued fraction."""  #319 (line in Coconut source)

    def step(state):  #321 (line in Coconut source)
        (p, q), (p2, q2), a = state  #322 (line in Coconut source)
        return ((p2, q2), (p + a * p2, q + a * q2), 240 - a)  #323 (line in Coconut source)


    found = (over(p, q) for _, (p, q), _ in (iterate)(step, ((1, 0), (100, 1), 40)))  #325 (line in Coconut source)
    return _coconut_iter_getitem(found, _coconut.slice(None, None, 4))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_roots)  #318 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def getRationalLimit(same: _coconut.typing.Callable[[float, float], bool], xs: _coconut.typing.Iterable[Rational]) -> float:  #329 (line in Coconut source)
    """
    getRationalLimit :: Fractional a => (a -> a -> Bool) -> [Rational] -> a
    -- the first that's the same as the one before it
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_limit)(same, map(float, xs))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRationalLimit)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _limit(same: T.Any, xs: T.Any) -> float:  #337 (line in Coconut source)
    _coconut_case_match_to_0 = xs  #338 (line in Coconut source)
    _coconut_match_taken_0 = None  # type: _coconut.typing.Any  #339 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #339 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #339 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #339 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #339 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #339 (line in Coconut source)
        x = _coconut.unmatched  #339 (line in Coconut source)
        y = _coconut.unmatched  #339 (line in Coconut source)
        rest = _coconut.unmatched  #339 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #339 (line in Coconut source)
        _coconut_match_temp_64 = _coconut.iter(_coconut_case_match_to_0)  #339 (line in Coconut source)
        _coconut_match_temp_65 = _coconut_match_taken_0 = _coconut_match_take(_coconut_match_temp_64, _coconut_case_match_to_0, 2, _coconut_match_taken_0)  #339 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_65) >= 2:  #339 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_65[0]  #339 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_65[1]  #339 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_64  #339 (line in Coconut source)
            _coconut_case_match_check_0 = True  #339 (line in Coconut source)
    if _coconut_case_match_check_0:  #339 (line in Coconut source)
        x = _coconut_match_set_name_x  #339 (line in Coconut source)
        y = _coconut_match_set_name_y  #339 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #339 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING:  #339 (line in Coconut source)
        rest = _coconut_match_rest(rest, _coconut_case_match_to_0, 2, _coconut_match_taken_0)  #339 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #339 (line in Coconut source)
        if same(x, y):  #340 (line in Coconut source)
            return y  #340 (line in Coconut source)
        return _coconut_tail_call_of(_limit)(same, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: y,)), _coconut_eager_thunk(lambda: rest)))))  #340 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #341 (line in Coconut source)
        if TYPE_CHECKING:  #341 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #341 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #341 (line in Coconut source)
            x = _coconut.unmatched  #341 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #341 (line in Coconut source)
            _coconut_match_temp_66 = _coconut_match_taken_0 = _coconut_match_take(_coconut.iter(_coconut_case_match_to_0), _coconut_case_match_to_0, 1, _coconut_match_taken_0)  #341 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_66) >= 1:  #341 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_66[0]  #341 (line in Coconut source)
                _coconut_case_match_check_0 = True  #341 (line in Coconut source)
        if _coconut_case_match_check_0:  #341 (line in Coconut source)
            x = _coconut_match_set_name_x  #341 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #341 (line in Coconut source)
            return x  #342 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #343 (line in Coconut source)
        raise ValueError("did not converge")  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #337 (line in Coconut source)


__all__ = [  #347 (line in Coconut source)
    "ExactPi",  #348 (line in Coconut source)
    "Exact",  #349 (line in Coconut source)
    "Approximate",  #350 (line in Coconut source)
    "asExactPi",  #351 (line in Coconut source)
    "approximateValue",  #352 (line in Coconut source)
    "isZero",  #353 (line in Coconut source)
    "isExact",  #354 (line in Coconut source)
    "isExactZero",  #355 (line in Coconut source)
    "isExactOne",  #356 (line in Coconut source)
    "areExactlyEqual",  #357 (line in Coconut source)
    "isExactInteger",  #358 (line in Coconut source)
    "toExactInteger",  #359 (line in Coconut source)
    "isExactRational",  #360 (line in Coconut source)
    "toExactRational",  #361 (line in Coconut source)
    "rationalApproximations",  #362 (line in Coconut source)
    "getRationalLimit"]  #363 (line in Coconut source)
