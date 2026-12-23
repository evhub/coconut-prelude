#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d3da110

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Data/Scientific.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Scientific (the scientific package): exact decimal numbers, stored in
scientific notation as a coefficient and an exponent of 10.

    price = read("19.99", Scientific)
    price * 3 == read("59.97", Scientific)
    price == scientific(1999, -2)
    show(scientific(6022, 20)) == "6.022e23"

They're for reading and writing numbers without rounding them, however large
or precise they are. scientific(1, 10**9) takes no more space than
scientific(1, 0), and comparing it to something doesn't need any more; but
converting it to an int or to a Rational does, so check numbers that come from
someone else with toBoundedInteger or toBoundedRealFloat first.

In arithmetic, ints and floats can be mixed in, and a float counts as the
number it's written as (so 0.1 is a tenth). Arithmetic with a Rational gives a
Rational. Dividing raises an ErrorCall if the result's decimal expansion never
ends, as 1/3's doesn't.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import math as _math  #22 (line in Coconut source)
import re as _re  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #24 (line in Coconut source)
from sys import float_info as _float_info  #25 (line in Coconut source)
from sys import hash_info as _hash_info  #25 (line in Coconut source)
from fractions import Fraction as _Fraction  #26 (line in Coconut source)

from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import liftA2  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.classes import seqAr  #28 (line in Coconut source)
from prelude.base.do_notation import do  #29 (line in Coconut source)
from prelude.base.enum import maxBound  #30 (line in Coconut source)
from prelude.base.enum import minBound  #30 (line in Coconut source)
from prelude.base.num import ExactNumber  #31 (line in Coconut source)
from prelude.base.read import readParen  #32 (line in Coconut source)
from prelude.base.show import showParen  #33 (line in Coconut source)
from prelude.base.show import showString  #33 (line in Coconut source)
from prelude.base.show import ShowS  #33 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import Nothing  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.base.types import Either  #34 (line in Coconut source)
from prelude.base.types import Left  #34 (line in Coconut source)
from prelude.base.types import Right  #34 (line in Coconut source)
from prelude.base.types import either  #34 (line in Coconut source)
from prelude.base.types import error  #34 (line in Coconut source)
from prelude.base.types import maybe  #34 (line in Coconut source)
from prelude.Data.Int import FixedInt  #35 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import FPFormat  #36 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Exponent  #36 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Fixed  #36 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Generic  #36 (line in Coconut source)
from prelude.Numeric import floatToDigits  #37 (line in Coconut source)
from prelude.Numeric import _fmt_exponent  #37 (line in Coconut source)
from prelude.Numeric import _fmt_fixed  #37 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #38 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import char  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import leftChoice  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import munch1  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import option  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import satisfy  #39 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import skipSpaces  #39 (line in Coconut source)

# Python's round, which isn't the prelude's
_pyround: T.Any = round  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


if TYPE_CHECKING:  # type: ignore  #55 (line in Coconut source)
    class _coconut_data_fields_Scientific(_coconut.data_ops, _coconut.typing.NamedTuple("Scientific", [("coefficient", 'int'), ("base10Exponent", 'int')])):  # type: ignore  #55 (line in Coconut source)
        pass  # type: ignore  #55 (line in Coconut source)
else:  # type: ignore  #55 (line in Coconut source)
    _coconut_data_fields_Scientific = _coconut.typing.NamedTuple("Scientific", [("coefficient", 'int'), ("base10Exponent", 'int')])  # type: ignore  #55 (line in Coconut source)
@derive_data_methods  #54 (line in Coconut source)
class Scientific(_coconut_data_fields_Scientific, ExactNumber):  # type: ignore  #55 (line in Coconut source)
    """
    data Scientific
    -- Scientific(c, e) is c * 10^e; e can be left out if it's 0
    """  #59 (line in Coconut source)

    __slots__ = ()  # type: ignore  #55 (line in Coconut source)
    _coconut_is_data = True  # type: ignore  #55 (line in Coconut source)
    __match_args__ = ('coefficient', 'base10Exponent')  # type: ignore  #55 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #55 (line in Coconut source)
        coefficient: int  # type: ignore  #55 (line in Coconut source)
        base10Exponent: int  # type: ignore  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # type: ignore  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # type: ignore  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # type: ignore  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # type: ignore  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # type: ignore  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (coefficient, base10Exponent,) = _coconut.data_field_getters(2)  # type: ignore  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # type: ignore  #55 (line in Coconut source)
    def __new__(cls, coefficient: int, base10Exponent: int=0):  # type: ignore  #55 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (coefficient, base10Exponent))  # type: ignore  #55 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #55 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  # type: ignore  #55 (line in Coconut source)
        _field_defaults = {"base10Exponent": __new__.__defaults__[0]}  # type: ignore  #55 (line in Coconut source)

    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __fromRational__(x: _Fraction) -> Scientific:  #62 (line in Coconut source)
        return _coconut_tail_call_of(_from_rational)(x)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Scientific, str])]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(s)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #67 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 6 and self.coefficient < 0, showString(str(self)))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __str__(self) -> str:  #70 (line in Coconut source)
        return _coconut_tail_call_of(formatScientific)(Generic(), nothing, self)  #70 (line in Coconut source)

# As a Rational, and other Python numbers:


    @property  #74 (line in Coconut source)
    def numerator(self) -> int:  #75 (line in Coconut source)
        return _Fraction(*_ratio(self)).numerator  #75 (line in Coconut source)


    @property  #77 (line in Coconut source)
    def denominator(self) -> int:  #78 (line in Coconut source)
        return _Fraction(*_ratio(self)).denominator  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __float__(self) -> float:  #80 (line in Coconut source)
        return _coconut_tail_call_of(toRealFloat)(self)  #80 (line in Coconut source)


    def __bool__(self) -> bool:  #82 (line in Coconut source)
        return self.coefficient != 0  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __trunc__(self) -> int:  #84 (line in Coconut source)
        if self.coefficient < 0:  #84 (line in Coconut source)
            return -_math.floor(-self)  #84 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(self)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __int__(self) -> int:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_math.trunc)(self)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __floor__(self) -> int:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_floor)(self)  #88 (line in Coconut source)


    def __ceil__(self) -> int:  #90 (line in Coconut source)
        return -_math.floor(-self)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __round__(self, ndigits: _coconut.typing.Optional[int]=None) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_round_to)(self, ndigits)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __hash__(self) -> int:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_hash)(self)  #94 (line in Coconut source)

# Comparisons:


    @_coconut_tco  #98 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.eq), self, other)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __ne__(self, other: T.Any) -> bool:  #100 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.ne), self, other)  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __lt__(self, other: T.Any) -> bool:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.lt), self, other)  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __le__(self, other: T.Any) -> bool:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.le), self, other)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __gt__(self, other: T.Any) -> bool:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.gt), self, other)  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __ge__(self, other: T.Any) -> bool:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.ge), self, other)  #108 (line in Coconut source)

# Arithmetic:


    def __pos__(self) -> Scientific:  #112 (line in Coconut source)
        return self  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __neg__(self) -> Scientific:  #114 (line in Coconut source)
        return _coconut_tail_call_of(Scientific)(-self.coefficient, self.base10Exponent)  #114 (line in Coconut source)


    def __abs__(self) -> Scientific:  #116 (line in Coconut source)
        return -self if self.coefficient < 0 else self  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #118 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_plus, (_coconut.operator.add), self, other)  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #120 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_plus, (_coconut.operator.add), other, self)  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_minus, (_coconut_minus), self, other)  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_minus, (_coconut_minus), other, self)  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #126 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_times, (_coconut.operator.mul), self, other)  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_times, (_coconut.operator.mul), other, self)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #130 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_divided, (_coconut.operator.truediv), self, other)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_divided, (_coconut.operator.truediv), other, self)  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __floordiv__(self, other: T.Any) -> T.Any:  #134 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_quotient, (_coconut.operator.floordiv), self, other)  #134 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __rfloordiv__(self, other: T.Any) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_quotient, (_coconut.operator.floordiv), other, self)  #136 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def __mod__(self, other: T.Any) -> T.Any:  #138 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_modulo, (_coconut.operator.mod), self, other)  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> T.Any:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_modulo, (_coconut.operator.mod), other, self)  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __pow__(self, n: T.Any) -> T.Any:  #142 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, n)  #142 (line in Coconut source)


    def __rpow__(self, x: T.Any) -> T.Any:  #144 (line in Coconut source)
        return x**_Fraction(self)  #144 (line in Coconut source)


#: scientific :: Integer -> Int -> Scientific
#: -- scientific(c, e) is c * 10^e

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('coefficient', 'base10Exponent'))  #144 (line in Coconut source)

scientific = Scientific  #149 (line in Coconut source)


# Sizes and signs, which don't need 10^e to be worked out:


def _log10(n: int) -> int:  #155 (line in Coconut source)
    """The floor of log10(n), for n > 0."""  #156 (line in Coconut source)
    _coconut_where_guess_0 = int(n.bit_length() * 0.30102999566398120)  #158 (line in Coconut source)


    return _coconut_where_guess_0 if 10**_coconut_where_guess_0 <= n else _coconut_where_guess_0 - 1  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log10)  #155 (line in Coconut source)


def _sign(x: Scientific) -> int:  #161 (line in Coconut source)
    return (x.coefficient > 0) - (x.coefficient < 0)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #161 (line in Coconut source)


def _magnitude(x: Scientific) -> int:  #164 (line in Coconut source)
    """The exponent that x (which isn't 0) has in scientific notation."""  #165 (line in Coconut source)
    return _log10(abs(x.coefficient)) + x.base10Exponent  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_magnitude)  #164 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _stripped(c: int, e: int) -> Scientific:  #169 (line in Coconut source)
    while True:  #169 (line in Coconut source)
        if c % 10 != 0:  #170 (line in Coconut source)
            return _coconut_tail_call_of(Scientific)(c, e)  #171 (line in Coconut source)
        try:  #172 (line in Coconut source)
            _coconut_tre_check_0 = _stripped is _coconut_recursive_func_0  #172 (line in Coconut source)
        except _coconut.NameError:  #172 (line in Coconut source)
            _coconut_tre_check_0 = False  #172 (line in Coconut source)
        if _coconut_tre_check_0:  #172 (line in Coconut source)
            (c, e,) = (c // 10, e + 1,)  #172 (line in Coconut source)
            continue  #172 (line in Coconut source)
        else:  #172 (line in Coconut source)
            return _coconut_tail_call_of(_stripped)(c // 10, e + 1)  #172 (line in Coconut source)
        return None  #169 (line in Coconut source)


_coconut_recursive_func_0 = _stripped  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stripped)  #169 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def normalize(x: Scientific) -> Scientific:  #175 (line in Coconut source)
    """
    normalize :: Scientific -> Scientific
    -- the same number with the smallest coefficient: one that's not a
    --  multiple of 10 (or 0)
    """  #180 (line in Coconut source)
    if x.coefficient:  #181 (line in Coconut source)
        return _coconut_tail_call_of(_stripped)(x.coefficient, x.base10Exponent)  #181 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(0)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #175 (line in Coconut source)


def _hash(x: Scientific) -> int:  #184 (line in Coconut source)
    """The hash that Python gives an equal int or Fraction, found without working it out."""  #185 (line in Coconut source)
    prime = _hash_info.modulus  #186 (line in Coconut source)
    size = abs(x.coefficient) * pow(10, x.base10Exponent, prime) % prime  #187 (line in Coconut source)
    return hash(size if x.coefficient >= 0 else -size)  #188 (line in Coconut source)


# Comparing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash)  #184 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    def _difference(x: Scientific, y: Scientific) -> int:  #194 (line in Coconut source)
        """A number with the same sign as x - y."""  #194 (line in Coconut source)

        if _sign(x) != _sign(y) or not x:  #197 (line in Coconut source)
            return _sign(x) - _sign(y)  #197 (line in Coconut source)
        _coconut_case_x_0 = _coconut_case_y_0 = _coconut_sentinel  #198 (line in Coconut source)
        if _magnitude(_coconut_case_x_0) != _magnitude(_coconut_case_y_0):  #198 (line in Coconut source)
            return _sign(_coconut_case_x_0) * (_magnitude(_coconut_case_x_0) - _magnitude(_coconut_case_y_0))  #198 (line in Coconut source)
        _coconut_case_x_1 = _coconut_case_y_1 = _coconut_sentinel  #199 (line in Coconut source)
        return _minus(_coconut_case_x_1, _coconut_case_y_1).coefficient  #199 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Scientific', "y": 'Scientific', "return": 'int'})  #194 (line in Coconut source)
    def _difference(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """A number with the same sign as x - y."""  #194 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_0:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #197 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #197 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #197 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_match_check_0:  #197 (line in Coconut source)
                x = _coconut_match_set_name_x  #197 (line in Coconut source)
                y = _coconut_match_set_name_y  #197 (line in Coconut source)
                if _sign(x) != _sign(y) or not x:  #197 (line in Coconut source)

                    return _sign(x) - _sign(y)  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_0 = False  #197 (line in Coconut source)

        if not _coconut_match_check_0:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #198 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #198 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_match_check_0:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)
                y = _coconut_match_set_name_y  #198 (line in Coconut source)
                if _magnitude(x) != _magnitude(y):  #198 (line in Coconut source)

                    return _sign(x) * (_magnitude(x) - _magnitude(y))  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_0 = False  #198 (line in Coconut source)

        if not _coconut_match_check_0:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #199 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #199 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_match_check_0:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)
                y = _coconut_match_set_name_y  #199 (line in Coconut source)

                return _minus(x, y).coefficient  #199 (line in Coconut source)



        if _coconut_match_check_0 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _difference:', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _compared(op: _coconut.typing.Callable[[T.Any, T.Any], bool], x: Scientific, y: T.Any) -> T.Any:  #202 (line in Coconut source)
        """op(x, y), for a comparison op. Like Python's other exact numbers, x is compared to a float's exact value."""  #202 (line in Coconut source)

        if _coconut.isinstance(y, Scientific):  #205 (line in Coconut source)
            _coconut_case_y_2 = y  #205 (line in Coconut source)
            return op(_difference(x, _coconut_case_y_2), 0)  #205 (line in Coconut source)
        if _coconut.isinstance(y, int):  #206 (line in Coconut source)
            _coconut_case_y_3 = y  #206 (line in Coconut source)
            return op(_difference(x, Scientific(_coconut_case_y_3)), 0)  #206 (line in Coconut source)
        _coconut_case_item_0 = y  #207 (line in Coconut source)
        if _coconut.bool():  #207 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, float)  #207 (line in Coconut source)
            _coconut_case_y_4 = _coconut_case_item_0  #207 (line in Coconut source)
            if not _math.isfinite(_coconut_case_y_4):  #207 (line in Coconut source)
                return op(0.0, _coconut_case_y_4)  #207 (line in Coconut source)
        if _coconut.isinstance(y, float):  #208 (line in Coconut source)
            _coconut_case_y_5 = _coconut_sentinel  #208 (line in Coconut source)
            return op(_difference(x, _from_rational(_Fraction(_coconut_case_y_5))), 0)  #208 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_0):  #209 (line in Coconut source)
            _coconut_case_y_6 = _coconut_sentinel  #209 (line in Coconut source)
            return op(_Fraction(x), _coconut_case_y_6)  #209 (line in Coconut source)
        return NotImplemented  #210 (line in Coconut source)


# Arithmetic:


else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": '_coconut.typing.Callable[[T.Any, T.Any], bool]', "x": 'Scientific', "y": 'T.Any', "return": 'T.Any'})  #203 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)
        """op(x, y), for a comparison op. Like Python's other exact numbers, x is compared to a float's exact value."""  #202 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_1:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #205 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #205 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_6  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #205 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Scientific):  #205 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                op = _coconut_match_set_name_op  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)
                y = _coconut_match_set_name_y  #205 (line in Coconut source)

                return _coconut_tail_call_of(op)(_difference(x, y), 0)  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #206 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #206 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_9  #206 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #206 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, int):  #206 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)
                op = _coconut_match_set_name_op  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)
                y = _coconut_match_set_name_y  #206 (line in Coconut source)

                return _coconut_tail_call_of(op)(_difference(x, Scientific(y)), 0)  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("op" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_args[0]  #207 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #207 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, float):  #207 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                op = _coconut_match_set_name_op  #207 (line in Coconut source)
                y = _coconut_match_set_name_y  #207 (line in Coconut source)
                if not _math.isfinite(y):  #207 (line in Coconut source)

                    return _coconut_tail_call_of(op)(0.0, y)  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_1 = False  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #208 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #208 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #208 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_13  #208 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #208 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, float):  #208 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                op = _coconut_match_set_name_op  #208 (line in Coconut source)
                x = _coconut_match_set_name_x  #208 (line in Coconut source)
                y = _coconut_match_set_name_y  #208 (line in Coconut source)

                return _coconut_tail_call_of(op)(_difference(x, _from_rational(_Fraction(y))), 0)  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #209 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #209 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #209 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_16  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #209 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, _Fraction):  #209 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_18  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                op = _coconut_match_set_name_op  #209 (line in Coconut source)
                x = _coconut_match_set_name_x  #209 (line in Coconut source)
                y = _coconut_match_set_name_y  #209 (line in Coconut source)

                return _coconut_tail_call_of(op)(_Fraction(x), y)  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 3:  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)

                return NotImplemented  #210 (line in Coconut source)






        if _coconut_match_check_1 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared:', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _arithmetic(exact: _coconut.typing.Callable[[Scientific, Scientific], T.Any], op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #216 (line in Coconut source)
        """exact(x, y) if both can be Scientific, or op(x, y) if one of them is a Rational."""  #216 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #219 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #219 (line in Coconut source)
            _coconut_case_x_2 = x  #219 (line in Coconut source)
            return op(_coconut_case_x_2, _Fraction(y))  #219 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #220 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_2):  #220 (line in Coconut source)
            _coconut_case_y_7 = y  #220 (line in Coconut source)
            return op(_Fraction(x), _coconut_case_y_7)  #220 (line in Coconut source)
        _coconut_case_item_1 = x  #221 (line in Coconut source)
        _coconut_case_item_2 = y  #221 (line in Coconut source)
        if _coconut.bool():  #221 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_y_8 = _coconut_sentinel  #221 (line in Coconut source)
            return exact(_as_scientific(_coconut_case_x_3), _as_scientific(_coconut_case_y_8))  #222 (line in Coconut source)
        return NotImplemented  #223 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 exact, op, x, y', {"exact": '_coconut.typing.Callable[[Scientific, Scientific], T.Any]', "op": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #217 (line in Coconut source)
    def _arithmetic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """exact(x, y) if both can be Scientific, or op(x, y) if one of them is a Rational."""  #216 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_2:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("op")  #219 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #219 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_19  #219 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_21  #219 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _Fraction):  #219 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_2 = True  #219 (line in Coconut source)
            if _coconut_match_check_2:  #219 (line in Coconut source)
                op = _coconut_match_set_name_op  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)
                y = _coconut_match_set_name_y  #219 (line in Coconut source)

                return _coconut_tail_call_of(op)(x, _Fraction(y))  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("op")  #220 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #220 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_22  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #220 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, _Fraction):  #220 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_24  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_2 = True  #220 (line in Coconut source)
            if _coconut_match_check_2:  #220 (line in Coconut source)
                op = _coconut_match_set_name_op  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)
                y = _coconut_match_set_name_y  #220 (line in Coconut source)

                return _coconut_tail_call_of(op)(_Fraction(x), y)  #220 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("exact" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_set_name_exact = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #221 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #221 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, (Scientific, int, float)):  #221 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #221 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, (Scientific, int, float)):  #221 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_26  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                exact = _coconut_match_set_name_exact  #221 (line in Coconut source)
                x = _coconut_match_set_name_x  #221 (line in Coconut source)
                y = _coconut_match_set_name_y  #221 (line in Coconut source)

                return _coconut_tail_call_of(exact)(_as_scientific(x), _as_scientific(y))  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 4:  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)

                return NotImplemented  #223 (line in Coconut source)



        if _coconut_match_check_2 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arithmetic:', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def _as_scientific(x: _coconut.typing.Union[Scientific, int, float]) -> Scientific:  #226 (line in Coconut source)

        if _coconut.isinstance(x, Scientific):  #228 (line in Coconut source)
            _coconut_case_x_4 = x  #228 (line in Coconut source)
            return _coconut_case_x_4  #228 (line in Coconut source)
        if _coconut.isinstance(x, int):  #229 (line in Coconut source)
            _coconut_case_x_5 = x  #229 (line in Coconut source)
            return Scientific(int(_coconut_case_x_5))  #229 (line in Coconut source)
        return fromFloatDigits(x)  #230 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Scientific, int, float]', "return": 'Scientific'})  #227 (line in Coconut source)
    def _as_scientific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_3:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #228 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, Scientific):  #228 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_3 = True  #228 (line in Coconut source)
            if _coconut_match_check_3:  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)

                return x  #228 (line in Coconut source)

        if not _coconut_match_check_3:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, int):  #229 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #229 (line in Coconut source)
                    if not _coconut_match_kwargs:  #229 (line in Coconut source)
                        _coconut_match_check_3 = True  #229 (line in Coconut source)
            if _coconut_match_check_3:  #229 (line in Coconut source)
                x = _coconut_match_set_name_x  #229 (line in Coconut source)

                return _coconut_tail_call_of(Scientific)(int(x))  #229 (line in Coconut source)

        if not _coconut_match_check_3:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #230 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_3 = True  #230 (line in Coconut source)
            if _coconut_match_check_3:  #230 (line in Coconut source)
                x = _coconut_match_set_name_x  #230 (line in Coconut source)

                return _coconut_tail_call_of(fromFloatDigits)(x)  #230 (line in Coconut source)



        if _coconut_match_check_3 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_scientific:', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




def _aligned(x: Scientific, y: Scientific) -> (_coconut.typing.Tuple[int, int, int]):  #233 (line in Coconut source)
    """x's and y's coefficients when they both have the smaller of their exponents, and that exponent."""  #234 (line in Coconut source)
    _coconut_where_e_0 = min(x.base10Exponent, y.base10Exponent)  #236 (line in Coconut source)


    return (x.coefficient * 10**(x.base10Exponent - _coconut_where_e_0), y.coefficient * 10**(y.base10Exponent - _coconut_where_e_0), _coconut_where_e_0)  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aligned)  #233 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _plus(x: Scientific, y: Scientific) -> Scientific:  #239 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_b_0, _coconut_where_e_1 = _aligned(x, y)  #241 (line in Coconut source)


    return _coconut_tail_call_of(Scientific)(_coconut_where_a_0 + _coconut_where_b_0, _coconut_where_e_1)  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #239 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _minus(x: Scientific, y: Scientific) -> Scientific:  #244 (line in Coconut source)
    return _coconut_tail_call_of(_plus)(x, -y)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minus)  #244 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _times(x: Scientific, y: Scientific) -> Scientific:  #247 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(x.coefficient * y.coefficient, x.base10Exponent + y.base10Exponent)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #247 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _divided(x: Scientific, y: Scientific) -> Scientific:  #251 (line in Coconut source)
    _coconut_where_q_0 = _from_rational(_Fraction(x.coefficient, y.coefficient))  #253 (line in Coconut source)


    return _coconut_tail_call_of(Scientific)(_coconut_where_q_0.coefficient, _coconut_where_q_0.base10Exponent + x.base10Exponent - y.base10Exponent)  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #251 (line in Coconut source)


def _quotient(x: Scientific, y: Scientific) -> int:  #256 (line in Coconut source)
    _coconut_where_a_1, _coconut_where_b_1, _coconut_where___0 = _aligned(x, y)  #258 (line in Coconut source)


    return _coconut_where_a_1 // _coconut_where_b_1  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotient)  #256 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _modulo(x: Scientific, y: Scientific) -> Scientific:  #261 (line in Coconut source)
    _coconut_where_a_2, _coconut_where_b_2, _coconut_where_e_2 = _aligned(x, y)  #263 (line in Coconut source)


    return _coconut_tail_call_of(Scientific)(_coconut_where_a_2 % _coconut_where_b_2, _coconut_where_e_2)  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modulo)  #261 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _power(x: Scientific, n: T.Any) -> T.Any:  #266 (line in Coconut source)

        _coconut_case_item_3 = n  #268 (line in Coconut source)
        if _coconut.isinstance(x, Scientific) and _coconut.bool():  #268 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, int)  #268 (line in Coconut source)
            c = x.coefficient  #268 (line in Coconut source)
            e = x.base10Exponent  #268 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_3  #268 (line in Coconut source)
            if _coconut_case_n_0 >= 0:  #268 (line in Coconut source)
                return Scientific(c**_coconut_case_n_0, e * _coconut_case_n_0)  #268 (line in Coconut source)
        if _coconut.isinstance(n, int):  #269 (line in Coconut source)
            _coconut_case_n_1 = n  #269 (line in Coconut source)
            return 1 / x**-_coconut_case_n_1  #269 (line in Coconut source)
        return float(x)**n  #270 (line in Coconut source)


# Rounding:


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'Scientific', "n": 'T.Any', "return": 'T.Any'})  #267 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_4:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Scientific):  #268 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_30, Scientific, 'Scientific', 2)  #268 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_32[0]  #268 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[1]  #268 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_31, int):  #268 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_31  #268 (line in Coconut source)
                            if not _coconut_match_kwargs:  #268 (line in Coconut source)
                                _coconut_match_check_4 = True  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)
                c = _coconut_match_set_name_c  #268 (line in Coconut source)
                e = _coconut_match_set_name_e  #268 (line in Coconut source)
                n = _coconut_match_set_name_n  #268 (line in Coconut source)
                if n >= 0:  #268 (line in Coconut source)

                    return _coconut_tail_call_of(Scientific)(c**n, e * n)  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_4 = False  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #269 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #269 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #269 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, int):  #269 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_34  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                x = _coconut_match_set_name_x  #269 (line in Coconut source)
                n = _coconut_match_set_name_n  #269 (line in Coconut source)

                return 1 / x**-n  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #270 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #270 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_36  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
                n = _coconut_match_set_name_n  #270 (line in Coconut source)

                return float(x)**n  #270 (line in Coconut source)






        if _coconut_match_check_4 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




if TYPE_CHECKING:  #276 (line in Coconut source)
    def _floor(x: Scientific) -> int:  #276 (line in Coconut source)

        if _coconut.isinstance(x, Scientific):  #278 (line in Coconut source)
            _coconut_case_c_0 = x.coefficient  #278 (line in Coconut source)
            _coconut_case_e_0 = x.base10Exponent  #278 (line in Coconut source)
            if _coconut_case_e_0 >= 0:  #278 (line in Coconut source)
                return _coconut_case_c_0 * 10**_coconut_case_e_0  #278 (line in Coconut source)
# (don't work out 10^-e if x is tiny)
        if not x or _magnitude(x) < 0:  #280 (line in Coconut source)
            return min(_sign(x), 0)  #280 (line in Coconut source)
        if _coconut.isinstance(x, Scientific):  #281 (line in Coconut source)
            _coconut_case_c_1 = x.coefficient  #281 (line in Coconut source)
            _coconut_case_e_1 = x.base10Exponent  #281 (line in Coconut source)
            return _coconut_case_c_1 // 10**-_coconut_case_e_1  #281 (line in Coconut source)


        raise _coconut.NotImplementedError  #276 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(x: Scientific) -> None:  #276 (line in Coconut source)
        if _coconut.isinstance(x, Scientific):  #276 (line in Coconut source)
            pass  #276 (line in Coconut source)
        else:  #276 (line in Coconut source)
            _coconut.match_must_be_total(x)  #276 (line in Coconut source)

else:  #276 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Scientific', "return": 'int'})  #276 (line in Coconut source)
    def _floor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #276 (line in Coconut source)
        if not _coconut_match_check_5:  #278 (line in Coconut source)
            if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Scientific):  #278 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, Scientific, 'Scientific', 2)  #278 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_38[0]  #278 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_38[1]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_5 = True  #278 (line in Coconut source)
            if _coconut_match_check_5:  #278 (line in Coconut source)
                c = _coconut_match_set_name_c  #278 (line in Coconut source)
                e = _coconut_match_set_name_e  #278 (line in Coconut source)
                if e >= 0:  #278 (line in Coconut source)

                    return c * 10**e  #278 (line in Coconut source)

                else:  #278 (line in Coconut source)
                    _coconut_match_check_5 = False  #278 (line in Coconut source)

        if not _coconut_match_check_5:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_5 = True  #280 (line in Coconut source)
            if _coconut_match_check_5:  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)
                if not x or _magnitude(x) < 0:  #280 (line in Coconut source)

                    return min(_sign(x), 0)  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_5 = False  #280 (line in Coconut source)

        if not _coconut_match_check_5:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Scientific):  #281 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Scientific, 'Scientific', 2)  #281 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_41[0]  #281 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_41[1]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_5 = True  #281 (line in Coconut source)
            if _coconut_match_check_5:  #281 (line in Coconut source)
                c = _coconut_match_set_name_c  #281 (line in Coconut source)
                e = _coconut_match_set_name_e  #281 (line in Coconut source)

                return c // 10**-e  #281 (line in Coconut source)



        if _coconut_match_check_5 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _floor:', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def _round_to(x: Scientific, ndigits: _coconut.typing.Optional[int]) -> T.Any:  #284 (line in Coconut source)
        """round(x, ndigits), with halves rounded to even; an int if ndigits is None."""  #284 (line in Coconut source)

        if ndigits is None:  #287 (line in Coconut source)
            return int(_round_to(x, 0))  #287 (line in Coconut source)
        if x.base10Exponent >= -ndigits:  #288 (line in Coconut source)
            return x  #288 (line in Coconut source)
        if not x or _magnitude(x) < -ndigits - 1:  #289 (line in Coconut source)
            return Scientific(0, -ndigits)  #289 (line in Coconut source)
        if _coconut.isinstance(x, Scientific):  #290 (line in Coconut source)
            c = x.coefficient  #290 (line in Coconut source)
            e = x.base10Exponent  #290 (line in Coconut source)
            return Scientific(_pyround(_Fraction(c, 10**(-ndigits - e))), -ndigits)  #290 (line in Coconut source)


# Conversions:


        raise _coconut.NotImplementedError  #284 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(x: Scientific, ndigits: _coconut.typing.Optional[int]) -> None:  #284 (line in Coconut source)
        if ndigits is None:  #284 (line in Coconut source)
            pass  #284 (line in Coconut source)
        else:  #284 (line in Coconut source)
            _coconut.match_unhandled(ndigits)  #284 (line in Coconut source)
            if _coconut.isinstance(x, Scientific):  #284 (line in Coconut source)
                pass  #284 (line in Coconut source)
            else:  #284 (line in Coconut source)
                _coconut.match_must_be_total(x)  #284 (line in Coconut source)

else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('0 x, ndigits', {"x": 'Scientific', "ndigits": '_coconut.typing.Optional[int]', "return": 'T.Any'})  #285 (line in Coconut source)
    def _round_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
        """round(x, ndigits), with halves rounded to even; an int if ndigits is None."""  #284 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #284 (line in Coconut source)
        if not _coconut_match_check_6:  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                if _coconut_match_args[1] is None:  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_6 = True  #287 (line in Coconut source)
            if _coconut_match_check_6:  #287 (line in Coconut source)
                x = _coconut_match_set_name_x  #287 (line in Coconut source)

                return int(_round_to(x, 0))  #287 (line in Coconut source)

        if not _coconut_match_check_6:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ndigits" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ndigits")  #288 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #288 (line in Coconut source)
                _coconut_match_set_name_ndigits = _coconut_match_temp_43  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_6 = True  #288 (line in Coconut source)
            if _coconut_match_check_6:  #288 (line in Coconut source)
                x = _coconut_match_set_name_x  #288 (line in Coconut source)
                ndigits = _coconut_match_set_name_ndigits  #288 (line in Coconut source)
                if x.base10Exponent >= -ndigits:  #288 (line in Coconut source)

                    return x  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_6 = False  #288 (line in Coconut source)

        if not _coconut_match_check_6:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ndigits" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #289 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ndigits")  #289 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #289 (line in Coconut source)
                _coconut_match_set_name_ndigits = _coconut_match_temp_45  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_6 = True  #289 (line in Coconut source)
            if _coconut_match_check_6:  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)
                ndigits = _coconut_match_set_name_ndigits  #289 (line in Coconut source)
                if not x or _magnitude(x) < -ndigits - 1:  #289 (line in Coconut source)

                    return _coconut_tail_call_of(Scientific)(0, -ndigits)  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_6 = False  #289 (line in Coconut source)

        if not _coconut_match_check_6:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ndigits" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #290 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ndigits")  #290 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Scientific):  #290 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_46, Scientific, 'Scientific', 2)  #290 (line in Coconut source)
                    _coconut_match_set_name_ndigits = _coconut_match_temp_47  #290 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #290 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_48[0]  #290 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_48[1]  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_6 = True  #290 (line in Coconut source)
            if _coconut_match_check_6:  #290 (line in Coconut source)
                c = _coconut_match_set_name_c  #290 (line in Coconut source)
                e = _coconut_match_set_name_e  #290 (line in Coconut source)
                ndigits = _coconut_match_set_name_ndigits  #290 (line in Coconut source)

                return _coconut_tail_call_of(Scientific)(_pyround(_Fraction(c, 10**(-ndigits - e))), -ndigits)  #290 (line in Coconut source)






        if _coconut_match_check_6 is False:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _round_to:', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)




def _ratio(x: Scientific) -> (_coconut.typing.Tuple[int, int]):  #296 (line in Coconut source)
    return (x.coefficient * 10**max(x.base10Exponent, 0), 10**max(-x.base10Exponent, 0))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #296 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def _terminating(x: _Fraction) -> Maybe[Scientific]:  #300 (line in Coconut source)
        """x, if its decimal expansion ends."""  #300 (line in Coconut source)

        if x.denominator == 1:  #303 (line in Coconut source)
            return Just(Scientific(x.numerator))  #303 (line in Coconut source)
# (if d divides any power of 10, it divides 10^places, as it has fewer
#  than places factors of 2 and of 5)
        places = x.denominator.bit_length()  #307 (line in Coconut source)
        c, r = divmod(x.numerator * 10**places, x.denominator)  #308 (line in Coconut source)
        return Just(_stripped(c, -places)) if r == 0 else nothing  #309 (line in Coconut source)


else:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_Fraction', "return": 'Maybe[Scientific]'})  #301 (line in Coconut source)
    def _terminating(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """x, if its decimal expansion ends."""  #300 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #300 (line in Coconut source)
        if not _coconut_match_check_7:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_7 = True  #303 (line in Coconut source)
            if _coconut_match_check_7:  #303 (line in Coconut source)
                x = _coconut_match_set_name_x  #303 (line in Coconut source)
                if x.denominator == 1:  #303 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Scientific(x.numerator))  #303 (line in Coconut source)


                else:  #303 (line in Coconut source)
                    _coconut_match_check_7 = False  #303 (line in Coconut source)

        if not _coconut_match_check_7:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_7 = True  #306 (line in Coconut source)
            if _coconut_match_check_7:  #306 (line in Coconut source)
                x = _coconut_match_set_name_x  #306 (line in Coconut source)

                places = x.denominator.bit_length()  #307 (line in Coconut source)
                c, r = divmod(x.numerator * 10**places, x.denominator)  #308 (line in Coconut source)
                if r == 0:  #309 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_stripped(c, -places))  #309 (line in Coconut source)
                return nothing  #309 (line in Coconut source)



        if _coconut_match_check_7 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _terminating:', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




if TYPE_CHECKING:  #312 (line in Coconut source)
    @_coconut_tco  #312 (line in Coconut source)
    def _from_rational(x: _Fraction) -> Scientific:  #312 (line in Coconut source)

        _coconut_case_match_to_0 = _terminating(x)  #313 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #315 (line in Coconut source)
        if TYPE_CHECKING:  #315 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #315 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #315 (line in Coconut source)
            s = _coconut_sentinel  #315 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #315 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #315 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_51[0]  #315 (line in Coconut source)
                _coconut_case_match_check_0 = True  #315 (line in Coconut source)
        if _coconut_case_match_check_0:  #315 (line in Coconut source)
            s = _coconut_match_set_name_s  #315 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #315 (line in Coconut source)
            return s  #315 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #316 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #316 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #316 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #316 (line in Coconut source)
                return error(  #316 (line in Coconut source)
                    f"Data.Scientific.fromRational: {x} has a repeating decimal expansion, which a Scientific can't hold"  #317 (line in Coconut source)
                    + " (convert to a float instead, or use fromRationalRepetend)")  #318 (line in Coconut source)


# Repeating decimals. Without the powers of 2 and 5 in its denominator, 1/d
#  repeats from its first digit, and it does so after as many digits as it
#  takes for 10^digits to be 1 more than a multiple of d.


        if _coconut_case_match_check_0 is False:  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #314 (line in Coconut source)
                    _coconut.match_already_handled()  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #314 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #314 (line in Coconut source)

        raise _coconut_MatchError('case(x) = match _terminating(x):', _coconut_case_match_to_0)  #314 (line in Coconut source)

else:  #312 (line in Coconut source)
    @_coconut_tco  #312 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_Fraction', "return": 'Scientific'})  #313 (line in Coconut source)
    def _from_rational(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        if not _coconut_match_check_8:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #314 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_53  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_8 = True  #314 (line in Coconut source)
            if _coconut_match_check_8:  #314 (line in Coconut source)
                x = _coconut_match_set_name_x  #314 (line in Coconut source)

                _coconut_case_match_to_0 = _terminating(x)  #315 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #315 (line in Coconut source)
                if TYPE_CHECKING:  #315 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #315 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #315 (line in Coconut source)
                    s = _coconut_sentinel  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just):  #315 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_51[0]  #315 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #315 (line in Coconut source)
                if _coconut_case_match_check_0:  #315 (line in Coconut source)
                    s = _coconut_match_set_name_s  #315 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #315 (line in Coconut source)
                    return s  #315 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #316 (line in Coconut source)
                    if TYPE_CHECKING:  #316 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #316 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #316 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #316 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #316 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #316 (line in Coconut source)
                        return _coconut_tail_call_of(error)(  #316 (line in Coconut source)
                            f"Data.Scientific.fromRational: {x} has a repeating decimal expansion, which a Scientific can't hold"  #317 (line in Coconut source)
                            + " (convert to a float instead, or use fromRationalRepetend)")  #318 (line in Coconut source)







                if _coconut_case_match_check_0 is False:  #314 (line in Coconut source)
                    if TYPE_CHECKING:  #314 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #314 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #314 (line in Coconut source)
                            _coconut.match_already_handled()  #314 (line in Coconut source)
                        else:  #314 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #314 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #314 (line in Coconut source)

                raise _coconut_MatchError('case(x) = match _terminating(x):', _coconut_case_match_to_0)  #314 (line in Coconut source)


        if _coconut_match_check_8 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_rational:', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




@_coconut_tco  #327 (line in Coconut source)
def _split(d: int, start: int=0) -> (_coconut.typing.Tuple[int, int]):  #327 (line in Coconut source)
    """Where the digits of a fraction with denominator d start to repeat, and d without its factors of 2 and 5."""  #328 (line in Coconut source)
    while True:  #327 (line in Coconut source)
        shared = _math.gcd(d, 10)  #329 (line in Coconut source)
        if shared == 1:  #330 (line in Coconut source)
            return (start, d)  #331 (line in Coconut source)
        try:  #332 (line in Coconut source)
            _coconut_tre_check_0 = _split is _coconut_recursive_func_1  #332 (line in Coconut source)
        except _coconut.NameError:  #332 (line in Coconut source)
            _coconut_tre_check_0 = False  #332 (line in Coconut source)
        if _coconut_tre_check_0:  #332 (line in Coconut source)
            (d, start,) = (d // shared, start + 1,)  #332 (line in Coconut source)
            continue  #332 (line in Coconut source)
        else:  #332 (line in Coconut source)
            return _coconut_tail_call_of(_split)(d // shared, start + 1)  #332 (line in Coconut source)
        return None  #327 (line in Coconut source)


_coconut_recursive_func_1 = _split  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #327 (line in Coconut source)


def _period(d: int, limit: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[int]:  #335 (line in Coconut source)
    """How many digits 1/d repeats (0 for an integer), or None if it's more than limit."""  #336 (line in Coconut source)
    _coconut_where_lengths_0 = count(1) if limit is None else range(1, limit + 1)  #338 (line in Coconut source)
    _coconut_where_powers_0 = iterate((lambda r: r * 10 % d), 10 % d)  #339 (line in Coconut source)


    return 0 if d == 1 else next((n for n, r in zip(_coconut_where_lengths_0, _coconut_where_powers_0) if r == 1), None)  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_period)  #335 (line in Coconut source)


if TYPE_CHECKING:  #342 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    def _expansion(limit: _coconut.typing.Optional[int], x: _Fraction) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]:  #342 (line in Coconut source)

        if x < 0:  #344 (line in Coconut source)
            _coconut_case_match_to_1 = _expansion(limit, -x)  #345 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #345 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #345 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #345 (line in Coconut source)
                s = _coconut_sentinel  #345 (line in Coconut source)
                _coconut_case_rest_0 = _coconut_sentinel  #345 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left):  #345 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #345 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54[0]  #345 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #345 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_55[0]  #345 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #345 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #345 (line in Coconut source)
            if _coconut_case_match_check_1:  #345 (line in Coconut source)
                s = _coconut_match_set_name_s  #345 (line in Coconut source)
                _coconut_case_rest_0 = _coconut_match_set_name_rest  #345 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #345 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((s, rest)) = Left((-s, -rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #345 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #345 (line in Coconut source)
                return Left((-s, -_coconut_case_rest_0))  #345 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #346 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #346 (line in Coconut source)
                    _coconut_match_set_name_repetend = _coconut_sentinel  #346 (line in Coconut source)
                    s = _coconut_sentinel  #346 (line in Coconut source)
                    repetend = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right):  #346 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #346 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56[0]  #346 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2):  #346 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_57[0]  #346 (line in Coconut source)
                            _coconut_match_set_name_repetend = _coconut_match_temp_57[1]  #346 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #346 (line in Coconut source)
                if _coconut_case_match_check_1:  #346 (line in Coconut source)
                    s = _coconut_match_set_name_s  #346 (line in Coconut source)
                    repetend = _coconut_match_set_name_repetend  #346 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #346 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, repetend)) = Right((-s, repetend))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #346 (line in Coconut source)
                    return Right((-s, repetend))  #346 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #344 (line in Coconut source)
                if TYPE_CHECKING:  #344 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #344 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #344 (line in Coconut source)
                        _coconut.match_already_handled()  #344 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #344 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #344 (line in Coconut source)
                        _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(_coconut_case_match_to_1)[0]  #344 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #344 (line in Coconut source)
                            _coconut.match_already_handled()  #344 (line in Coconut source)
                        else:  #344 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #344 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #344 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #344 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #344 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(_coconut_case_match_to_1)[0]  #344 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #344 (line in Coconut source)
                            _coconut.match_already_handled()  #344 (line in Coconut source)
                        else:  #344 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #344 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #344 (line in Coconut source)
                    else:  #344 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #344 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #344 (line in Coconut source)

            raise _coconut_MatchError('case(limit, x if x < 0) = match _expansion(limit, -x):', _coconut_case_match_to_1)  #344 (line in Coconut source)

        if limit is not None and limit <= 0:  #347 (line in Coconut source)
            return (Left((Scientific(0), x)) if x else Right((Scientific(0), nothing)))  #348 (line in Coconut source)
        start, _coconut_case_rest_1 = _split(x.denominator)  #351 (line in Coconut source)
        period = _period(_coconut_case_rest_1, limit)  #352 (line in Coconut source)
        if period is None:  #353 (line in Coconut source)
            return _cut_off(x, T.cast(int, limit) - 1)  #354 (line in Coconut source)
        end = start + period  #355 (line in Coconut source)
        whole = _math.floor(x * 10**end)  #356 (line in Coconut source)
# (a last digit of 0 doesn't count towards the limit)
        if limit is not None and end - (whole % 10 == 0) >= limit:  #358 (line in Coconut source)
            return _cut_off(x, limit - 1)  #359 (line in Coconut source)
        return Right((Scientific(whole, -end), Just(start) if period else nothing))  #360 (line in Coconut source)


else:  #342 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    @_coconut_match_params('0 limit, x', {"limit": '_coconut.typing.Optional[int]', "x": '_Fraction', "return": 'Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]'})  #343 (line in Coconut source)
    def _expansion(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #342 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #342 (line in Coconut source)
        if not _coconut_match_check_9:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #344 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_58  #344 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_9 = True  #344 (line in Coconut source)
            if _coconut_match_check_9:  #344 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #344 (line in Coconut source)
                x = _coconut_match_set_name_x  #344 (line in Coconut source)
                if x < 0:  #344 (line in Coconut source)

                    _coconut_case_match_to_1 = _expansion(limit, -x)  #345 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #345 (line in Coconut source)
                    if TYPE_CHECKING:  #345 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #345 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_sentinel  #345 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #345 (line in Coconut source)
                        s = _coconut_sentinel  #345 (line in Coconut source)
                        rest = _coconut_sentinel  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #345 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #345 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_temp_54[0]  #345 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #345 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_55[0]  #345 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #345 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #345 (line in Coconut source)
                    if _coconut_case_match_check_1:  #345 (line in Coconut source)
                        s = _coconut_match_set_name_s  #345 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #345 (line in Coconut source)
                    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #345 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((s, rest)) = Left((-s, -rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #345 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #345 (line in Coconut source)
                        return _coconut_tail_call_of(Left)((-s, -rest))  #345 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #346 (line in Coconut source)
                        if TYPE_CHECKING:  #346 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #346 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_sentinel  #346 (line in Coconut source)
                            _coconut_match_set_name_repetend = _coconut_sentinel  #346 (line in Coconut source)
                            s = _coconut_sentinel  #346 (line in Coconut source)
                            repetend = _coconut_sentinel  #346 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #346 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                            if _coconut_match_temp_56 is not None:  #346 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_56[0]  #346 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2):  #346 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_57[0]  #346 (line in Coconut source)
                                    _coconut_match_set_name_repetend = _coconut_match_temp_57[1]  #346 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #346 (line in Coconut source)
                        if _coconut_case_match_check_1:  #346 (line in Coconut source)
                            s = _coconut_match_set_name_s  #346 (line in Coconut source)
                            repetend = _coconut_match_set_name_repetend  #346 (line in Coconut source)
                        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #346 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, repetend)) = Right((-s, repetend))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #346 (line in Coconut source)
                            return _coconut_tail_call_of(Right)((-s, repetend))  #346 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #344 (line in Coconut source)
                        if TYPE_CHECKING:  #344 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #344 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #344 (line in Coconut source)
                                _coconut.match_already_handled()  #344 (line in Coconut source)
                            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #344 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #344 (line in Coconut source)
                                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(_coconut_case_match_to_1)[0]  #344 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #344 (line in Coconut source)
                                    _coconut.match_already_handled()  #344 (line in Coconut source)
                                else:  #344 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #344 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #344 (line in Coconut source)
                            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #344 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #344 (line in Coconut source)
                                _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(_coconut_case_match_to_1)[0]  #344 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #344 (line in Coconut source)
                                    _coconut.match_already_handled()  #344 (line in Coconut source)
                                else:  #344 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #344 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #344 (line in Coconut source)
                            else:  #344 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_1)  #344 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #344 (line in Coconut source)

                    raise _coconut_MatchError('case(limit, x if x < 0) = match _expansion(limit, -x):', _coconut_case_match_to_1)  #344 (line in Coconut source)

                else:  #344 (line in Coconut source)
                    _coconut_match_check_9 = False  #344 (line in Coconut source)

        if not _coconut_match_check_9:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #347 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_60  #347 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_9 = True  #347 (line in Coconut source)
            if _coconut_match_check_9:  #347 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #347 (line in Coconut source)
                x = _coconut_match_set_name_x  #347 (line in Coconut source)
                if limit is not None and limit <= 0:  #347 (line in Coconut source)

                    if x:  #348 (line in Coconut source)
                        return _coconut_tail_call_of(Left)((Scientific(0), x))  #348 (line in Coconut source)
                    return _coconut_tail_call_of(Right)((Scientific(0), nothing))  #348 (line in Coconut source)
                else:  #347 (line in Coconut source)
                    _coconut_match_check_9 = False  #347 (line in Coconut source)

        if not _coconut_match_check_9:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #350 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_62  #350 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_9 = True  #350 (line in Coconut source)
            if _coconut_match_check_9:  #350 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #350 (line in Coconut source)
                x = _coconut_match_set_name_x  #350 (line in Coconut source)

                start, rest = _split(x.denominator)  #351 (line in Coconut source)
                period = _period(rest, limit)  #352 (line in Coconut source)
                if period is None:  #353 (line in Coconut source)
                    return _coconut_tail_call_of(_cut_off)(x, T.cast(int, limit) - 1)  #354 (line in Coconut source)
                end = start + period  #355 (line in Coconut source)
                whole = _math.floor(x * 10**end)  #356 (line in Coconut source)

                if limit is not None and end - (whole % 10 == 0) >= limit:  #358 (line in Coconut source)
                    return _coconut_tail_call_of(_cut_off)(x, limit - 1)  #359 (line in Coconut source)
                return _coconut_tail_call_of(Right)((Scientific(whole, -end), Just(start) if period else nothing))  #360 (line in Coconut source)



        if _coconut_match_check_9 is False:  #342 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expansion:', _coconut_match_args, _coconut_match_kwargs)  #342 (line in Coconut source)




@_coconut_tco  #363 (line in Coconut source)
def _cut_off(x: _Fraction, places: int) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), T.Any]:  #363 (line in Coconut source)
    _coconut_where_s_0 = Scientific(_math.floor(x * 10**places), -places)  #365 (line in Coconut source)


    return _coconut_tail_call_of(Left)((_coconut_where_s_0, x - _Fraction(_coconut_where_s_0)))  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut_off)  #363 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def fromRationalRepetend(  #368 (line in Coconut source)
    limit: Maybe[int], rational: _coconut.typing.Union[_Fraction, int]  #369 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]:  #370 (line in Coconut source)
    """
    fromRationalRepetend :: Maybe Int -> Rational -> Either (Scientific, Rational) (Scientific, Maybe Int)
    -- the digits of a Rational up to the end of the first repetition, and
    --  where the part that repeats starts, or Nothing if they just end:
    --  1/28 is 0.03(571428), so it's Right((3.571428e-2, Just(2))). If that
    --  takes more than limit digits, Left of fewer digits and the remainder.
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_expansion)(maybe(None, ident, limit), _Fraction(rational))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRationalRepetend)  #368 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def fromRationalRepetendLimited(  #381 (line in Coconut source)
    limit: int, rational: _coconut.typing.Union[_Fraction, int]  #382 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]:  #383 (line in Coconut source)
    """
    fromRationalRepetendLimited :: Int -> Rational -> Either (Scientific, Rational) (Scientific, Maybe Int)
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_expansion)(limit, _Fraction(rational))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRationalRepetendLimited)  #381 (line in Coconut source)


def fromRationalRepetendUnlimited(rational: _coconut.typing.Union[_Fraction, int]) -> (_coconut.typing.Tuple[Scientific, Maybe[int]]):  #390 (line in Coconut source)
    """
    fromRationalRepetendUnlimited :: Rational -> (Scientific, Maybe Int)
    -- (1/d can have as many as d - 1 digits)
    """  #394 (line in Coconut source)
    return T.cast(T.Any, _expansion(None, _Fraction(rational))).x  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRationalRepetendUnlimited)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def toRationalRepetend(x: Scientific, start: int) -> _Fraction:  #398 (line in Coconut source)
    """
    toRationalRepetend :: Scientific -> Int -> Rational
    -- the number whose digits after the decimal point repeat forever from
    --  the one at start (from 0): toRationalRepetend(0.03571428, 2) == 1/28
    """  #403 (line in Coconut source)
    _coconut_where_places_0 = -x.base10Exponent  #409 (line in Coconut source)
    _coconut_where_fixed_0, _coconut_where_repeating_0 = divmod(abs(x.coefficient), 10**max(_coconut_where_places_0 - start, 0))  #410 (line in Coconut source)


    if start < 0:  #405 (line in Coconut source)
        return _coconut_tail_call_of(error)("toRationalRepetend: Negative repetend index!")  #405 (line in Coconut source)
    if start >= _coconut_where_places_0:  #406 (line in Coconut source)
        return _coconut_tail_call_of(error)("toRationalRepetend: Repetend index >= than number of digits in the fractional part!")  #406 (line in Coconut source)
    return _sign(x) * (_coconut_where_fixed_0 + _Fraction(_coconut_where_repeating_0, 10**(_coconut_where_places_0 - start) - 1)) / 10**start  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRationalRepetend)  #398 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def unsafeFromRational(rational: _coconut.typing.Union[_Fraction, int]) -> Scientific:  #413 (line in Coconut source)
    """
    unsafeFromRational :: Rational -> Scientific
    -- raises an ErrorCall if the digits never end (in Haskell, it loops)
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(_from_rational)(_Fraction(rational))  #418 (line in Coconut source)


# Floats and integers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromRational)  #413 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def fromFloatDigits(x: float) -> Scientific:  #424 (line in Coconut source)
    """
    fromFloatDigits :: RealFloat a => a -> Scientific
    -- the number that x is written as, which is the shortest one that rounds
    --  to x: fromFloatDigits(0.1) is a tenth
    """  #429 (line in Coconut source)
    _coconut_where_digits_0, _coconut_where_e_3 = floatToDigits(10, abs(x) if _math.isfinite(x) else 0.0)  #435 (line in Coconut source)


    if not _math.isfinite(x):  #431 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"Data.Scientific.fromFloatDigits: {x} isn't a finite number")  #431 (line in Coconut source)
    if x < 0:  #432 (line in Coconut source)
        return -fromFloatDigits(-x)  #432 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(reduce(lambda n, d: n * 10 + d, _coconut_where_digits_0, 0), _coconut_where_e_3 - len(_coconut_where_digits_0) if x else 0)  #433 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFloatDigits)  #424 (line in Coconut source)


if TYPE_CHECKING:  #438 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    def toBoundedRealFloat(x: Scientific) -> Either[float, float]:  #438 (line in Coconut source)
        """
    toBoundedRealFloat :: RealFloat a => Scientific -> Either a a
    -- the nearest float, or Left of an infinity or a 0 if x is too large or
    --  too small to be a float
    """  #438 (line in Coconut source)

        if not x:  #445 (line in Coconut source)
            return Right(0.0)  #445 (line in Coconut source)
        if _magnitude(x) > _float_info.max_10_exp:  #446 (line in Coconut source)
            return Left(_sign(x) * _math.inf)  #446 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #447 (line in Coconut source)
        if _magnitude(_coconut_case_x_6) < _float_info.min_10_exp - _float_info.dig - 2:  #447 (line in Coconut source)
            return Left(_sign(_coconut_case_x_6) * 0.0)  #447 (line in Coconut source)
# (a number just above the largest float is too large to divide)
        _coconut_case_x_7 = _coconut_sentinel  #449 (line in Coconut source)
        return Right(safe_call((_coconut.operator.truediv), *_ratio(_coconut_case_x_7)).result_or(_sign(_coconut_case_x_7) * _math.inf))  #449 (line in Coconut source)


else:  #438 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Scientific', "return": 'Either[float, float]'})  #443 (line in Coconut source)
    def toBoundedRealFloat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)
        """
    toBoundedRealFloat :: RealFloat a => Scientific -> Either a a
    -- the nearest float, or Left of an infinity or a 0 if x is too large or
    --  too small to be a float
    """  #438 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #438 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #438 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #438 (line in Coconut source)
        if not _coconut_match_check_10:  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #445 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #445 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #445 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_64  #445 (line in Coconut source)
                if not _coconut_match_kwargs:  #445 (line in Coconut source)
                    _coconut_match_check_10 = True  #445 (line in Coconut source)
            if _coconut_match_check_10:  #445 (line in Coconut source)
                x = _coconut_match_set_name_x  #445 (line in Coconut source)
                if not x:  #445 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(0.0)  #445 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    _coconut_match_check_10 = False  #445 (line in Coconut source)

        if not _coconut_match_check_10:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #446 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_65  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_10 = True  #446 (line in Coconut source)
            if _coconut_match_check_10:  #446 (line in Coconut source)
                x = _coconut_match_set_name_x  #446 (line in Coconut source)
                if _magnitude(x) > _float_info.max_10_exp:  #446 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_sign(x) * _math.inf)  #446 (line in Coconut source)
                else:  #446 (line in Coconut source)
                    _coconut_match_check_10 = False  #446 (line in Coconut source)

        if not _coconut_match_check_10:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #447 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_66  #447 (line in Coconut source)
                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                    _coconut_match_check_10 = True  #447 (line in Coconut source)
            if _coconut_match_check_10:  #447 (line in Coconut source)
                x = _coconut_match_set_name_x  #447 (line in Coconut source)
                if _magnitude(x) < _float_info.min_10_exp - _float_info.dig - 2:  #447 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_sign(x) * 0.0)  #447 (line in Coconut source)

                else:  #447 (line in Coconut source)
                    _coconut_match_check_10 = False  #447 (line in Coconut source)

        if not _coconut_match_check_10:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #449 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #449 (line in Coconut source)
                if not _coconut_match_kwargs:  #449 (line in Coconut source)
                    _coconut_match_check_10 = True  #449 (line in Coconut source)
            if _coconut_match_check_10:  #449 (line in Coconut source)
                x = _coconut_match_set_name_x  #449 (line in Coconut source)

                return _coconut_tail_call_of(Right)(safe_call((_coconut.operator.truediv), *_ratio(x)).result_or(_sign(x) * _math.inf))  #449 (line in Coconut source)



        if _coconut_match_check_10 is False:  #438 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toBoundedRealFloat:', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)




@_coconut_tco  #452 (line in Coconut source)
def toRealFloat(x: Scientific) -> float:  #452 (line in Coconut source)
    """
    toRealFloat :: RealFloat a => Scientific -> a
    -- the nearest float, which is an infinity or 0 if x is too large or small
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(either)(ident, ident, toBoundedRealFloat(x))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRealFloat)  #452 (line in Coconut source)


def isInteger(x: Scientific) -> bool:  #460 (line in Coconut source)
    """
    isInteger :: Scientific -> Bool
    """  #463 (line in Coconut source)
    return x.base10Exponent >= 0 or normalize(x).base10Exponent >= 0  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInteger)  #460 (line in Coconut source)


def isFloating(x: Scientific) -> bool:  #467 (line in Coconut source)
    """
    isFloating :: Scientific -> Bool
    -- whether x has any digits after the decimal point
    """  #471 (line in Coconut source)
    return not isInteger(x)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFloating)  #467 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", bound='int', infer_variance=True)  #475 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def toBoundedInteger(tp: type[_coconut_typevar_I_0], x: Scientific) -> Maybe[_coconut_typevar_I_0]:  #475 (line in Coconut source)
    """
    toBoundedInteger :: (Integral i, Bounded i) => Scientific -> Maybe i
    -- x as a tp (such as Int64 or Word8), if it's an integer that fits in
    --  one. This is safe for any x, except that if tp is int or Natural,
    --  which are unbounded, 1e1000000000 fits.
    """  #481 (line in Coconut source)
    _coconut_where_lowest_0, _coconut_where_highest_0 = _bounds(tp)  #483 (line in Coconut source)
    _coconut_where_fits_0 = isInteger(x) and _coconut_where_lowest_0 <= x <= _coconut_where_highest_0  #484 (line in Coconut source)


    if _coconut_where_fits_0:  #482 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tp(int(x)))  #482 (line in Coconut source)
    return nothing  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBoundedInteger)  #475 (line in Coconut source)


if TYPE_CHECKING:  #487 (line in Coconut source)
    def _bounds(tp: type[int]) -> (_coconut.typing.Tuple[_coconut.typing.Union[int, float], _coconut.typing.Union[int, float]]):  #487 (line in Coconut source)

        if _coconut.bool():  #489 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #489 (line in Coconut source)
            return (int(minBound(_coconut_case_tp_0)), int(maxBound(_coconut_case_tp_0)))  #489 (line in Coconut source)
        if _coconut.bool():  #490 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #490 (line in Coconut source)
            return (0, _math.inf)  #490 (line in Coconut source)
        return (-_math.inf, _math.inf)  #491 (line in Coconut source)


else:  #487 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'type[int]', "return": '(_coconut.typing.Tuple[_coconut.typing.Union[int, float], _coconut.typing.Union[int, float]])'})  #487 (line in Coconut source)
    def _bounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #487 (line in Coconut source)
        if not _coconut_match_check_11:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #489 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_68, FixedInt):  #489 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_68  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_11 = True  #489 (line in Coconut source)
            if _coconut_match_check_11:  #489 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #489 (line in Coconut source)

                return (int(minBound(tp)), int(maxBound(tp)))  #489 (line in Coconut source)

        if not _coconut_match_check_11:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #490 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_69, Natural):  #490 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_69  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_11 = True  #490 (line in Coconut source)
            if _coconut_match_check_11:  #490 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #490 (line in Coconut source)

                return (0, _math.inf)  #490 (line in Coconut source)

        if not _coconut_match_check_11:  #491 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #491 (line in Coconut source)
            if _coconut_match_args_len == 1:  #491 (line in Coconut source)
                if not _coconut_match_kwargs:  #491 (line in Coconut source)
                    _coconut_match_check_11 = True  #491 (line in Coconut source)
            if _coconut_match_check_11:  #491 (line in Coconut source)

                return (-_math.inf, _math.inf)  #491 (line in Coconut source)



        if _coconut_match_check_11 is False:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounds:', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)




@_coconut_tco  #494 (line in Coconut source)
def floatingOrInteger(x: Scientific) -> Either[float, int]:  #494 (line in Coconut source)
    """
    floatingOrInteger :: (RealFloat r, Integral i) => Scientific -> Either r i
    """  #497 (line in Coconut source)
    if isInteger(x):  #498 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(x))  #498 (line in Coconut source)
    return _coconut_tail_call_of(Left)(toRealFloat(x))  #498 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatingOrInteger)  #494 (line in Coconut source)


def toDecimalDigits(x: Scientific) -> (_coconut.typing.Tuple[T.List[int], int]):  #504 (line in Coconut source)
    """
    toDecimalDigits :: Scientific -> ([Int], Int)
    -- toDecimalDigits(x) for x >= 0 is (digits, e) such that
    --  x == 0.d1d2...dn * 10^e, as in Numeric's floatToDigits
    """  #509 (line in Coconut source)
    _coconut_where_c_0, _coconut_where_e_4 = normalize(x)  #511 (line in Coconut source)
    _coconut_where_digits_1 = str(_coconut_where_c_0)  #512 (line in Coconut source)


    return ([0,], 0) if not x else ([int(d) for d in _coconut_where_digits_1], len(_coconut_where_digits_1) + _coconut_where_e_4)  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDecimalDigits)  #504 (line in Coconut source)


if TYPE_CHECKING:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def formatScientific(fmt: FPFormat, decs: Maybe[int], x: Scientific) -> str:  #515 (line in Coconut source)
        """
    formatScientific :: FPFormat -> Maybe Int -> Scientific -> String
    -- in scientific notation (Exponent()), as a plain decimal (Fixed()), or
    --  whichever show would use (Generic()), with the given number of digits
    --  after the decimal point, or as many as needed
    """  #515 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Exponent, 'Exponent', 0)  # type: _coconut_matched_fields  #524 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Fixed, 'Fixed', 0)  # type: _coconut_matched_fields  #525 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Generic, 'Generic', 0)  # type: _coconut_matched_fields  #526 (line in Coconut source)
        if x.coefficient < 0:  #523 (line in Coconut source)
            return "-" + formatScientific(fmt, decs, -x)  #523 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Exponent, _coconut.typing.cast(Exponent, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #524 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_3):  #524 (line in Coconut source)
            return _fmt_exponent(*toDecimalDigits(x), fmap(_coconut_partial(max, 1), decs))  #524 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Fixed, _coconut.typing.cast(Fixed, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #525 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_4):  #525 (line in Coconut source)
            return _fmt_fixed(*toDecimalDigits(x), decs)  #525 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Generic, _coconut.typing.cast(Generic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #526 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_5):  #526 (line in Coconut source)
            _, e = toDecimalDigits(x)  #527 (line in Coconut source)
            return formatScientific(Fixed() if 0 <= e <= 7 else Exponent(), decs, x)  #528 (line in Coconut source)


        raise _coconut.NotImplementedError  #515 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(fmt: FPFormat, decs: Maybe[int], x: Scientific) -> None:  #515 (line in Coconut source)
        if _coconut.isinstance(fmt, _coconut.unhandled_data_type(Exponent, 0)[0] or Exponent) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(Fixed, 0)[0] or Fixed) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(Generic, 0)[0] or Generic):  #515 (line in Coconut source)
            pass  #515 (line in Coconut source)
        else:  #515 (line in Coconut source)
            _coconut.match_must_be_total(fmt)  #515 (line in Coconut source)

else:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    @_coconut_match_params('0 fmt, decs, x', {"fmt": 'FPFormat', "decs": 'Maybe[int]', "x": 'Scientific', "return": 'str'})  #521 (line in Coconut source)
    def formatScientific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #515 (line in Coconut source)
        """
    formatScientific :: FPFormat -> Maybe Int -> Scientific -> String
    -- in scientific notation (Exponent()), as a plain decimal (Fixed()), or
    --  whichever show would use (Generic()), with the given number of digits
    --  after the decimal point, or as many as needed
    """  #515 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #515 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #515 (line in Coconut source)
        while True:  #515 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #515 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #515 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #515 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #515 (line in Coconut source)
            if not _coconut_match_check_12:  #523 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #523 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #523 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #523 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_70  #523 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_71  #523 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_72  #523 (line in Coconut source)
                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                        _coconut_match_check_12 = True  #523 (line in Coconut source)
                if _coconut_match_check_12:  #523 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #523 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #523 (line in Coconut source)
                    x = _coconut_match_set_name_x  #523 (line in Coconut source)
                    if x.coefficient < 0:  #523 (line in Coconut source)

                        return "-" + formatScientific(fmt, decs, -x)  #523 (line in Coconut source)
                    else:  #523 (line in Coconut source)
                        _coconut_match_check_12 = False  #523 (line in Coconut source)

            if not _coconut_match_check_12:  #524 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #524 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #524 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #524 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #524 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Exponent):  #524 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_73, Exponent, 'Exponent', 0)  # type: _coconut_matched_fields  #524 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_74  #524 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75  #524 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #524 (line in Coconut source)
                            if not _coconut_match_kwargs:  #524 (line in Coconut source)
                                _coconut_match_check_12 = True  #524 (line in Coconut source)
                if _coconut_match_check_12:  #524 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #524 (line in Coconut source)
                    x = _coconut_match_set_name_x  #524 (line in Coconut source)

                    return _coconut_tail_call_of(_fmt_exponent)(*toDecimalDigits(x), fmap(_coconut_partial(max, 1), decs))  #524 (line in Coconut source)

            if not _coconut_match_check_12:  #525 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #525 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0]  #525 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #525 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #525 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_77, Fixed):  #525 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_77, Fixed, 'Fixed', 0)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_78  #525 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_79  #525 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #525 (line in Coconut source)
                            if not _coconut_match_kwargs:  #525 (line in Coconut source)
                                _coconut_match_check_12 = True  #525 (line in Coconut source)
                if _coconut_match_check_12:  #525 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #525 (line in Coconut source)
                    x = _coconut_match_set_name_x  #525 (line in Coconut source)

                    return _coconut_tail_call_of(_fmt_fixed)(*toDecimalDigits(x), decs)  #525 (line in Coconut source)

            if not _coconut_match_check_12:  #526 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #526 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #526 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #526 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, Generic):  #526 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_81, Generic, 'Generic', 0)  # type: _coconut_matched_fields  #526 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_82  #526 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_83  #526 (line in Coconut source)
                        if _coconut_match_temp_84 is not None:  #526 (line in Coconut source)
                            if not _coconut_match_kwargs:  #526 (line in Coconut source)
                                _coconut_match_check_12 = True  #526 (line in Coconut source)
                if _coconut_match_check_12:  #526 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #526 (line in Coconut source)
                    x = _coconut_match_set_name_x  #526 (line in Coconut source)

                    _, e = toDecimalDigits(x)  #527 (line in Coconut source)
                    try:  #528 (line in Coconut source)
                        _coconut_tre_check_0 = formatScientific is _coconut_recursive_func_2  #528 (line in Coconut source)
                    except _coconut.NameError:  #528 (line in Coconut source)
                        _coconut_tre_check_0 = False  #528 (line in Coconut source)
                    if _coconut_tre_check_0:  #528 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(Fixed() if 0 <= e <= 7 else Exponent(), decs, x)  #528 (line in Coconut source)
                        continue  #528 (line in Coconut source)
                    else:  #528 (line in Coconut source)
                        return _coconut_tail_call_of(formatScientific)(Fixed() if 0 <= e <= 7 else Exponent(), decs, x)  #528 (line in Coconut source)




            if _coconut_match_check_12 is False:  #515 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def formatScientific:', _coconut_match_args, _coconut_match_kwargs)  #515 (line in Coconut source)
            return None  #515 (line in Coconut source)

    _coconut_recursive_func_2 = formatScientific  #515 (line in Coconut source)



@_coconut_tco  #531 (line in Coconut source)
def _number(sign: str, whole: str, fraction: str, power: str) -> Scientific:  #531 (line in Coconut source)
    """The number that's written as those pieces."""  #532 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(int(sign + whole + fraction), int(power or 0) - len(fraction))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #531 (line in Coconut source)


_syntax = _re.compile(r"([+-]?)([0-9]+)(?:\.([0-9]+))?(?:[eE]([+-]?[0-9]+))?")  #536 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def _from_text(s: str) -> Maybe[Scientific]:  #539 (line in Coconut source)
    """The number that s is, for the modules that find numbers in text in their own ways."""  #540 (line in Coconut source)
    _coconut_where_m_0 = _syntax.fullmatch(s)  #542 (line in Coconut source)


    if _coconut_where_m_0 is None:  #541 (line in Coconut source)
        return nothing  #541 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_number(*_coconut_where_m_0.groups("")))  #541 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_text)  #539 (line in Coconut source)


def _simplest(x: Scientific) -> _coconut.typing.Union[float, Scientific]:  #545 (line in Coconut source)
    """x as a float, if that would be written in the same way, for the modules that prefer Python's numbers."""  #546 (line in Coconut source)
    _coconut_where_near_0 = toRealFloat(x)  #548 (line in Coconut source)


    return _coconut_where_near_0 if _math.isfinite(_coconut_where_near_0) and fromFloatDigits(_coconut_where_near_0) == x else x  #547 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplest)  #545 (line in Coconut source)


_digits: ReadP[str] = munch1(((lambda _: _ in "0123456789") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "0123456789")))  #551 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #551 (line in Coconut source)

_sign_char: ReadP[str] = option("", satisfy(((lambda _: _ in "+-") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "+-"))))  #553 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #553 (line in Coconut source)


_fraction: ReadP[str] = (seqAr)(char("."), _digits)  #556 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #556 (line in Coconut source)

_exponent: ReadP[str] = (seqAr)(satisfy(((lambda _: _ in "eE") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "eE"))), liftA2((_coconut.operator.add), _sign_char, _digits))  #558 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #558 (line in Coconut source)


@do  #561 (line in Coconut source)
async def _scientific() -> ReadP[Scientific]:  #562 (line in Coconut source)
    sign = await _sign_char  #563 (line in Coconut source)
    whole = await _digits  #564 (line in Coconut source)
    fraction = await leftChoice(_fraction, ReadP.__pure__(""))  #565 (line in Coconut source)
    power = await option("", _exponent)  #566 (line in Coconut source)
    return pure(_number(sign, whole, fraction, power))  #567 (line in Coconut source)


#: scientificP :: ReadP Scientific
#: -- e.g. -3.0e-2 (of which -3.0 is also a parse)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scientific)  #561 (line in Coconut source)


scientificP: ReadP[Scientific] = _scientific()  #572 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #572 (line in Coconut source)

_reads = readParen(False, _coconut_partial(readP_to_S, (seqAr)(skipSpaces, scientificP)))  #574 (line in Coconut source)


__all__ = [  #577 (line in Coconut source)
    "FPFormat",  #578 (line in Coconut source)
    "Exponent",  #579 (line in Coconut source)
    "Fixed",  #580 (line in Coconut source)
    "Generic",  #581 (line in Coconut source)
    "scientific",  #582 (line in Coconut source)
    "Scientific",  #583 (line in Coconut source)
    "normalize",  #584 (line in Coconut source)
    "fromRationalRepetend",  #585 (line in Coconut source)
    "fromRationalRepetendLimited",  #586 (line in Coconut source)
    "fromRationalRepetendUnlimited",  #587 (line in Coconut source)
    "toRationalRepetend",  #588 (line in Coconut source)
    "unsafeFromRational",  #589 (line in Coconut source)
    "fromFloatDigits",  #590 (line in Coconut source)
    "toBoundedRealFloat",  #591 (line in Coconut source)
    "toRealFloat",  #592 (line in Coconut source)
    "isInteger",  #593 (line in Coconut source)
    "isFloating",  #594 (line in Coconut source)
    "toBoundedInteger",  #595 (line in Coconut source)
    "floatingOrInteger",  #596 (line in Coconut source)
    "toDecimalDigits",  #597 (line in Coconut source)
    "formatScientific",  #598 (line in Coconut source)
    "scientificP"]  #599 (line in Coconut source)
