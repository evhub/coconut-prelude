#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3e54a1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Numeric/Log/Signed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Log.Signed (the log-domain package): numbers of either sign that are
kept as the logarithms of their sizes. See prelude.Numeric.Log.

    toSignedLog(-2) * 3         # -6.0 (as SLExp(False, 1.79...))
    signed_sum = sum([toSignedLog(x) for x in xs])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import functools as _functools  #9 (line in Coconut source)
import math as _math  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

import prelude.base.num as _num  #13 (line in Coconut source)
from prelude.base.num import FloatingNumber  #14 (line in Coconut source)
from prelude.base.num import Rational  #14 (line in Coconut source)
from prelude.base.read import readsPrec  #15 (line in Coconut source)
from prelude.Numeric.Log import Log  #16 (line in Coconut source)


@_functools.total_ordering  #19 (line in Coconut source)
class SignedLog(FloatingNumber):  #20 (line in Coconut source)
    """
    data SignedLog a = SLExp { signSL :: Bool, lnSL :: a }
    -- signSL is False if it's negative
    """  #24 (line in Coconut source)
    __slots__ = ("signSL", "lnSL")  #25 (line in Coconut source)
    signSL: bool  #26 (line in Coconut source)
    lnSL: float  #27 (line in Coconut source)

    def __init__(self, signSL: bool, lnSL: float) -> None:  #29 (line in Coconut source)
        self.signSL = signSL or lnSL == -_math.inf  # NOQA (setting up the new object, where there's only one 0)  #30 (line in Coconut source)
        self.lnSL = lnSL  # NOQA (setting up the new object)  #31 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #33 (line in Coconut source)
        return (isinstance)(other, _NUMBERS) and _parts(self) == _parts(toSignedLog(other))  #34 (line in Coconut source)


    def __lt__(self, other: _coconut.typing.Union[SignedLog, float]) -> bool:  #36 (line in Coconut source)
        return _order(self) < _order(  #36 (line in Coconut source)
            toSignedLog(other))  #37 (line in Coconut source)


    def __hash__(self) -> int:  #40 (line in Coconut source)
        return hash(_parts(self))  #40 (line in Coconut source)


    def __bool__(self) -> bool:  #42 (line in Coconut source)
        return self.lnSL != -_math.inf  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __float__(self) -> float:  #44 (line in Coconut source)
        return _coconut_tail_call_of(self._times_sign)(_exp(self.lnSL))  #44 (line in Coconut source)


    def __int__(self) -> int:  #46 (line in Coconut source)
        return int(float(self))  #46 (line in Coconut source)


    def __round__(self, digits: _coconut.typing.Optional[int]=None) -> T.Any:  #48 (line in Coconut source)
        return round(float(self), digits)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __floor__(self) -> int:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(float(self))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __ceil__(self) -> int:  #52 (line in Coconut source)
        return _coconut_tail_call_of(_math.ceil)(float(self))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __toRational__(self) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Rational)(float(self))  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return f"SLExp({self.signSL!r}, {self.lnSL!r})"  #56 (line in Coconut source)


    def __show__(self) -> str:  #58 (line in Coconut source)
        return str(float(self))  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[SignedLog, str])]:  #61 (line in Coconut source)
        return [  #62 (line in Coconut source)
            (toSignedLog(x), rest)  #63 (line in Coconut source)
            for x, rest in readsPrec(d, s)  #64 (line in Coconut source)
            if (isinstance)(x, (int, float))]  #65 (line in Coconut source)


    def _times_sign(self, x: float) -> float:  #68 (line in Coconut source)
        return x if self.signSL else -x  #68 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #72 (line in Coconut source)
    def __neg__(self) -> SignedLog:  #72 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(not self.signSL, self.lnSL)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __abs__(self) -> SignedLog:  #74 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(True, self.lnSL)  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __signum__(self) -> SignedLog:  #76 (line in Coconut source)
        if self and not self.__isNaN__():  #77 (line in Coconut source)
            return _coconut_tail_call_of(SignedLog)(self.signSL, 0.0)  #77 (line in Coconut source)
        return self  #77 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __mul__(self, other: _coconut.typing.Union[SignedLog, float]) -> SignedLog:  #80 (line in Coconut source)
        that = toSignedLog(other)  #81 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(self.signSL == that.signSL, self.lnSL + that.lnSL)  #82 (line in Coconut source)


    def __rmul__(self, other: float) -> SignedLog:  #84 (line in Coconut source)
        return self * other  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[SignedLog, float]) -> SignedLog:  #86 (line in Coconut source)
        that = toSignedLog(other)  #87 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(self.signSL == that.signSL, self.lnSL - that.lnSL)  #88 (line in Coconut source)


    def __rtruediv__(self, other: float) -> SignedLog:  #90 (line in Coconut source)
        return toSignedLog(other) / self  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[SignedLog, float]) -> SignedLog:  #92 (line in Coconut source)
        that = toSignedLog(other)  #93 (line in Coconut source)
        more, less = (self, that) if self.lnSL >= that.lnSL else (that, self)  #94 (line in Coconut source)
        size = (  #95 (line in Coconut source)
            (Log(more.lnSL) + Log(less.lnSL))  #96 (line in Coconut source)
            if more.signSL == less.signSL  #97 (line in Coconut source)
            else (Log(more.lnSL) - Log(less.lnSL)))  #98 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(more.signSL, size.ln)  #100 (line in Coconut source)


    def __radd__(self, other: float) -> SignedLog:  #102 (line in Coconut source)
        return self + other  #102 (line in Coconut source)


    def __sub__(self, other: _coconut.typing.Union[SignedLog, float]) -> SignedLog:  #104 (line in Coconut source)
        return self + -toSignedLog(other)  #104 (line in Coconut source)


    def __rsub__(self, other: float) -> SignedLog:  #106 (line in Coconut source)
        return toSignedLog(other) - self  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __pow__(self, other: _coconut.typing.Union[SignedLog, float]) -> SignedLog:  #108 (line in Coconut source)
        power = float(other)  #109 (line in Coconut source)
        if not self.signSL and not power.is_integer():  #110 (line in Coconut source)
            return _nan  #111 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(  #112 (line in Coconut source)
            self.signSL or power % 2 == 0, self.lnSL * power if power else 0.0)  #113 (line in Coconut source)


    def __rpow__(self, other: float) -> SignedLog:  #116 (line in Coconut source)
        return toSignedLog(other)**self  #116 (line in Coconut source)

    # Floating's functions:


    @_coconut_tco  #120 (line in Coconut source)
    def __sqrt__(self) -> SignedLog:  #120 (line in Coconut source)
        if self.signSL:  #121 (line in Coconut source)
            return _coconut_tail_call_of(SignedLog)(True, self.lnSL / 2)  #121 (line in Coconut source)
        return _nan  #121 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __exp__(self) -> SignedLog:  #124 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(True, float(self))  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __log__(self) -> SignedLog:  #126 (line in Coconut source)
        if self.signSL:  #126 (line in Coconut source)
            return _coconut_tail_call_of(toSignedLog)(self.lnSL)  #126 (line in Coconut source)
        return _nan  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __sin__(self) -> SignedLog:  #128 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.sin(float(self)))  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __cos__(self) -> SignedLog:  #130 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.cos(float(self)))  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __asin__(self) -> SignedLog:  #132 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.asin(float(self)))  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __acos__(self) -> SignedLog:  #134 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.acos(float(self)))  #134 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __atan__(self) -> SignedLog:  #136 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.atan(float(self)))  #136 (line in Coconut source)


    def __sinh__(self) -> SignedLog:  #138 (line in Coconut source)
        return (self.__exp__() - (-self).__exp__()) / 2  #138 (line in Coconut source)


    def __cosh__(self) -> SignedLog:  #140 (line in Coconut source)
        return (self.__exp__() + (-self).__exp__()) / 2  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __asinh__(self) -> SignedLog:  #142 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.asinh(float(self)))  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __acosh__(self) -> SignedLog:  #144 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.acosh(float(self)))  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __atanh__(self) -> SignedLog:  #146 (line in Coconut source)
        return _coconut_tail_call_of(toSignedLog)(_num.atanh(float(self)))  #146 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __isNaN__(self) -> bool:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_math.isnan)(self.lnSL)  #148 (line in Coconut source)


    def __isInfinite__(self) -> bool:  #150 (line in Coconut source)
        return self.lnSL == _math.inf  #150 (line in Coconut source)

    # As a Monoid, it's a sum:


    def __mappend__(self, other: SignedLog) -> SignedLog:  #154 (line in Coconut source)
        return self + other  #154 (line in Coconut source)


    @staticmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __mempty__() -> SignedLog:  #157 (line in Coconut source)
        return _coconut_tail_call_of(SignedLog)(True, -_math.inf)  #157 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #157 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #157 (line in Coconut source)

SLExp = SignedLog  #160 (line in Coconut source)

_NUMBERS = (SignedLog, Log, int, float, Rational)  #162 (line in Coconut source)

_nan = SignedLog(True, _math.nan)  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _exp(x: float) -> float:  #167 (line in Coconut source)
    if x > 709.78:  #167 (line in Coconut source)
        return _math.inf  #167 (line in Coconut source)
    return _coconut_tail_call_of(_math.exp)(x)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exp)  #167 (line in Coconut source)


def _parts(x: SignedLog) -> (_coconut.typing.Tuple[bool, float]):  #170 (line in Coconut source)
    return (x.signSL, x.lnSL)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #170 (line in Coconut source)


def _order(x: SignedLog) -> (_coconut.typing.Tuple[bool, float]):  #173 (line in Coconut source)
    """What orders them: the negative ones with the greatest sizes come first."""  #174 (line in Coconut source)
    return (x.signSL, x.lnSL if x.signSL else -x.lnSL)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_order)  #173 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def toSignedLog(x: _coconut.typing.Union[SignedLog, Log, Rational, float]) -> SignedLog:  #178 (line in Coconut source)
        """
    toSignedLog :: Real a => a -> SignedLog Double
    -- the same number as a SignedLog (Haskell's realToFrac)
    """  #178 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(SignedLog, _coconut.typing.cast(SignedLog, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #184 (line in Coconut source)
            _coconut_case_x_0 = x  #184 (line in Coconut source)
            return _coconut_case_x_0  #184 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Log, _coconut.typing.cast(Log, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #185 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #185 (line in Coconut source)
            _coconut_case_x_1 = x  #185 (line in Coconut source)
            return SignedLog(True, _coconut_case_x_1.ln)  #185 (line in Coconut source)
        if x == 0:  #186 (line in Coconut source)
            return SignedLog(True, -_math.inf)  #186 (line in Coconut source)
        _coconut_where_size_0 = abs(x)  #188 (line in Coconut source)


        return SignedLog(x >= 0, _math.log(_coconut_where_size_0) if _coconut_where_size_0 < _math.inf else _coconut_where_size_0)  # type: ignore  #187 (line in Coconut source)

else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[SignedLog, Log, Rational, float]', "return": 'SignedLog'})  #178 (line in Coconut source)
    def toSignedLog(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """
    toSignedLog :: Real a => a -> SignedLog Double
    -- the same number as a SignedLog (Haskell's realToFrac)
    """  #178 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #178 (line in Coconut source)
        if not _coconut_match_check_0:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SignedLog):  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return x  #184 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Log):  #185 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)
                x = _coconut_match_set_name_x  #185 (line in Coconut source)

                return _coconut_tail_call_of(SignedLog)(True, x.ln)  #185 (line in Coconut source)

        if not _coconut_match_check_0:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)

                return _coconut_tail_call_of(SignedLog)(True, -_math.inf)  #186 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #187 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #187 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  # type: ignore  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #187 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #187 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #187 (line in Coconut source)

                _coconut_where_size_0 = abs(x)  #188 (line in Coconut source)


                return _coconut_tail_call_of(SignedLog)(x >= 0, _math.log(_coconut_where_size_0) if _coconut_where_size_0 < _math.inf else _coconut_where_size_0)  # type: ignore  #187 (line in Coconut source)


        if _coconut_match_check_0 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toSignedLog', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)




__all__ = [  #191 (line in Coconut source)
    "SignedLog",  #192 (line in Coconut source)
    "SLExp",  #193 (line in Coconut source)
    "toSignedLog"]  #194 (line in Coconut source)
