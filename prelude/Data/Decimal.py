#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ca8fe76

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Decimal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Decimal (the Decimal package): decimal numbers that know how many places
they have, as for money.

    from prelude.Data.Decimal import allocate, Decimal, divide, roundTo
    price = Decimal(2, 1999)                 # 19.99
    price * 3                                # 59.97
    str(Decimal(2, 150))                     # "1.50", which is equal to Decimal(1, 15)
    roundTo(1, Decimal(2, 125))              # 1.2: halves go to the even digit
    divide(Decimal(2, 1000), 3)              # [(2, 3.33), (1, 3.34)]: nothing gets lost
    allocate(Decimal(2, 1000), [1, 2, 4])    # [1.43, 2.86, 5.71]

A sum has as many places as whichever number had more, and a product or
quotient as many as it needs, up to 255: 1 / 3 is rounded to that many. In arithmetic
and comparisons, ints, Rationals, and floats can be mixed in. A float counts as the number it's
written as in arithmetic (so 0.1 is a tenth), but not in comparisons.

Haskell's DecimalRaw has a parameter for the type of its int, and decimalConvert
changes that; ints have no limits here, so there's only Decimal.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)
from fractions import Fraction as _Fraction  #24 (line in Coconut source)

from prelude.base.classes import pure  #26 (line in Coconut source)
from prelude.base.classes import seqM  #26 (line in Coconut source)
from prelude.base.do_notation import do  #27 (line in Coconut source)
from prelude.base.num import ExactNumber  #28 (line in Coconut source)
from prelude.base.show import ShowS  #29 (line in Coconut source)
from prelude.base.show import showString  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import either  #30 (line in Coconut source)
from prelude.base.types import error  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import char  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import munch1  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import option  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import pfail  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import satisfy  #31 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import skipSpaces  #31 (line in Coconut source)

_MOST_PLACES = 255  #42 (line in Coconut source)


if TYPE_CHECKING:  # type: ignore  #45 (line in Coconut source)
    class _coconut_data_fields_Decimal(_coconut.data_ops, _coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Decimal", [("decimalPlaces", 'int'), ("decimalMantissa", 'int')])):  # type: ignore  #45 (line in Coconut source)
        pass  # type: ignore  #45 (line in Coconut source)
else:  # type: ignore  #45 (line in Coconut source)
    _coconut_data_fields_Decimal = _coconut.NamedTuple("Decimal", [("decimalPlaces", 'int'), ("decimalMantissa", 'int')])  # type: ignore  #45 (line in Coconut source)
class Decimal(_coconut_data_fields_Decimal, ExactNumber):  # type: ignore  #45 (line in Coconut source)
    """
    data DecimalRaw i = Decimal {decimalPlaces :: Word8, decimalMantissa :: i}
    type Decimal = DecimalRaw Integer
    -- Decimal(places, mantissa) is mantissa / 10^places
    """  #50 (line in Coconut source)

    __slots__ = ()  # type: ignore  #45 (line in Coconut source)
    _coconut_is_data = True  # type: ignore  #45 (line in Coconut source)
    __match_args__ = ('decimalPlaces', 'decimalMantissa')  # type: ignore  #45 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #45 (line in Coconut source)
        decimalPlaces: int  # type: ignore  #45 (line in Coconut source)
        decimalMantissa: int  # type: ignore  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # type: ignore  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # type: ignore  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # type: ignore  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # type: ignore  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # type: ignore  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decimalPlaces, decimalMantissa,) = _coconut.data_field_getters(2)  # type: ignore  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # type: ignore  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  # type: ignore  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  # type: ignore  #45 (line in Coconut source)
        __iter_getitem__ = None  # type: ignore  #45 (line in Coconut source)

    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __fromRational__(x: _Fraction) -> Decimal:  #53 (line in Coconut source)
        return _coconut_tail_call_of(_nearest)(x)  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Decimal, str])]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(readP_to_S)(_decimal(), s)  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #58 (line in Coconut source)
        return _coconut_tail_call_of(showString)(str(self))  #58 (line in Coconut source)


    def __str__(self) -> str:  #60 (line in Coconut source)
        _coconut_where_places_0 = self.decimalPlaces  #64 (line in Coconut source)
        _coconut_where_sign_0 = "-" if self.decimalMantissa < 0 else ""  #65 (line in Coconut source)
        _coconut_where_digits_0 = str(abs(self.decimalMantissa)).rjust(_coconut_where_places_0 + 1, "0")  #66 (line in Coconut source)

        # As a Rational, and other Python numbers:

        return _coconut_where_sign_0 + (  #61 (line in Coconut source)
            _coconut_where_digits_0[:-_coconut_where_places_0] + "." + _coconut_where_digits_0[-_coconut_where_places_0:] if _coconut_where_places_0 else _coconut_where_digits_0)  #62 (line in Coconut source)


    @property  #70 (line in Coconut source)
    def numerator(self) -> int:  #71 (line in Coconut source)
        return _rational(self).numerator  #71 (line in Coconut source)


    @property  #73 (line in Coconut source)
    def denominator(self) -> int:  #74 (line in Coconut source)
        return _rational(self).denominator  #74 (line in Coconut source)


    def __float__(self) -> float:  #76 (line in Coconut source)
        return float(_rational(self))  #76 (line in Coconut source)


    def __bool__(self) -> bool:  #78 (line in Coconut source)
        return self.decimalMantissa != 0  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __trunc__(self) -> int:  #80 (line in Coconut source)
        return _coconut_tail_call_of(_math.trunc)(_rational(self))  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __int__(self) -> int:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_math.trunc)(self)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __floor__(self) -> int:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(_rational(self))  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __ceil__(self) -> int:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_math.ceil)(_rational(self))  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __round__(self, ndigits: _coconut.typing.Optional[int]=None) -> T.Any:  #88 (line in Coconut source)
        if ndigits is None:  #89 (line in Coconut source)
            return round(_rational(self))  #89 (line in Coconut source)
        return _coconut_tail_call_of(roundTo)(ndigits, self)  #89 (line in Coconut source)


    def __hash__(self) -> int:  #91 (line in Coconut source)
        return hash(_rational(self))  #91 (line in Coconut source)

    # Comparisons:


    @_coconut_tco  #95 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #95 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.eq), self, other)  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __ne__(self, other: T.Any) -> bool:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.ne), self, other)  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __lt__(self, other: T.Any) -> bool:  #99 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.lt), self, other)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __le__(self, other: T.Any) -> bool:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.le), self, other)  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __gt__(self, other: T.Any) -> bool:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.gt), self, other)  #103 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __ge__(self, other: T.Any) -> bool:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.ge), self, other)  #105 (line in Coconut source)

    # Arithmetic:


    def __pos__(self) -> Decimal:  #109 (line in Coconut source)
        return self  #109 (line in Coconut source)


    def __neg__(self) -> Decimal:  #111 (line in Coconut source)
        return Decimal(self.decimalPlaces, -self.decimalMantissa)  #111 (line in Coconut source)


    def __abs__(self) -> Decimal:  #113 (line in Coconut source)
        return Decimal(self.decimalPlaces, abs(self.decimalMantissa))  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_plus, self, other)  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_with)(flip(_plus), self, other)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_with)(lambda x, y: _plus(x, -y), self, other)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_with)(  #121 (line in Coconut source)
            lambda x, y: _plus(y, -x), self, other)  #122 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_exactly((_coconut.operator.mul)), self, other)  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_exactly((_coconut.operator.mul)), self, other)  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_exactly((_coconut.operator.truediv)), self, other)  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_with)(  #131 (line in Coconut source)
            flip(_exactly((_coconut.operator.truediv))), self, other)  #132 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __floordiv__(self, other: T.Any) -> T.Any:  #135 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_floored, self, other)  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __rfloordiv__(self, other: T.Any) -> T.Any:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_with)(flip(_floored), self, other)  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __mod__(self, other: T.Any) -> T.Any:  #139 (line in Coconut source)
        return _coconut_tail_call_of(_with)(_exactly((_coconut.operator.mod)), self, other)  #139 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> T.Any:  #141 (line in Coconut source)
        return _coconut_tail_call_of(_with)(flip(_exactly((_coconut.operator.mod))), self, other)  #141 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __pow__(self, n: T.Any) -> T.Any:  #143 (line in Coconut source)
        if (_coconut.isinstance)(n, int):  #144 (line in Coconut source)
            return _coconut_tail_call_of(_nearest)(_rational(self)**n)  #144 (line in Coconut source)
        return float(self)**n  #144 (line in Coconut source)


    def __rpow__(self, x: T.Any) -> T.Any:  #146 (line in Coconut source)
        return x**_rational(self)  #146 (line in Coconut source)

    # Enumerations, which go up by 1, and not past their end:


    def __fromEnum__(self) -> int:  #150 (line in Coconut source)
        return round(self)  #150 (line in Coconut source)


    @staticmethod  #152 (line in Coconut source)
    def __toEnum__(n: int) -> Decimal:  #153 (line in Coconut source)
        return Decimal(0, n)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __enumFrom__(self) -> _coconut.typing.Iterable[Decimal]:  #155 (line in Coconut source)
        return _coconut_tail_call_of(iterate)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), self)  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __enumFromThen__(self, second: Decimal) -> _coconut.typing.Iterable[Decimal]:  #157 (line in Coconut source)
        return _coconut_tail_call_of(iterate)((_coconut_complex_partial(_coconut.operator.add, {1: (second - self)}, 2, ())), self)  #158 (line in Coconut source)


    def __enumFromTo__(self, last: Decimal) -> _coconut.typing.Iterable[Decimal]:  #160 (line in Coconut source)
        return takewhile((_coconut_complex_partial(_coconut.operator.le, {1: last}, 2, ())), self.__enumFrom__())  #161 (line in Coconut source)


    def __enumFromThenTo__(self, second: Decimal, last: Decimal) -> _coconut.typing.Iterable[Decimal]:  #163 (line in Coconut source)
        return takewhile((_coconut_complex_partial(_coconut.operator.le, {1: last}, 2, ())), self.__enumFromThen__(second))  #164 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decimalPlaces', 'decimalMantissa'))  #164 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def _rational(d: Decimal) -> _Fraction:  #167 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(d.decimalMantissa, 10**d.decimalPlaces)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rational)  #167 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _compared(op: _coconut.typing.Callable[[T.Any, T.Any], bool], x: Decimal, y: T.Any) -> T.Any:  #171 (line in Coconut source)
        """op(x, y), for a comparison op."""  #171 (line in Coconut source)

        if _coconut.isinstance(y, Decimal):  #174 (line in Coconut source)
            _coconut_case_y_0 = y  #174 (line in Coconut source)
            return op(_rational(x), _rational(_coconut_case_y_0))  #174 (line in Coconut source)
        _coconut_case_item_0 = y  #175 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #175 (line in Coconut source)
            return op(_rational(x), _coconut_case_y_1)  #175 (line in Coconut source)
        return NotImplemented  #176 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": '_coconut.typing.Callable[[T.Any, T.Any], bool]', "x": 'Decimal', "y": 'T.Any', "return": 'T.Any'})  #171 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """op(x, y), for a comparison op."""  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #174 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #174 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_0  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #174 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, Decimal):  #174 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_2  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                op = _coconut_match_set_name_op  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)
                y = _coconut_match_set_name_y  #174 (line in Coconut source)

                return _coconut_tail_call_of(op)(_rational(x), _rational(y))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #175 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #175 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_3  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #175 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, (int, float, _Fraction)):  #175 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                op = _coconut_match_set_name_op  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)
                y = _coconut_match_set_name_y  #175 (line in Coconut source)

                return _coconut_tail_call_of(op)(_rational(x), y)  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 3:  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)

                return NotImplemented  #176 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




if TYPE_CHECKING:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def _with(op: _coconut.typing.Callable[[Decimal, Decimal], T.Any], x: Decimal, y: T.Any) -> T.Any:  #179 (line in Coconut source)
        """op(x, y), with y as a Decimal."""  #179 (line in Coconut source)

        if _coconut.isinstance(y, Decimal):  #182 (line in Coconut source)
            _coconut_case_y_2 = y  #182 (line in Coconut source)
            return op(x, _coconut_case_y_2)  #182 (line in Coconut source)
        _coconut_case_item_1 = y  #183 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            _coconut_case_y_3 = _coconut_sentinel  #183 (line in Coconut source)
            return op(x, toDecimal(_coconut_case_y_3))  #183 (line in Coconut source)
        return NotImplemented  #184 (line in Coconut source)


else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": '_coconut.typing.Callable[[Decimal, Decimal], T.Any]', "x": 'Decimal', "y": 'T.Any', "return": 'T.Any'})  #179 (line in Coconut source)
    def _with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """op(x, y), with y as a Decimal."""  #179 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #182 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #182 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_6  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #182 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, Decimal):  #182 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                op = _coconut_match_set_name_op  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                y = _coconut_match_set_name_y  #182 (line in Coconut source)

                return _coconut_tail_call_of(op)(x, y)  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #183 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #183 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_9  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #183 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (int, float, _Fraction)):  #183 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                op = _coconut_match_set_name_op  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                y = _coconut_match_set_name_y  #183 (line in Coconut source)

                return _coconut_tail_call_of(op)(x, toDecimal(y))  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3:  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)

                return NotImplemented  #184 (line in Coconut source)



        if _coconut_match_check_1 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




if TYPE_CHECKING:  #187 (line in Coconut source)
    def _plus(x: Decimal, y: Decimal) -> Decimal:  #187 (line in Coconut source)

        if _coconut.isinstance(x, Decimal) and x.decimalMantissa == 0:  #189 (line in Coconut source)
            return y  #189 (line in Coconut source)
        if _coconut.isinstance(y, Decimal) and y.decimalMantissa == 0:  #190 (line in Coconut source)
            return x  #190 (line in Coconut source)
        places = max(x.decimalPlaces, y.decimalPlaces)  #192 (line in Coconut source)
        return Decimal(  #193 (line in Coconut source)
            places,  #194 (line in Coconut source)
            roundTo(places, x).decimalMantissa + roundTo(places, y).decimalMantissa)  #195 (line in Coconut source)


else:  #187 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Decimal', "y": 'Decimal', "return": 'Decimal'})  #187 (line in Coconut source)
    def _plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #187 (line in Coconut source)
        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Decimal):  #189 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Decimal, 'Decimal', 2)  #189 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #189 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[1] == 0):  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                y = _coconut_match_set_name_y  #189 (line in Coconut source)

                return y  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Decimal):  #190 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, Decimal, 'Decimal', 2)  #190 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[1] == 0):  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)

                return x  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #191 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_18  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)
                y = _coconut_match_set_name_y  #191 (line in Coconut source)

                places = max(x.decimalPlaces, y.decimalPlaces)  #192 (line in Coconut source)
                return Decimal(  #193 (line in Coconut source)
                    places,  #194 (line in Coconut source)
                    roundTo(places, x).decimalMantissa + roundTo(places, y).decimalMantissa)  #195 (line in Coconut source)



        if _coconut_match_check_2 is False:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plus', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)




def _exactly(  #199 (line in Coconut source)
    op: _coconut.typing.Callable[[_Fraction, _Fraction], _Fraction]) -> _coconut.typing.Callable[[Decimal, Decimal], Decimal]:  #200 (line in Coconut source)
    return lambda x, y: _nearest(op(_rational(x), _rational(y)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #199 (line in Coconut source)


def _floored(x: Decimal, y: Decimal) -> int:  #205 (line in Coconut source)
    return _rational(x) // _rational(y)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floored)  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _nearest(x: _Fraction) -> Decimal:  #208 (line in Coconut source)
    """The Decimal with no more places than it needs that's closest to x."""  #209 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #210 (line in Coconut source)
        const(normalizeDecimal(realFracToDecimal(_MOST_PLACES, x))),  #211 (line in Coconut source)
        ident,  #212 (line in Coconut source)
        eitherFromRational(x))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nearest)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def toDecimal(x: _coconut.typing.Union[int, float, _Fraction, ExactNumber]) -> Decimal:  #217 (line in Coconut source)
    """
    Haskell's fromInteger, fromRational, and realToFrac: x with as many
    places as it needs. (A Decimal stays as it is.)
    """  #221 (line in Coconut source)
    if (_coconut.isinstance)(x, Decimal):  #222 (line in Coconut source)
        return x  #222 (line in Coconut source)
    return _coconut_tail_call_of(_nearest)(_written(x))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDecimal)  #217 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _written(x: T.Any) -> _Fraction:  #225 (line in Coconut source)
        """A number as a Rational: for a float, the one that it's written as."""  #225 (line in Coconut source)

        if _coconut.isinstance(x, float):  #228 (line in Coconut source)
            _coconut_case_x_0 = x  #228 (line in Coconut source)
            return _Fraction(repr(_coconut_case_x_0))  #228 (line in Coconut source)
        return _Fraction(x)  #229 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_Fraction'})  #225 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """A number as a Rational: for a float, the one that it's written as."""  #225 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_3:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #228 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_19, float):  #228 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_3 = True  #228 (line in Coconut source)
            if _coconut_match_check_3:  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)

                return _coconut_tail_call_of(_Fraction)(repr(x))  #228 (line in Coconut source)

        if not _coconut_match_check_3:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_3 = True  #229 (line in Coconut source)
            if _coconut_match_check_3:  #229 (line in Coconut source)
                x = _coconut_match_set_name_x  #229 (line in Coconut source)

                return _coconut_tail_call_of(_Fraction)(x)  #229 (line in Coconut source)



        if _coconut_match_check_3 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




def realFracToDecimal(places: int, x: _coconut.typing.Union[int, float, _Fraction, ExactNumber]) -> Decimal:  #232 (line in Coconut source)
    """
    realFracToDecimal :: (Integral i, RealFrac r) => Word8 -> r -> DecimalRaw i
    -- x, rounded to a number of places
    """  #236 (line in Coconut source)
    return Decimal(_checked(places), round(_written(x) * 10**places))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realFracToDecimal)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _checked(places: int) -> int:  #240 (line in Coconut source)
    if 0 <= places <= _MOST_PLACES:  #241 (line in Coconut source)
        return places  #241 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #241 (line in Coconut source)
            f"Data.Decimal: a number can have from 0 to {_MOST_PLACES} places, not {places}")  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def roundTo(places: int, d: Decimal) -> Decimal:  #247 (line in Coconut source)
    """
    roundTo :: Integral i => Word8 -> DecimalRaw i -> DecimalRaw i
    -- d with a number of places. If that's fewer than it had, it's rounded to the nearest, and
    -- a half to whichever is even (Bankers' Rounding)
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(roundTo_)(round, places, d)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundTo)  #247 (line in Coconut source)


def roundTo_(func: _coconut.typing.Callable[[_Fraction], int], places: int, d: Decimal) -> Decimal:  #256 (line in Coconut source)
    """
    roundTo' :: Integral i => (Rational -> i) -> Word8 -> DecimalRaw i -> DecimalRaw i
    -- with another way to round, such as floor, ceiling, or truncate
    """  #260 (line in Coconut source)
    return Decimal(_checked(places), func(_rational(d) * 10**places))  #261 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundTo_)  #256 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _coconut_op_U2a_U2e(d: Decimal, x: _coconut.typing.Union[int, float, _Fraction, ExactNumber]) -> Decimal:  #267 (line in Coconut source)
    """
    (*.) :: (Integral i, RealFrac r) => DecimalRaw i -> r -> DecimalRaw i
    -- a product with as many places as d has
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(realFracToDecimal)(d.decimalPlaces, _rational(d) * _written(x))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2e)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def divide(d: Decimal, parts: int) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Decimal])]:  #275 (line in Coconut source)
    """
    divide :: Decimal -> Int -> [(Int, Decimal)]
    -- d in parts that are as equal as they can be, whose sum is d: how many there are of each size
    """  #279 (line in Coconut source)
    _coconut_where_each_0, _coconut_where_rest_0 = divmod(d.decimalMantissa, max(parts, 1))  #285 (line in Coconut source)


    if parts <= 0:  #280 (line in Coconut source)
        return _coconut_tail_call_of(error)("Data.Decimal.divide: Divisor must be > 0.")  #280 (line in Coconut source)
    return [(n, Decimal(d.decimalPlaces, mantissa))  #281 (line in Coconut source)
        for n, mantissa in ((parts - _coconut_where_rest_0, _coconut_where_each_0), (_coconut_where_rest_0, _coconut_where_each_0 + 1))  #282 (line in Coconut source)
        if n]  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(divide)  #275 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def allocate(d: Decimal, shares: _coconut.typing.Iterable[int]) -> _coconut.typing.Sequence[Decimal]:  #288 (line in Coconut source)
    """
    allocate :: Decimal -> [Integer] -> [Decimal]
    -- d in parts that are in proportion to some numbers, and whose sum is d
    """  #292 (line in Coconut source)
    _coconut_where_listed_0 = list(shares)  #297 (line in Coconut source)
    _coconut_where_total_0 = sum(_coconut_where_listed_0)  #298 (line in Coconut source)
    _coconut_where_left_0 = scan(_without, _coconut_where_listed_0, (d.decimalMantissa, _coconut_where_total_0))  #299 (line in Coconut source)


    if not _coconut_where_total_0:  #293 (line in Coconut source)
        return _coconut_tail_call_of(error)("Data.Decimal.allocate: allocation list must not sum to zero.")  #293 (line in Coconut source)
    return [Decimal(d.decimalPlaces, before - after)  #294 (line in Coconut source)
        for (before, _), (after, _) in windowsof(2, _coconut_where_left_0)]  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #288 (line in Coconut source)


def _without(left: (_coconut.typing.Tuple[int, int]), share: int) -> (_coconut.typing.Tuple[int, int]):  #302 (line in Coconut source)
    """What's left of a mantissa, and of the total of the shares, after one of them."""  #303 (line in Coconut source)
    _coconut_where_mantissa_0, _coconut_where_total_1 = left  #308 (line in Coconut source)


    return (  #304 (line in Coconut source)
        _coconut_where_mantissa_0 - (round(_Fraction(_coconut_where_mantissa_0 * share, _coconut_where_total_1)) if _coconut_where_total_1 else 0),  #305 (line in Coconut source)
        _coconut_where_total_1 - share)  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #302 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def eitherFromRational(x: _Fraction) -> Either[str, Decimal]:  #311 (line in Coconut source)
    """
    eitherFromRational :: Integral i => Rational -> Either String (DecimalRaw i)
    -- Left if x would need more than 255 places
    """  #315 (line in Coconut source)
    _coconut_where_twos_0, _coconut_where_odd_0 = _times_divided(2, x.denominator)  #323 (line in Coconut source)
    _coconut_where_fives_0, _coconut_where_rest_1 = _times_divided(5, _coconut_where_odd_0)  #324 (line in Coconut source)
    _coconut_where_places_1 = max(_coconut_where_twos_0, _coconut_where_fives_0)  #325 (line in Coconut source)


    if _coconut_where_rest_1 != 1:  #317 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{x} has no decimal denominator")  #317 (line in Coconut source)
    if _coconut_where_places_1 > _MOST_PLACES:  #320 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #318 (line in Coconut source)
                f"{_coconut_where_places_1} is too big ten power to represent as Decimal")  #319 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Decimal(_coconut_where_places_1, x.numerator * (10**_coconut_where_places_1 // x.denominator)))  #321 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherFromRational)  #311 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _times_divided(d: int, n: int, times: int=0) -> (_coconut.typing.Tuple[int, int]):  #328 (line in Coconut source)
    """How many times d divides n, and what's left then."""  #329 (line in Coconut source)
    while True:  #328 (line in Coconut source)
        if n % d:  #330 (line in Coconut source)
            return (times, n)  #330 (line in Coconut source)
        try:  #330 (line in Coconut source)
            _coconut_tre_check_0 = _times_divided is _coconut_recursive_func_0  #330 (line in Coconut source)
        except _coconut.NameError:  #330 (line in Coconut source)
            _coconut_tre_check_0 = False  #330 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #330 (line in Coconut source)
            (d, n, times,) = (d, n // d, times + 1,)  #330 (line in Coconut source)
            continue  #330 (line in Coconut source)
        else:  #330 (line in Coconut source)
            return _coconut_tail_call_of(_times_divided)(d, n // d, times + 1)  #330 (line in Coconut source)
        return None  #328 (line in Coconut source)


_coconut_recursive_func_0 = _times_divided  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_divided)  #328 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def normalizeDecimal(d: Decimal) -> Decimal:  #333 (line in Coconut source)
    """
    normalizeDecimal :: Integral i => DecimalRaw i -> DecimalRaw i
    -- d with as few places as it needs
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, eitherFromRational(_rational(d)))  #338 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeDecimal)  #333 (line in Coconut source)


_sign = option("+", satisfy(_coconut_complex_partial((_coconut_in), {1: "+-"}, 2, ())))  #344 (line in Coconut source)


def _signed(sign: str, digits: str) -> int:  #347 (line in Coconut source)
    return int(sign + digits)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #347 (line in Coconut source)


@do  #350 (line in Coconut source)
@_coconut_lazy_annotated  #351 (line in Coconut source)
async def _decimal() -> ReadP[Decimal]:  #351 (line in Coconut source)
    await skipSpaces  #352 (line in Coconut source)
    sign = await _sign  #353 (line in Coconut source)
    whole = await munch1(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")))  #354 (line in Coconut source)
    part = await option("", (seqM)(char("."), munch1(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")))))  #355 (line in Coconut source)
    power = await option(0, _power())  #356 (line in Coconut source)
    places = len(part) - power  #357 (line in Coconut source)
    mantissa = _signed(sign, whole + part)  #358 (line in Coconut source)
    return (  #359 (line in Coconut source)
        pure(Decimal(0, mantissa * 10**(-places))) if places < 0  #360 (line in Coconut source)
        else pure(Decimal(places, mantissa)) if places <= _MOST_PLACES  #361 (line in Coconut source)
        else pfail)  #362 (line in Coconut source)



@do  #366 (line in Coconut source)
@_coconut_lazy_annotated  #367 (line in Coconut source)
async def _power() -> ReadP[int]:  #367 (line in Coconut source)
    await satisfy(_coconut_complex_partial((_coconut_in), {1: "eE"}, 2, ()))  #368 (line in Coconut source)
    sign = await _sign  #369 (line in Coconut source)
    return munch1(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit"))).__fmap__(_coconut_partial(_signed, sign))  #370 (line in Coconut source)



__all__ = [  #373 (line in Coconut source)
    "Decimal",  #374 (line in Coconut source)
    "toDecimal",  #375 (line in Coconut source)
    "realFracToDecimal", "_coconut_op_U2a_U2e",  #376 (line in Coconut source)
    "divide",  #378 (line in Coconut source)
    "allocate",  #379 (line in Coconut source)
    "eitherFromRational",  #380 (line in Coconut source)
    "normalizeDecimal",  #381 (line in Coconut source)
    "roundTo",  #382 (line in Coconut source)
    "roundTo_"]  #383 (line in Coconut source)
