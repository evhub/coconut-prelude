#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f3f8159

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import math as _math  #22 (line in Coconut source)
import re as _re  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)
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
from prelude.Data.Int import FixedInt  #46 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import FPFormat  #47 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Exponent  #47 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Fixed  #47 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Generic  #47 (line in Coconut source)
from prelude.Numeric import floatToDigits  #48 (line in Coconut source)
from prelude.Numeric import _fmt_exponent  #48 (line in Coconut source)
from prelude.Numeric import _fmt_fixed  #48 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #49 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import char  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import leftChoice  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import munch1  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import option  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import satisfy  #50 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import skipSpaces  #50 (line in Coconut source)

# Python's round, which isn't the prelude's
_pyround: T.Any = round  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


if TYPE_CHECKING:  # type: ignore  #66 (line in Coconut source)
    class _coconut_data_fields_Scientific(_coconut.data_ops, _coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Scientific", [("coefficient", 'int'), ("base10Exponent", 'int')])):  # type: ignore  #66 (line in Coconut source)
        pass  # type: ignore  #66 (line in Coconut source)
else:  # type: ignore  #66 (line in Coconut source)
    _coconut_data_fields_Scientific = _coconut.NamedTuple("Scientific", [("coefficient", 'int'), ("base10Exponent", 'int')])  # type: ignore  #66 (line in Coconut source)
@derive_data_methods  #65 (line in Coconut source)
class Scientific(_coconut_data_fields_Scientific, ExactNumber):  # type: ignore  #66 (line in Coconut source)
    """
    data Scientific
    -- Scientific(c, e) is c * 10^e; e can be left out if it's 0
    """  #70 (line in Coconut source)

    __slots__ = ()  # type: ignore  #66 (line in Coconut source)
    _coconut_is_data = True  # type: ignore  #66 (line in Coconut source)
    __match_args__ = ('coefficient', 'base10Exponent')  # type: ignore  #66 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #66 (line in Coconut source)
        coefficient: int  # type: ignore  #66 (line in Coconut source)
        base10Exponent: int  # type: ignore  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # type: ignore  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # type: ignore  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # type: ignore  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # type: ignore  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # type: ignore  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (coefficient, base10Exponent,) = _coconut.data_field_getters(2)  # type: ignore  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # type: ignore  #66 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  # type: ignore  #66 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  # type: ignore  #66 (line in Coconut source)
        __iter_getitem__ = None  # type: ignore  #66 (line in Coconut source)
    def __new__(cls, coefficient: int, base10Exponent: int=0):  # type: ignore  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (coefficient, base10Exponent))  # type: ignore  #66 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #66 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  # type: ignore  #66 (line in Coconut source)
        _field_defaults = {"base10Exponent": __new__.__defaults__[0]}  # type: ignore  #66 (line in Coconut source)

    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __fromRational__(x: _Fraction) -> Scientific:  #73 (line in Coconut source)
        return _coconut_tail_call_of(_from_rational)(x)  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Scientific, str])]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(s)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #78 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 6 and self.coefficient < 0, showString(str(self)))  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __str__(self) -> str:  #81 (line in Coconut source)
        return _coconut_tail_call_of(formatScientific)(Generic(), nothing, self)  #81 (line in Coconut source)

    # As a Rational, and other Python numbers:


    @property  #85 (line in Coconut source)
    def numerator(self) -> int:  #86 (line in Coconut source)
        return _Fraction(*_ratio(self)).numerator  #86 (line in Coconut source)


    @property  #88 (line in Coconut source)
    def denominator(self) -> int:  #89 (line in Coconut source)
        return _Fraction(*_ratio(self)).denominator  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __float__(self) -> float:  #91 (line in Coconut source)
        return _coconut_tail_call_of(toRealFloat)(self)  #91 (line in Coconut source)


    def __bool__(self) -> bool:  #93 (line in Coconut source)
        return self.coefficient != 0  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __trunc__(self) -> int:  #95 (line in Coconut source)
        if self.coefficient < 0:  #96 (line in Coconut source)
            return -_math.floor(-self)  #96 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(self)  #96 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __int__(self) -> int:  #99 (line in Coconut source)
        return _coconut_tail_call_of(_math.trunc)(self)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __floor__(self) -> int:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_floor)(self)  #101 (line in Coconut source)


    def __ceil__(self) -> int:  #103 (line in Coconut source)
        return -_math.floor(-self)  #103 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __round__(self, ndigits: _coconut.typing.Optional[int]=None) -> T.Any:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_round_to)(self, ndigits)  #105 (line in Coconut source)


    @_coconut_tco  #107 (line in Coconut source)
    def __hash__(self) -> int:  #107 (line in Coconut source)
        return _coconut_tail_call_of(_hash)(self)  #107 (line in Coconut source)

    # Comparisons:


    @_coconut_tco  #111 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.eq), self, other)  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __ne__(self, other: T.Any) -> bool:  #113 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.ne), self, other)  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __lt__(self, other: T.Any) -> bool:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.lt), self, other)  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __le__(self, other: T.Any) -> bool:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.le), self, other)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __gt__(self, other: T.Any) -> bool:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.gt), self, other)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __ge__(self, other: T.Any) -> bool:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_compared)((_coconut.operator.ge), self, other)  #121 (line in Coconut source)

    # Arithmetic:


    def __pos__(self) -> Scientific:  #125 (line in Coconut source)
        return self  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __neg__(self) -> Scientific:  #127 (line in Coconut source)
        return _coconut_tail_call_of(Scientific)(-self.coefficient, self.base10Exponent)  #127 (line in Coconut source)


    def __abs__(self) -> Scientific:  #129 (line in Coconut source)
        return -self if self.coefficient < 0 else self  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_plus, (_coconut.operator.add), self, other)  #131 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #133 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_plus, (_coconut.operator.add), other, self)  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #135 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_minus, (_coconut_minus), self, other)  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_minus, (_coconut_minus), other, self)  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #139 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_times, (_coconut.operator.mul), self, other)  #139 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #141 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_times, (_coconut.operator.mul), other, self)  #141 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #143 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #143 (line in Coconut source)
            _divided, (_coconut.operator.truediv), self, other)  #144 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #147 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #147 (line in Coconut source)
            _divided, (_coconut.operator.truediv), other, self)  #148 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def __floordiv__(self, other: T.Any) -> T.Any:  #151 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #151 (line in Coconut source)
            _quotient, (_coconut.operator.floordiv), self, other)  #152 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __rfloordiv__(self, other: T.Any) -> T.Any:  #155 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(  #155 (line in Coconut source)
            _quotient, (_coconut.operator.floordiv), other, self)  #156 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __mod__(self, other: T.Any) -> T.Any:  #159 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_modulo, (_coconut.operator.mod), self, other)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> T.Any:  #161 (line in Coconut source)
        return _coconut_tail_call_of(_arithmetic)(_modulo, (_coconut.operator.mod), other, self)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __pow__(self, n: T.Any) -> T.Any:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, n)  #163 (line in Coconut source)


    def __rpow__(self, x: T.Any) -> T.Any:  #165 (line in Coconut source)
        return x**_Fraction(self)  #165 (line in Coconut source)


    #: scientific :: Integer -> Int -> Scientific
    #: -- scientific(c, e) is c * 10^e

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('coefficient', 'base10Exponent'))  #165 (line in Coconut source)

scientific = Scientific  #170 (line in Coconut source)


# Sizes and signs, which don't need 10^e to be worked out:


def _log10(n: int) -> int:  #176 (line in Coconut source)
    """The floor of log10(n), for n > 0."""  #177 (line in Coconut source)
    _coconut_where_guess_0 = int(n.bit_length() * 0.30102999566398120)  #179 (line in Coconut source)


    return _coconut_where_guess_0 if 10**_coconut_where_guess_0 <= n else _coconut_where_guess_0 - 1  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log10)  #176 (line in Coconut source)


def _sign(x: Scientific) -> int:  #182 (line in Coconut source)
    return (x.coefficient > 0) - (x.coefficient < 0)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #182 (line in Coconut source)


def _magnitude(x: Scientific) -> int:  #185 (line in Coconut source)
    """The exponent that x (which isn't 0) has in scientific notation."""  #186 (line in Coconut source)
    return _log10(abs(x.coefficient)) + x.base10Exponent  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_magnitude)  #185 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _stripped(c: int, e: int) -> Scientific:  #190 (line in Coconut source)
    while True:  #190 (line in Coconut source)
        if c % 10 != 0:  #191 (line in Coconut source)
            return _coconut_tail_call_of(Scientific)(c, e)  #192 (line in Coconut source)
        try:  #193 (line in Coconut source)
            _coconut_tre_check_0 = _stripped is _coconut_recursive_func_0  #193 (line in Coconut source)
        except _coconut.NameError:  #193 (line in Coconut source)
            _coconut_tre_check_0 = False  #193 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #193 (line in Coconut source)
            (c, e,) = (c // 10, e + 1,)  #193 (line in Coconut source)
            continue  #193 (line in Coconut source)
        else:  #193 (line in Coconut source)
            return _coconut_tail_call_of(_stripped)(c // 10, e + 1)  #193 (line in Coconut source)
        return None  #190 (line in Coconut source)


_coconut_recursive_func_0 = _stripped  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stripped)  #190 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def normalize(x: Scientific) -> Scientific:  #196 (line in Coconut source)
    """
    normalize :: Scientific -> Scientific
    -- the same number with the smallest coefficient: one that's not a
    --  multiple of 10 (or 0)
    """  #201 (line in Coconut source)
    if x.coefficient:  #202 (line in Coconut source)
        return _coconut_tail_call_of(_stripped)(x.coefficient, x.base10Exponent)  #202 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(0)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #196 (line in Coconut source)


def _hash(x: Scientific) -> int:  #205 (line in Coconut source)
    """The hash that Python gives an equal int or Fraction, found without working it out."""  #206 (line in Coconut source)
    prime = _hash_info.modulus  #207 (line in Coconut source)
    size = abs(x.coefficient) * pow(10, x.base10Exponent, prime) % prime  #208 (line in Coconut source)
    return hash(size if x.coefficient >= 0 else -size)  #209 (line in Coconut source)


# Comparing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash)  #205 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    def _difference(x: Scientific, y: Scientific) -> int:  #215 (line in Coconut source)
        """A number with the same sign as x - y."""  #215 (line in Coconut source)

        if _sign(x) != _sign(y) or not x:  #218 (line in Coconut source)
            return _sign(x) - _sign(y)  #218 (line in Coconut source)
        _coconut_case_x_0 = _coconut_case_y_0 = _coconut_sentinel  #219 (line in Coconut source)
        if _magnitude(_coconut_case_x_0) != _magnitude(_coconut_case_y_0):  #219 (line in Coconut source)
            return _sign(_coconut_case_x_0) * (_magnitude(_coconut_case_x_0) - _magnitude(_coconut_case_y_0))  #219 (line in Coconut source)
        _coconut_case_x_1 = _coconut_case_y_1 = _coconut_sentinel  #222 (line in Coconut source)
        return _minus(_coconut_case_x_1, _coconut_case_y_1).coefficient  #222 (line in Coconut source)


else:  #215 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Scientific', "y": 'Scientific', "return": 'int'})  #215 (line in Coconut source)
    def _difference(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """A number with the same sign as x - y."""  #215 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
        if not _coconut_match_check_0:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #218 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #218 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                x = _coconut_match_set_name_x  #218 (line in Coconut source)
                y = _coconut_match_set_name_y  #218 (line in Coconut source)
                if _sign(x) != _sign(y) or not x:  #218 (line in Coconut source)

                    return _sign(x) - _sign(y)  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_0 = False  #218 (line in Coconut source)

        if not _coconut_match_check_0:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #219 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_0 = True  #219 (line in Coconut source)
            if _coconut_match_check_0:  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)
                y = _coconut_match_set_name_y  #219 (line in Coconut source)
                if _magnitude(x) != _magnitude(y):  #219 (line in Coconut source)

                    return _sign(x) * (  #219 (line in Coconut source)
                        _magnitude(x) - _magnitude(y))  #220 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_0 = False  #219 (line in Coconut source)

        if not _coconut_match_check_0:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #222 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #222 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #222 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_0 = True  #222 (line in Coconut source)
            if _coconut_match_check_0:  #222 (line in Coconut source)
                x = _coconut_match_set_name_x  #222 (line in Coconut source)
                y = _coconut_match_set_name_y  #222 (line in Coconut source)

                return _minus(x, y).coefficient  #222 (line in Coconut source)



        if _coconut_match_check_0 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _difference', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)




if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _compared(op: _coconut.typing.Callable[[T.Any, T.Any], bool], x: Scientific, y: T.Any) -> T.Any:  #225 (line in Coconut source)
        """op(x, y), for a comparison op. Like Python's other exact numbers, x is compared to a float's exact value."""  #225 (line in Coconut source)

        if _coconut.isinstance(y, Scientific):  #228 (line in Coconut source)
            _coconut_case_y_2 = y  #228 (line in Coconut source)
            return op(_difference(x, _coconut_case_y_2), 0)  #228 (line in Coconut source)
        if _coconut.isinstance(y, int):  #229 (line in Coconut source)
            _coconut_case_y_3 = y  #229 (line in Coconut source)
            return op(_difference(x, Scientific(_coconut_case_y_3)), 0)  #229 (line in Coconut source)
        _coconut_case_item_0 = y  #230 (line in Coconut source)
        if _coconut.bool():  #230 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, float)  #230 (line in Coconut source)
            _coconut_case_y_4 = _coconut_case_item_0  #230 (line in Coconut source)
            if not _math.isfinite(_coconut_case_y_4):  #230 (line in Coconut source)
                return op(0.0, _coconut_case_y_4)  #230 (line in Coconut source)
        if _coconut.isinstance(y, float):  #231 (line in Coconut source)
            _coconut_case_y_5 = _coconut_sentinel  #231 (line in Coconut source)
            return op(  #231 (line in Coconut source)
                _difference(x, _from_rational(_Fraction(_coconut_case_y_5))), 0)  #232 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #234 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_0):  #234 (line in Coconut source)
            _coconut_case_y_6 = y  #234 (line in Coconut source)
            return op(_Fraction(x), _coconut_case_y_6)  #234 (line in Coconut source)
        return NotImplemented  #235 (line in Coconut source)


# Arithmetic:


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": '_coconut.typing.Callable[[T.Any, T.Any], bool]', "x": 'Scientific', "y": 'T.Any', "return": 'T.Any'})  #225 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """op(x, y), for a comparison op. Like Python's other exact numbers, x is compared to a float's exact value."""  #225 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #228 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #228 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #228 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_6  #228 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #228 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Scientific):  #228 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                op = _coconut_match_set_name_op  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)
                y = _coconut_match_set_name_y  #228 (line in Coconut source)

                return _coconut_tail_call_of(op)(_difference(x, y), 0)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #229 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #229 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_9  #229 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #229 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, int):  #229 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #229 (line in Coconut source)
                    if not _coconut_match_kwargs:  #229 (line in Coconut source)
                        _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                op = _coconut_match_set_name_op  #229 (line in Coconut source)
                x = _coconut_match_set_name_x  #229 (line in Coconut source)
                y = _coconut_match_set_name_y  #229 (line in Coconut source)

                return _coconut_tail_call_of(op)(_difference(x, Scientific(y)), 0)  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("op" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #230 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, float):  #230 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12  #230 (line in Coconut source)
                    if not _coconut_match_kwargs:  #230 (line in Coconut source)
                        _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                op = _coconut_match_set_name_op  #230 (line in Coconut source)
                y = _coconut_match_set_name_y  #230 (line in Coconut source)
                if not _math.isfinite(y):  #230 (line in Coconut source)

                    return _coconut_tail_call_of(op)(0.0, y)  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_1 = False  #230 (line in Coconut source)

        if not _coconut_match_check_1:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #231 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #231 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #231 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_13  #231 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #231 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, float):  #231 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                op = _coconut_match_set_name_op  #231 (line in Coconut source)
                x = _coconut_match_set_name_x  #231 (line in Coconut source)
                y = _coconut_match_set_name_y  #231 (line in Coconut source)

                return _coconut_tail_call_of(op)(  #231 (line in Coconut source)
                    _difference(x, _from_rational(_Fraction(y))), 0)  #232 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #234 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #234 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_16  #234 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #234 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, _Fraction):  #234 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_18  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                op = _coconut_match_set_name_op  #234 (line in Coconut source)
                x = _coconut_match_set_name_x  #234 (line in Coconut source)
                y = _coconut_match_set_name_y  #234 (line in Coconut source)

                return _coconut_tail_call_of(op)(_Fraction(x), y)  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 3:  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)

                return NotImplemented  #235 (line in Coconut source)






        if _coconut_match_check_1 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _arithmetic(exact: _coconut.typing.Callable[[Scientific, Scientific], T.Any], op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #241 (line in Coconut source)
        """exact(x, y) if both can be Scientific, or op(x, y) if one of them is a Rational."""  #241 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #249 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #249 (line in Coconut source)
            _coconut_case_x_2 = x  #249 (line in Coconut source)
            return op(_coconut_case_x_2, _Fraction(y))  #249 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #250 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_2):  #250 (line in Coconut source)
            _coconut_case_y_7 = y  #250 (line in Coconut source)
            return op(_Fraction(x), _coconut_case_y_7)  #250 (line in Coconut source)
        _coconut_case_item_1 = x  #251 (line in Coconut source)
        _coconut_case_item_2 = y  #251 (line in Coconut source)
        if _coconut.bool():  #251 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_y_8 = _coconut_sentinel  #251 (line in Coconut source)
            return exact(_as_scientific(_coconut_case_x_3), _as_scientific(_coconut_case_y_8))  #257 (line in Coconut source)
        return NotImplemented  #258 (line in Coconut source)


else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('0 exact, op, x, y', {"exact": '_coconut.typing.Callable[[Scientific, Scientific], T.Any]', "op": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #241 (line in Coconut source)
    def _arithmetic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """exact(x, y) if both can be Scientific, or op(x, y) if one of them is a Rational."""  #241 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_2:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("op")  #249 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #249 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #249 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_19  #249 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_21  #249 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, _Fraction):  #249 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)
                op = _coconut_match_set_name_op  #249 (line in Coconut source)
                x = _coconut_match_set_name_x  #249 (line in Coconut source)
                y = _coconut_match_set_name_y  #249 (line in Coconut source)

                return _coconut_tail_call_of(op)(x, _Fraction(y))  #249 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("op")  #250 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #250 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #250 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_22  #250 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #250 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, _Fraction):  #250 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_24  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                op = _coconut_match_set_name_op  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)
                y = _coconut_match_set_name_y  #250 (line in Coconut source)

                return _coconut_tail_call_of(op)(_Fraction(x), y)  #250 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("exact" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_set_name_exact = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #251 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #251 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, (Scientific, int, float)):  #251 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #251 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, (Scientific, int, float)):  #251 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_26  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                exact = _coconut_match_set_name_exact  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  #251 (line in Coconut source)
                y = _coconut_match_set_name_y  #251 (line in Coconut source)

                return _coconut_tail_call_of(exact)(_as_scientific(x), _as_scientific(y))  #257 (line in Coconut source)

        if not _coconut_match_check_2:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 4:  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)

                return NotImplemented  #258 (line in Coconut source)



        if _coconut_match_check_2 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arithmetic', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




if TYPE_CHECKING:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def _as_scientific(x: _coconut.typing.Union[Scientific, int, float]) -> Scientific:  #261 (line in Coconut source)

        if _coconut.isinstance(x, Scientific):  #263 (line in Coconut source)
            _coconut_case_x_4 = x  #263 (line in Coconut source)
            return _coconut_case_x_4  #263 (line in Coconut source)
        if _coconut.isinstance(x, int):  #264 (line in Coconut source)
            _coconut_case_x_5 = x  #264 (line in Coconut source)
            return Scientific(int(_coconut_case_x_5))  #264 (line in Coconut source)
        return fromFloatDigits(x)  #265 (line in Coconut source)


else:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Scientific, int, float]', "return": 'Scientific'})  #261 (line in Coconut source)
    def _as_scientific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #261 (line in Coconut source)
        if not _coconut_match_check_3:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #263 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, Scientific):  #263 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)
                x = _coconut_match_set_name_x  #263 (line in Coconut source)

                return x  #263 (line in Coconut source)

        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #264 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_28, int):  #264 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                x = _coconut_match_set_name_x  #264 (line in Coconut source)

                return _coconut_tail_call_of(Scientific)(int(x))  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #265 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_3 = True  #265 (line in Coconut source)
            if _coconut_match_check_3:  #265 (line in Coconut source)
                x = _coconut_match_set_name_x  #265 (line in Coconut source)

                return _coconut_tail_call_of(fromFloatDigits)(x)  #265 (line in Coconut source)



        if _coconut_match_check_3 is False:  #261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_scientific', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)




def _aligned(x: Scientific, y: Scientific) -> (_coconut.typing.Tuple[int, int, int]):  #268 (line in Coconut source)
    """x's and y's coefficients when they both have the smaller of their exponents, and that exponent."""  #269 (line in Coconut source)
    _coconut_where_e_0 = min(x.base10Exponent, y.base10Exponent)  #275 (line in Coconut source)


    return (  #270 (line in Coconut source)
        x.coefficient * 10**(x.base10Exponent - _coconut_where_e_0),  #271 (line in Coconut source)
        y.coefficient * 10**(y.base10Exponent - _coconut_where_e_0), _coconut_where_e_0)  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aligned)  #268 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _plus(x: Scientific, y: Scientific) -> Scientific:  #278 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_b_0, _coconut_where_e_1 = _aligned(x, y)  #280 (line in Coconut source)


    return _coconut_tail_call_of(Scientific)(_coconut_where_a_0 + _coconut_where_b_0, _coconut_where_e_1)  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #278 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _minus(x: Scientific, y: Scientific) -> Scientific:  #283 (line in Coconut source)
    return _coconut_tail_call_of(_plus)(x, -y)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minus)  #283 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _times(x: Scientific, y: Scientific) -> Scientific:  #286 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(x.coefficient * y.coefficient, x.base10Exponent + y.base10Exponent)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #286 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _divided(x: Scientific, y: Scientific) -> Scientific:  #290 (line in Coconut source)
    _coconut_where_q_0 = _from_rational(_Fraction(x.coefficient, y.coefficient))  #294 (line in Coconut source)


    return _coconut_tail_call_of(Scientific)(  #291 (line in Coconut source)
        _coconut_where_q_0.coefficient, _coconut_where_q_0.base10Exponent + x.base10Exponent - y.base10Exponent)  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #290 (line in Coconut source)


def _quotient(x: Scientific, y: Scientific) -> int:  #297 (line in Coconut source)
    _coconut_where_a_1, _coconut_where_b_1, _coconut_where___0 = _aligned(x, y)  #299 (line in Coconut source)


    return _coconut_where_a_1 // _coconut_where_b_1  #298 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotient)  #297 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _modulo(x: Scientific, y: Scientific) -> Scientific:  #302 (line in Coconut source)
    _coconut_where_a_2, _coconut_where_b_2, _coconut_where_e_2 = _aligned(x, y)  #304 (line in Coconut source)


    return _coconut_tail_call_of(Scientific)(_coconut_where_a_2 % _coconut_where_b_2, _coconut_where_e_2)  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modulo)  #302 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _power(x: Scientific, n: T.Any) -> T.Any:  #307 (line in Coconut source)

        _coconut_case_item_3 = n  #309 (line in Coconut source)
        if _coconut.isinstance(x, Scientific) and _coconut.bool():  #309 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, int)  #309 (line in Coconut source)
            c = x.coefficient  #309 (line in Coconut source)
            e = x.base10Exponent  #309 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_3  #309 (line in Coconut source)
            if _coconut_case_n_0 >= 0:  #309 (line in Coconut source)
                return Scientific(c**_coconut_case_n_0, e * _coconut_case_n_0)  #309 (line in Coconut source)
        if _coconut.isinstance(n, int):  #310 (line in Coconut source)
            _coconut_case_n_1 = n  #310 (line in Coconut source)
            return 1 / x**-_coconut_case_n_1  #310 (line in Coconut source)
        return float(x)**n  #311 (line in Coconut source)


# Rounding:


else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'Scientific', "n": 'T.Any', "return": 'T.Any'})  #307 (line in Coconut source)
    def _power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
        if not _coconut_match_check_4:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #309 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #309 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_30, Scientific, 'Scientific', 2)  #309 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_32[0]  #309 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_32[1]  #309 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_31, int):  #309 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_31  #309 (line in Coconut source)
                            if not _coconut_match_kwargs:  #309 (line in Coconut source)
                                _coconut_match_check_4 = True  #309 (line in Coconut source)
            if _coconut_match_check_4:  #309 (line in Coconut source)
                c = _coconut_match_set_name_c  #309 (line in Coconut source)
                e = _coconut_match_set_name_e  #309 (line in Coconut source)
                n = _coconut_match_set_name_n  #309 (line in Coconut source)
                if n >= 0:  #309 (line in Coconut source)

                    return _coconut_tail_call_of(Scientific)(c**n, e * n)  #309 (line in Coconut source)
                else:  #309 (line in Coconut source)
                    _coconut_match_check_4 = False  #309 (line in Coconut source)

        if not _coconut_match_check_4:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #310 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #310 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_34, int):  #310 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_34  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_4 = True  #310 (line in Coconut source)
            if _coconut_match_check_4:  #310 (line in Coconut source)
                x = _coconut_match_set_name_x  #310 (line in Coconut source)
                n = _coconut_match_set_name_n  #310 (line in Coconut source)

                return 1 / x**-n  #310 (line in Coconut source)

        if not _coconut_match_check_4:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #311 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #311 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_36  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_4 = True  #311 (line in Coconut source)
            if _coconut_match_check_4:  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)
                n = _coconut_match_set_name_n  #311 (line in Coconut source)

                return float(x)**n  #311 (line in Coconut source)






        if _coconut_match_check_4 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _power', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




if TYPE_CHECKING:  #317 (line in Coconut source)
    def _floor(x: Scientific) -> int:  #317 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #317 (line in Coconut source)
            if _coconut.isinstance(x, Scientific):  #317 (line in Coconut source)
                pass  #317 (line in Coconut source)
            else:  #317 (line in Coconut source)
                _coconut.match_must_be_total(x)  #317 (line in Coconut source)
        if _coconut.isinstance(x, Scientific):  #319 (line in Coconut source)
            _coconut_case_c_0 = x.coefficient  #319 (line in Coconut source)
            _coconut_case_e_0 = x.base10Exponent  #319 (line in Coconut source)
            if _coconut_case_e_0 >= 0:  #319 (line in Coconut source)
                return _coconut_case_c_0 * 10**_coconut_case_e_0  #319 (line in Coconut source)
        # (don't work out 10^-e if x is tiny)
        if not x or _magnitude(x) < 0:  #321 (line in Coconut source)
            return min(_sign(x), 0)  #321 (line in Coconut source)
        if _coconut.isinstance(x, Scientific):  #322 (line in Coconut source)
            _coconut_case_c_1 = x.coefficient  #322 (line in Coconut source)
            _coconut_case_e_1 = x.base10Exponent  #322 (line in Coconut source)
            return _coconut_case_c_1 // 10**-_coconut_case_e_1  #322 (line in Coconut source)


        raise _coconut.NotImplementedError  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Scientific', "return": 'int'})  #317 (line in Coconut source)
    def _floor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #317 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #317 (line in Coconut source)
        if not _coconut_match_check_5:  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #319 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, Scientific, 'Scientific', 2)  #319 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_38[0]  #319 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_38[1]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_5 = True  #319 (line in Coconut source)
            if _coconut_match_check_5:  #319 (line in Coconut source)
                c = _coconut_match_set_name_c  #319 (line in Coconut source)
                e = _coconut_match_set_name_e  #319 (line in Coconut source)
                if e >= 0:  #319 (line in Coconut source)

                    return c * 10**e  #319 (line in Coconut source)

                else:  #319 (line in Coconut source)
                    _coconut_match_check_5 = False  #319 (line in Coconut source)

        if not _coconut_match_check_5:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_5 = True  #321 (line in Coconut source)
            if _coconut_match_check_5:  #321 (line in Coconut source)
                x = _coconut_match_set_name_x  #321 (line in Coconut source)
                if not x or _magnitude(x) < 0:  #321 (line in Coconut source)

                    return min(_sign(x), 0)  #321 (line in Coconut source)
                else:  #321 (line in Coconut source)
                    _coconut_match_check_5 = False  #321 (line in Coconut source)

        if not _coconut_match_check_5:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #322 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Scientific, 'Scientific', 2)  #322 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_41[0]  #322 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_41[1]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_5 = True  #322 (line in Coconut source)
            if _coconut_match_check_5:  #322 (line in Coconut source)
                c = _coconut_match_set_name_c  #322 (line in Coconut source)
                e = _coconut_match_set_name_e  #322 (line in Coconut source)

                return c // 10**-e  #322 (line in Coconut source)



        if _coconut_match_check_5 is False:  #317 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _floor', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)




if TYPE_CHECKING:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def _round_to(x: Scientific, ndigits: _coconut.typing.Optional[int]) -> T.Any:  #325 (line in Coconut source)
        """round(x, ndigits), with halves rounded to even; an int if ndigits is None."""  #325 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #325 (line in Coconut source)
            if ndigits is None:  #325 (line in Coconut source)
                pass  #325 (line in Coconut source)
            else:  #325 (line in Coconut source)
                _coconut.match_unhandled(ndigits)  #325 (line in Coconut source)
                if _coconut.isinstance(x, Scientific):  #325 (line in Coconut source)
                    pass  #325 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #325 (line in Coconut source)
        if ndigits is None:  #328 (line in Coconut source)
            return int(_round_to(x, 0))  #328 (line in Coconut source)
        if x.base10Exponent >= -ndigits:  #329 (line in Coconut source)
            return x  #329 (line in Coconut source)
        if not x or _magnitude(x) < -ndigits - 1:  #330 (line in Coconut source)
            return Scientific(0, -ndigits)  #330 (line in Coconut source)
        if _coconut.isinstance(x, Scientific):  #331 (line in Coconut source)
            c = x.coefficient  #331 (line in Coconut source)
            e = x.base10Exponent  #331 (line in Coconut source)
            return Scientific(  #331 (line in Coconut source)
                _pyround(_Fraction(c, 10**(-ndigits - e))), -ndigits)  #332 (line in Coconut source)


        # Conversions:


        raise _coconut.NotImplementedError  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    @_coconut_match_params('0 x, ndigits', {"x": 'Scientific', "ndigits": '_coconut.typing.Optional[int]', "return": 'T.Any'})  #325 (line in Coconut source)
    def _round_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)
        """round(x, ndigits), with halves rounded to even; an int if ndigits is None."""  #325 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #325 (line in Coconut source)
        if not _coconut_match_check_6:  #328 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                if _coconut_match_args[1] is None:  #328 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_6 = True  #328 (line in Coconut source)
            if _coconut_match_check_6:  #328 (line in Coconut source)
                x = _coconut_match_set_name_x  #328 (line in Coconut source)

                return int(_round_to(x, 0))  #328 (line in Coconut source)

        if not _coconut_match_check_6:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ndigits" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #329 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ndigits")  #329 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #329 (line in Coconut source)
                _coconut_match_set_name_ndigits = _coconut_match_temp_43  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_6 = True  #329 (line in Coconut source)
            if _coconut_match_check_6:  #329 (line in Coconut source)
                x = _coconut_match_set_name_x  #329 (line in Coconut source)
                ndigits = _coconut_match_set_name_ndigits  #329 (line in Coconut source)
                if x.base10Exponent >= -ndigits:  #329 (line in Coconut source)

                    return x  #329 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_6 = False  #329 (line in Coconut source)

        if not _coconut_match_check_6:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ndigits" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #330 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ndigits")  #330 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #330 (line in Coconut source)
                _coconut_match_set_name_ndigits = _coconut_match_temp_45  #330 (line in Coconut source)
                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                    _coconut_match_check_6 = True  #330 (line in Coconut source)
            if _coconut_match_check_6:  #330 (line in Coconut source)
                x = _coconut_match_set_name_x  #330 (line in Coconut source)
                ndigits = _coconut_match_set_name_ndigits  #330 (line in Coconut source)
                if not x or _magnitude(x) < -ndigits - 1:  #330 (line in Coconut source)

                    return _coconut_tail_call_of(Scientific)(0, -ndigits)  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_6 = False  #330 (line in Coconut source)

        if not _coconut_match_check_6:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ndigits" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #331 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ndigits")  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #331 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_46, Scientific, 'Scientific', 2)  #331 (line in Coconut source)
                    _coconut_match_set_name_ndigits = _coconut_match_temp_47  #331 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_48[0]  #331 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_48[1]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_6 = True  #331 (line in Coconut source)
            if _coconut_match_check_6:  #331 (line in Coconut source)
                c = _coconut_match_set_name_c  #331 (line in Coconut source)
                e = _coconut_match_set_name_e  #331 (line in Coconut source)
                ndigits = _coconut_match_set_name_ndigits  #331 (line in Coconut source)

                return _coconut_tail_call_of(Scientific)(  #331 (line in Coconut source)
                    _pyround(_Fraction(c, 10**(-ndigits - e))), -ndigits)  #332 (line in Coconut source)






        if _coconut_match_check_6 is False:  #325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _round_to', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)




def _ratio(x: Scientific) -> (_coconut.typing.Tuple[int, int]):  #339 (line in Coconut source)
    return (x.coefficient * 10**max(x.base10Exponent, 0), 10**max(-x.base10Exponent, 0))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #339 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    def _terminating(x: _Fraction) -> Maybe[Scientific]:  #343 (line in Coconut source)
        """x, if its decimal expansion ends."""  #343 (line in Coconut source)

        if x.denominator == 1:  #346 (line in Coconut source)
            return Just(Scientific(x.numerator))  #346 (line in Coconut source)
        # (if d divides any power of 10, it divides 10^places, as it has fewer
        #  than places factors of 2 and of 5)
        places = x.denominator.bit_length()  #350 (line in Coconut source)
        c, r = divmod(x.numerator * 10**places, x.denominator)  #351 (line in Coconut source)
        return Just(_stripped(c, -places)) if r == 0 else nothing  #352 (line in Coconut source)


else:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_Fraction', "return": 'Maybe[Scientific]'})  #343 (line in Coconut source)
    def _terminating(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)
        """x, if its decimal expansion ends."""  #343 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #343 (line in Coconut source)
        if not _coconut_match_check_7:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_7 = True  #346 (line in Coconut source)
            if _coconut_match_check_7:  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)
                if x.denominator == 1:  #346 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Scientific(x.numerator))  #346 (line in Coconut source)


                else:  #346 (line in Coconut source)
                    _coconut_match_check_7 = False  #346 (line in Coconut source)

        if not _coconut_match_check_7:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #349 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_7 = True  #349 (line in Coconut source)
            if _coconut_match_check_7:  #349 (line in Coconut source)
                x = _coconut_match_set_name_x  #349 (line in Coconut source)

                places = x.denominator.bit_length()  #350 (line in Coconut source)
                c, r = divmod(x.numerator * 10**places, x.denominator)  #351 (line in Coconut source)
                if r == 0:  #352 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_stripped(c, -places))  #352 (line in Coconut source)
                return nothing  #352 (line in Coconut source)



        if _coconut_match_check_7 is False:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _terminating', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)




if TYPE_CHECKING:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def _from_rational(x: _Fraction) -> Scientific:  #355 (line in Coconut source)

        _coconut_case_match_to_0 = _terminating(x)  #356 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #358 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #358 (line in Coconut source)
            s = _coconut_sentinel  #358 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #358 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #358 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_51[0]  #358 (line in Coconut source)
                _coconut_case_match_check_0 = True  #358 (line in Coconut source)
        if _coconut_case_match_check_0:  #358 (line in Coconut source)
            s = _coconut_match_set_name_s  #358 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #358 (line in Coconut source)
            return s  #358 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #359 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #359 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                if _coconut_match_temp_52 is not None:  #359 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #359 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #359 (line in Coconut source)
                return error(  #359 (line in Coconut source)
                    f"Data.Scientific.fromRational: {x} has a repeating decimal expansion, which a Scientific can't hold"  #360 (line in Coconut source)
                    + " (convert to a float instead, or use fromRationalRepetend)")  #361 (line in Coconut source)


        # Repeating decimals. Without the powers of 2 and 5 in its denominator, 1/d
        #  repeats from its first digit, and it does so after as many digits as it
        #  takes for 10^digits to be 1 more than a multiple of d.


        if _coconut_case_match_check_0 is False:  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #357 (line in Coconut source)
                    _coconut.match_already_handled()  #357 (line in Coconut source)
                else:  #357 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #357 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #357 (line in Coconut source)

        raise _coconut_MatchError('case(x) = match _terminating(x):', _coconut_case_match_to_0)  #357 (line in Coconut source)

else:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_Fraction', "return": 'Scientific'})  #355 (line in Coconut source)
    def _from_rational(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        if not _coconut_match_check_8:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #357 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_53  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_8 = True  #357 (line in Coconut source)
            if _coconut_match_check_8:  #357 (line in Coconut source)
                x = _coconut_match_set_name_x  #357 (line in Coconut source)

                _coconut_case_match_to_0 = _terminating(x)  #358 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #358 (line in Coconut source)
                if TYPE_CHECKING:  #358 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #358 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #358 (line in Coconut source)
                    s = _coconut_sentinel  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #358 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #358 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_51[0]  #358 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #358 (line in Coconut source)
                if _coconut_case_match_check_0:  #358 (line in Coconut source)
                    s = _coconut_match_set_name_s  #358 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #358 (line in Coconut source)
                    return s  #358 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #359 (line in Coconut source)
                    if TYPE_CHECKING:  #359 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #359 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #359 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #359 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #359 (line in Coconut source)
                        return _coconut_tail_call_of(error)(  #359 (line in Coconut source)
                            f"Data.Scientific.fromRational: {x} has a repeating decimal expansion, which a Scientific can't hold"  #360 (line in Coconut source)
                            + " (convert to a float instead, or use fromRationalRepetend)")  #361 (line in Coconut source)







                if _coconut_case_match_check_0 is False:  #357 (line in Coconut source)
                    if TYPE_CHECKING:  #357 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #357 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #357 (line in Coconut source)
                            _coconut.match_already_handled()  #357 (line in Coconut source)
                        else:  #357 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #357 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #357 (line in Coconut source)

                raise _coconut_MatchError('case(x) = match _terminating(x):', _coconut_case_match_to_0)  #357 (line in Coconut source)


        if _coconut_match_check_8 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_rational', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




@_coconut_tco  #370 (line in Coconut source)
def _split(d: int, start: int=0) -> (_coconut.typing.Tuple[int, int]):  #370 (line in Coconut source)
    """Where the digits of a fraction with denominator d start to repeat, and d without its factors of 2 and 5."""  #371 (line in Coconut source)
    while True:  #370 (line in Coconut source)
        shared = _math.gcd(d, 10)  #372 (line in Coconut source)
        if shared == 1:  #373 (line in Coconut source)
            return (start, d)  #374 (line in Coconut source)
        try:  #375 (line in Coconut source)
            _coconut_tre_check_0 = _split is _coconut_recursive_func_1  #375 (line in Coconut source)
        except _coconut.NameError:  #375 (line in Coconut source)
            _coconut_tre_check_0 = False  #375 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #375 (line in Coconut source)
            (d, start,) = (d // shared, start + 1,)  #375 (line in Coconut source)
            continue  #375 (line in Coconut source)
        else:  #375 (line in Coconut source)
            return _coconut_tail_call_of(_split)(d // shared, start + 1)  #375 (line in Coconut source)
        return None  #370 (line in Coconut source)


_coconut_recursive_func_1 = _split  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #370 (line in Coconut source)


def _period(d: int, limit: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[int]:  #378 (line in Coconut source)
    """How many digits 1/d repeats (0 for an integer), or None if it's more than limit."""  #379 (line in Coconut source)
    _coconut_where_lengths_0 = count(1) if limit is None else range(1, limit + 1)  #381 (line in Coconut source)
    _coconut_where_powers_0 = iterate((lambda r: r * 10 % d), 10 % d)  #382 (line in Coconut source)


    return 0 if d == 1 else next((n for n, r in zip(_coconut_where_lengths_0, _coconut_where_powers_0) if r == 1), None)  #380 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_period)  #378 (line in Coconut source)


if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def _expansion(limit: _coconut.typing.Optional[int], x: _Fraction) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]:  #385 (line in Coconut source)

        if x < 0:  #390 (line in Coconut source)
            _coconut_case_match_to_1 = _expansion(limit, -x)  #391 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #391 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #391 (line in Coconut source)
                s = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_case_rest_0 = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #391 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #391 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54[0]  #391 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2):  #391 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_55[0]  #391 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #391 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_case_match_check_1:  #391 (line in Coconut source)
                s = _coconut_match_set_name_s  #391 (line in Coconut source)
                _coconut_case_rest_0 = _coconut_match_set_name_rest  #391 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #391 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((s, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #391 (line in Coconut source)
                return Left((-s, -_coconut_case_rest_0))  #391 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #392 (line in Coconut source)
                if TYPE_CHECKING:  #392 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #392 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #392 (line in Coconut source)
                    _coconut_match_set_name_repetend = _coconut_sentinel  #392 (line in Coconut source)
                    s = _coconut_sentinel  #392 (line in Coconut source)
                    repetend = _coconut_sentinel  #392 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #392 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #392 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #392 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56[0]  #392 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 2):  #392 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_57[0]  #392 (line in Coconut source)
                            _coconut_match_set_name_repetend = _coconut_match_temp_57[1]  #392 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #392 (line in Coconut source)
                if _coconut_case_match_check_1:  #392 (line in Coconut source)
                    s = _coconut_match_set_name_s  #392 (line in Coconut source)
                    repetend = _coconut_match_set_name_repetend  #392 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #392 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, repetend))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #392 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #392 (line in Coconut source)
                    return Right((-s, repetend))  #392 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #390 (line in Coconut source)
                if TYPE_CHECKING:  #390 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #390 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #390 (line in Coconut source)
                        _coconut.match_already_handled()  #390 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #390 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)
                        _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_1))[0]  #390 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #390 (line in Coconut source)
                            _coconut.match_already_handled()  #390 (line in Coconut source)
                        else:  #390 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #390 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #390 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #390 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_1))[0]  #390 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #390 (line in Coconut source)
                            _coconut.match_already_handled()  #390 (line in Coconut source)
                        else:  #390 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #390 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #390 (line in Coconut source)
                    else:  #390 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #390 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)

            raise _coconut_MatchError('case(limit, x if x < 0) = match _expansion(limit, -x):', _coconut_case_match_to_1)  #390 (line in Coconut source)

        if limit is not None and limit <= 0:  #393 (line in Coconut source)
            return (Left((Scientific(0), x)) if x else Right((Scientific(0), nothing)))  #394 (line in Coconut source)
        start, _coconut_case_rest_1 = _split(x.denominator)  #397 (line in Coconut source)
        period = _period(_coconut_case_rest_1, limit)  #398 (line in Coconut source)
        if period is None:  #399 (line in Coconut source)
            return _cut_off(x, T.cast(int, limit) - 1)  #400 (line in Coconut source)
        end = start + period  #401 (line in Coconut source)
        whole = _math.floor(x * 10**end)  #402 (line in Coconut source)
        # (a last digit of 0 doesn't count towards the limit)
        if limit is not None and end - (whole % 10 == 0) >= limit:  #404 (line in Coconut source)
            return _cut_off(x, limit - 1)  #405 (line in Coconut source)
        return Right((Scientific(whole, -end), Just(start) if period else nothing))  #406 (line in Coconut source)


else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('0 limit, x', {"limit": '_coconut.typing.Optional[int]', "x": '_Fraction', "return": 'Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]'})  #385 (line in Coconut source)
    def _expansion(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #385 (line in Coconut source)
        if not _coconut_match_check_9:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #390 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #390 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_58  #390 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_9 = True  #390 (line in Coconut source)
            if _coconut_match_check_9:  #390 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #390 (line in Coconut source)
                x = _coconut_match_set_name_x  #390 (line in Coconut source)
                if x < 0:  #390 (line in Coconut source)

                    _coconut_case_match_to_1 = _expansion(limit, -x)  #391 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #391 (line in Coconut source)
                    if TYPE_CHECKING:  #391 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #391 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_sentinel  #391 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #391 (line in Coconut source)
                        s = _coconut_sentinel  #391 (line in Coconut source)
                        rest = _coconut_sentinel  #391 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #391 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #391 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_temp_54[0]  #391 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2):  #391 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_55[0]  #391 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #391 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #391 (line in Coconut source)
                    if _coconut_case_match_check_1:  #391 (line in Coconut source)
                        s = _coconut_match_set_name_s  #391 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #391 (line in Coconut source)
                    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #391 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((s, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #391 (line in Coconut source)
                        return _coconut_tail_call_of(Left)((-s, -rest))  #391 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #392 (line in Coconut source)
                        if TYPE_CHECKING:  #392 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #392 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_sentinel  #392 (line in Coconut source)
                            _coconut_match_set_name_repetend = _coconut_sentinel  #392 (line in Coconut source)
                            s = _coconut_sentinel  #392 (line in Coconut source)
                            repetend = _coconut_sentinel  #392 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #392 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #392 (line in Coconut source)
                            if _coconut_match_temp_56 is not None:  #392 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_56[0]  #392 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 2):  #392 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_57[0]  #392 (line in Coconut source)
                                    _coconut_match_set_name_repetend = _coconut_match_temp_57[1]  #392 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #392 (line in Coconut source)
                        if _coconut_case_match_check_1:  #392 (line in Coconut source)
                            s = _coconut_match_set_name_s  #392 (line in Coconut source)
                            repetend = _coconut_match_set_name_repetend  #392 (line in Coconut source)
                        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #392 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, repetend))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #392 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #392 (line in Coconut source)
                            return _coconut_tail_call_of(Right)((-s, repetend))  #392 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #390 (line in Coconut source)
                        if TYPE_CHECKING:  #390 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #390 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #390 (line in Coconut source)
                                _coconut.match_already_handled()  #390 (line in Coconut source)
                            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #390 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)
                                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_1))[0]  #390 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #390 (line in Coconut source)
                                    _coconut.match_already_handled()  #390 (line in Coconut source)
                                else:  #390 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #390 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #390 (line in Coconut source)
                            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #390 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)
                                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_1))[0]  #390 (line in Coconut source)
                                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #390 (line in Coconut source)
                                    _coconut.match_already_handled()  #390 (line in Coconut source)
                                else:  #390 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #390 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #390 (line in Coconut source)
                            else:  #390 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_1)  #390 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)

                    raise _coconut_MatchError('case(limit, x if x < 0) = match _expansion(limit, -x):', _coconut_case_match_to_1)  #390 (line in Coconut source)

                else:  #390 (line in Coconut source)
                    _coconut_match_check_9 = False  #390 (line in Coconut source)

        if not _coconut_match_check_9:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #393 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_60  #393 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_9 = True  #393 (line in Coconut source)
            if _coconut_match_check_9:  #393 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #393 (line in Coconut source)
                x = _coconut_match_set_name_x  #393 (line in Coconut source)
                if limit is not None and limit <= 0:  #393 (line in Coconut source)

                    if x:  #394 (line in Coconut source)
                        return _coconut_tail_call_of(Left)((Scientific(0), x))  #394 (line in Coconut source)
                    return _coconut_tail_call_of(Right)((Scientific(0), nothing))  #394 (line in Coconut source)
                else:  #393 (line in Coconut source)
                    _coconut_match_check_9 = False  #393 (line in Coconut source)

        if not _coconut_match_check_9:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #396 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #396 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_62  #396 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_9 = True  #396 (line in Coconut source)
            if _coconut_match_check_9:  #396 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #396 (line in Coconut source)
                x = _coconut_match_set_name_x  #396 (line in Coconut source)

                start, rest = _split(x.denominator)  #397 (line in Coconut source)
                period = _period(rest, limit)  #398 (line in Coconut source)
                if period is None:  #399 (line in Coconut source)
                    return _coconut_tail_call_of(_cut_off)(x, T.cast(int, limit) - 1)  #400 (line in Coconut source)
                end = start + period  #401 (line in Coconut source)
                whole = _math.floor(x * 10**end)  #402 (line in Coconut source)

                if limit is not None and end - (whole % 10 == 0) >= limit:  #404 (line in Coconut source)
                    return _coconut_tail_call_of(_cut_off)(x, limit - 1)  #405 (line in Coconut source)
                return _coconut_tail_call_of(Right)((Scientific(whole, -end), Just(start) if period else nothing))  #406 (line in Coconut source)



        if _coconut_match_check_9 is False:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expansion', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)




@_coconut_tco  #409 (line in Coconut source)
def _cut_off(x: _Fraction, places: int) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), T.Any]:  #409 (line in Coconut source)
    _coconut_where_s_0 = Scientific(_math.floor(x * 10**places), -places)  #411 (line in Coconut source)


    return _coconut_tail_call_of(Left)((_coconut_where_s_0, x - _Fraction(_coconut_where_s_0)))  #410 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut_off)  #409 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def fromRationalRepetend(  #414 (line in Coconut source)
    limit: Maybe[int],  #415 (line in Coconut source)
    rational: _coconut.typing.Union[_Fraction, int]  #416 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]:  #417 (line in Coconut source)
    """
    fromRationalRepetend :: Maybe Int -> Rational -> Either (Scientific, Rational) (Scientific, Maybe Int)
    -- the digits of a Rational up to the end of the first repetition, and
    --  where the part that repeats starts, or Nothing if they just end:
    --  1/28 is 0.03(571428), so it's Right((3.571428e-2, Just(2))). If that
    --  takes more than limit digits, Left of fewer digits and the remainder.
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(_expansion)(maybe(None, ident, limit), _Fraction(rational))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRationalRepetend)  #414 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def fromRationalRepetendLimited(  #428 (line in Coconut source)
    limit: int,  #429 (line in Coconut source)
    rational: _coconut.typing.Union[_Fraction, int]  #430 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[Scientific, _Fraction]), (_coconut.typing.Tuple[Scientific, Maybe[int]])]:  #431 (line in Coconut source)
    """
    fromRationalRepetendLimited :: Int -> Rational -> Either (Scientific, Rational) (Scientific, Maybe Int)
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(_expansion)(limit, _Fraction(rational))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRationalRepetendLimited)  #428 (line in Coconut source)


def fromRationalRepetendUnlimited(  #438 (line in Coconut source)
    rational: _coconut.typing.Union[_Fraction, int]) -> (  #439 (line in Coconut source)
    _coconut.typing.Tuple[Scientific, Maybe[int]]):  #440 (line in Coconut source)
    """
    fromRationalRepetendUnlimited :: Rational -> (Scientific, Maybe Int)
    -- (1/d can have as many as d - 1 digits)
    """  #444 (line in Coconut source)
    return T.cast(T.Any, _expansion(None, _Fraction(rational))).x  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRationalRepetendUnlimited)  #438 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def toRationalRepetend(x: Scientific, start: int) -> _Fraction:  #448 (line in Coconut source)
    """
    toRationalRepetend :: Scientific -> Int -> Rational
    -- the number whose digits after the decimal point repeat forever from
    --  the one at start (from 0): toRationalRepetend(0.03571428, 2) == 1/28
    """  #453 (line in Coconut source)
    _coconut_where_places_0 = -x.base10Exponent  #463 (line in Coconut source)
    _coconut_where_fixed_0, _coconut_where_repeating_0 = divmod(abs(x.coefficient), 10**max(_coconut_where_places_0 - start, 0))  #464 (line in Coconut source)


    if start < 0:  #455 (line in Coconut source)
        return _coconut_tail_call_of(error)("toRationalRepetend: Negative repetend index!")  #455 (line in Coconut source)
    if start >= _coconut_where_places_0:  #456 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #456 (line in Coconut source)
                "toRationalRepetend: Repetend index >= than number of digits in the fractional part!")  #457 (line in Coconut source)
    return _sign(x) * (  #459 (line in Coconut source)
            _coconut_where_fixed_0 + _Fraction(_coconut_where_repeating_0, 10**(_coconut_where_places_0 - start) - 1)  #460 (line in Coconut source)
        ) / 10**start  #461 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRationalRepetend)  #448 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def unsafeFromRational(rational: _coconut.typing.Union[_Fraction, int]) -> Scientific:  #467 (line in Coconut source)
    """
    unsafeFromRational :: Rational -> Scientific
    -- raises an ErrorCall if the digits never end (in Haskell, it loops)
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(_from_rational)(_Fraction(rational))  #472 (line in Coconut source)


# Floats and integers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromRational)  #467 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def fromFloatDigits(x: float) -> Scientific:  #478 (line in Coconut source)
    """
    fromFloatDigits :: RealFloat a => a -> Scientific
    -- the number that x is written as, which is the shortest one that rounds
    --  to x: fromFloatDigits(0.1) is a tenth
    """  #483 (line in Coconut source)
    _coconut_where_digits_0, _coconut_where_e_3 = floatToDigits(10, abs(x) if _math.isfinite(x) else 0.0)  #492 (line in Coconut source)


    if not _math.isfinite(x):  #486 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"Data.Scientific.fromFloatDigits: {x} isn't a finite number")  #485 (line in Coconut source)
    if x < 0:  #487 (line in Coconut source)
        return -fromFloatDigits(-x)  #487 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(  #488 (line in Coconut source)
            reduce(lambda n, d: n * 10 + d, _coconut_where_digits_0, 0), _coconut_where_e_3 - len(_coconut_where_digits_0) if x else 0)  #489 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFloatDigits)  #478 (line in Coconut source)


if TYPE_CHECKING:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    def toBoundedRealFloat(x: Scientific) -> Either[float, float]:  #495 (line in Coconut source)
        """
    toBoundedRealFloat :: RealFloat a => Scientific -> Either a a
    -- the nearest float, or Left of an infinity or a 0 if x is too large or
    --  too small to be a float
    """  #495 (line in Coconut source)

        if not x:  #502 (line in Coconut source)
            return Right(0.0)  #502 (line in Coconut source)
        if _magnitude(x) > _float_info.max_10_exp:  #503 (line in Coconut source)
            return Left(_sign(x) * _math.inf)  #503 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #504 (line in Coconut source)
        if _magnitude(_coconut_case_x_6) < _float_info.min_10_exp - _float_info.dig - 2:  #506 (line in Coconut source)
            return Left(_sign(_coconut_case_x_6) * 0.0)  #507 (line in Coconut source)
        # (a number just above the largest float is too large to divide)
        _coconut_case_x_7 = _coconut_sentinel  #509 (line in Coconut source)
        return Right(safe_call((_coconut.operator.truediv), *_ratio(_coconut_case_x_7)).result_or(_sign(_coconut_case_x_7) * _math.inf))  #509 (line in Coconut source)


else:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Scientific', "return": 'Either[float, float]'})  #495 (line in Coconut source)
    def toBoundedRealFloat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)
        """
    toBoundedRealFloat :: RealFloat a => Scientific -> Either a a
    -- the nearest float, or Left of an infinity or a 0 if x is too large or
    --  too small to be a float
    """  #495 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #495 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #495 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #495 (line in Coconut source)
        if not _coconut_match_check_10:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #502 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_64  #502 (line in Coconut source)
                if not _coconut_match_kwargs:  #502 (line in Coconut source)
                    _coconut_match_check_10 = True  #502 (line in Coconut source)
            if _coconut_match_check_10:  #502 (line in Coconut source)
                x = _coconut_match_set_name_x  #502 (line in Coconut source)
                if not x:  #502 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(0.0)  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut_match_check_10 = False  #502 (line in Coconut source)

        if not _coconut_match_check_10:  #503 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #503 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #503 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_65  #503 (line in Coconut source)
                if not _coconut_match_kwargs:  #503 (line in Coconut source)
                    _coconut_match_check_10 = True  #503 (line in Coconut source)
            if _coconut_match_check_10:  #503 (line in Coconut source)
                x = _coconut_match_set_name_x  #503 (line in Coconut source)
                if _magnitude(x) > _float_info.max_10_exp:  #503 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_sign(x) * _math.inf)  #503 (line in Coconut source)
                else:  #503 (line in Coconut source)
                    _coconut_match_check_10 = False  #503 (line in Coconut source)

        if not _coconut_match_check_10:  #504 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #504 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #504 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #504 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_66  #504 (line in Coconut source)
                if not _coconut_match_kwargs:  #504 (line in Coconut source)
                    _coconut_match_check_10 = True  #504 (line in Coconut source)
            if _coconut_match_check_10:  #504 (line in Coconut source)
                x = _coconut_match_set_name_x  #504 (line in Coconut source)
                if _magnitude(x) < _float_info.min_10_exp - _float_info.dig - 2:  #506 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_sign(x) * 0.0)  #507 (line in Coconut source)

                else:  #506 (line in Coconut source)
                    _coconut_match_check_10 = False  #504 (line in Coconut source)

        if not _coconut_match_check_10:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #509 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #509 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #509 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #509 (line in Coconut source)
                if not _coconut_match_kwargs:  #509 (line in Coconut source)
                    _coconut_match_check_10 = True  #509 (line in Coconut source)
            if _coconut_match_check_10:  #509 (line in Coconut source)
                x = _coconut_match_set_name_x  #509 (line in Coconut source)

                return _coconut_tail_call_of(Right)(safe_call((_coconut.operator.truediv), *_ratio(x)).result_or(_sign(x) * _math.inf))  #509 (line in Coconut source)



        if _coconut_match_check_10 is False:  #495 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toBoundedRealFloat', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)




@_coconut_tco  #512 (line in Coconut source)
def toRealFloat(x: Scientific) -> float:  #512 (line in Coconut source)
    """
    toRealFloat :: RealFloat a => Scientific -> a
    -- the nearest float, which is an infinity or 0 if x is too large or small
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(either)(ident, ident, toBoundedRealFloat(x))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRealFloat)  #512 (line in Coconut source)


def isInteger(x: Scientific) -> bool:  #520 (line in Coconut source)
    """
    isInteger :: Scientific -> Bool
    """  #523 (line in Coconut source)
    return x.base10Exponent >= 0 or normalize(x).base10Exponent >= 0  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInteger)  #520 (line in Coconut source)


def isFloating(x: Scientific) -> bool:  #527 (line in Coconut source)
    """
    isFloating :: Scientific -> Bool
    -- whether x has any digits after the decimal point
    """  #531 (line in Coconut source)
    return not isInteger(x)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFloating)  #527 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", bound='int', infer_variance=True)  #535 (line in Coconut source)

@_coconut_tco  #541 (line in Coconut source)
def toBoundedInteger(tp: type[_coconut_typevar_I_0], x: Scientific) -> Maybe[_coconut_typevar_I_0]:  #535 (line in Coconut source)
    """
    toBoundedInteger :: (Integral i, Bounded i) => Scientific -> Maybe i
    -- x as a tp (such as Int64 or Word8), if it's an integer that fits in
    --  one. This is safe for any x, except that if tp is int or Natural,
    --  which are unbounded, 1e1000000000 fits.
    """  #541 (line in Coconut source)
    _coconut_where_lowest_0, _coconut_where_highest_0 = _bounds(tp)  #543 (line in Coconut source)
    _coconut_where_fits_0 = isInteger(x) and _coconut_where_lowest_0 <= x <= _coconut_where_highest_0  #544 (line in Coconut source)


    if _coconut_where_fits_0:  #542 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tp(int(x)))  #542 (line in Coconut source)
    return nothing  #542 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBoundedInteger)  #535 (line in Coconut source)


if TYPE_CHECKING:  #547 (line in Coconut source)
    def _bounds(tp: type[int]) -> (_coconut.typing.Tuple[_coconut.typing.Union[int, float], _coconut.typing.Union[int, float]]):  #547 (line in Coconut source)

        if _coconut.bool():  #549 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #549 (line in Coconut source)
            return (int(minBound(_coconut_case_tp_0)), int(maxBound(_coconut_case_tp_0)))  #549 (line in Coconut source)
        if _coconut.bool():  #550 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #550 (line in Coconut source)
            return (0, _math.inf)  #550 (line in Coconut source)
        return (-_math.inf, _math.inf)  #551 (line in Coconut source)


else:  #547 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'type[int]', "return": '(_coconut.typing.Tuple[_coconut.typing.Union[int, float], _coconut.typing.Union[int, float]])'})  #547 (line in Coconut source)
    def _bounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #547 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #547 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #547 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #547 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #547 (line in Coconut source)
        if not _coconut_match_check_11:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #549 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #549 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_68, FixedInt):  #549 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_68  #549 (line in Coconut source)
                    if not _coconut_match_kwargs:  #549 (line in Coconut source)
                        _coconut_match_check_11 = True  #549 (line in Coconut source)
            if _coconut_match_check_11:  #549 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #549 (line in Coconut source)

                return (int(minBound(tp)), int(maxBound(tp)))  #549 (line in Coconut source)

        if not _coconut_match_check_11:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #550 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #550 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #550 (line in Coconut source)
                if (issubclass)(_coconut_match_temp_69, Natural):  #550 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_69  #550 (line in Coconut source)
                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                        _coconut_match_check_11 = True  #550 (line in Coconut source)
            if _coconut_match_check_11:  #550 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #550 (line in Coconut source)

                return (0, _math.inf)  #550 (line in Coconut source)

        if not _coconut_match_check_11:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            if _coconut_match_args_len == 1:  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_11 = True  #551 (line in Coconut source)
            if _coconut_match_check_11:  #551 (line in Coconut source)

                return (-_math.inf, _math.inf)  #551 (line in Coconut source)



        if _coconut_match_check_11 is False:  #547 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounds', _coconut_match_args, _coconut_match_kwargs)  #547 (line in Coconut source)




@_coconut_tco  #554 (line in Coconut source)
def floatingOrInteger(x: Scientific) -> Either[float, int]:  #554 (line in Coconut source)
    """
    floatingOrInteger :: (RealFloat r, Integral i) => Scientific -> Either r i
    """  #557 (line in Coconut source)
    if isInteger(x):  #558 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(x))  #558 (line in Coconut source)
    return _coconut_tail_call_of(Left)(toRealFloat(x))  #558 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatingOrInteger)  #554 (line in Coconut source)


def toDecimalDigits(x: Scientific) -> (_coconut.typing.Tuple[T.List[int], int]):  #564 (line in Coconut source)
    """
    toDecimalDigits :: Scientific -> ([Int], Int)
    -- toDecimalDigits(x) for x >= 0 is (digits, e) such that
    --  x == 0.d1d2...dn * 10^e, as in Numeric's floatToDigits
    """  #569 (line in Coconut source)
    _coconut_where_c_0, _coconut_where_e_4 = normalize(x)  #571 (line in Coconut source)
    _coconut_where_digits_1 = str(_coconut_where_c_0)  #572 (line in Coconut source)


    return ([0,], 0) if not x else ([int(d) for d in _coconut_where_digits_1], len(_coconut_where_digits_1) + _coconut_where_e_4)  #570 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDecimalDigits)  #564 (line in Coconut source)


if TYPE_CHECKING:  #575 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    def formatScientific(fmt: FPFormat, decs: Maybe[int], x: Scientific) -> str:  #575 (line in Coconut source)
        """
    formatScientific :: FPFormat -> Maybe Int -> Scientific -> String
    -- in scientific notation (Exponent()), as a plain decimal (Fixed()), or
    --  whichever show would use (Generic()), with the given number of digits
    --  after the decimal point, or as many as needed
    """  #575 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #575 (line in Coconut source)
            if _coconut.isinstance(fmt, _coconut.unhandled_data_type(Exponent, 0)[0] or Exponent) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(Fixed, 0)[0] or Fixed) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(Generic, 0)[0] or Generic):  #575 (line in Coconut source)
                pass  #575 (line in Coconut source)
            else:  #575 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #575 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Exponent, 'Exponent', 0)  # type: _coconut_matched_fields  #584 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Fixed, 'Fixed', 0)  # type: _coconut_matched_fields  #585 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Generic, 'Generic', 0)  # type: _coconut_matched_fields  #586 (line in Coconut source)
        if x.coefficient < 0:  #583 (line in Coconut source)
            return "-" + formatScientific(fmt, decs, -x)  #583 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Exponent, _coconut.typing.cast(Exponent, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #584 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_3):  #584 (line in Coconut source)
            return _fmt_exponent(*toDecimalDigits(x), fmap(_coconut_partial(max, 1), decs))  #584 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Fixed, _coconut.typing.cast(Fixed, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #585 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_4):  #585 (line in Coconut source)
            return _fmt_fixed(*toDecimalDigits(x), decs)  #585 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Generic, _coconut.typing.cast(Generic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #586 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_5):  #586 (line in Coconut source)
            _, e = toDecimalDigits(x)  #587 (line in Coconut source)
            return formatScientific(Fixed() if 0 <= e <= 7 else Exponent(), decs, x)  #588 (line in Coconut source)


        raise _coconut.NotImplementedError  #575 (line in Coconut source)
else:  #575 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    @_coconut_match_params('0 fmt, decs, x', {"fmt": 'FPFormat', "decs": 'Maybe[int]', "x": 'Scientific', "return": 'str'})  #575 (line in Coconut source)
    def formatScientific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)
        """
    formatScientific :: FPFormat -> Maybe Int -> Scientific -> String
    -- in scientific notation (Exponent()), as a plain decimal (Fixed()), or
    --  whichever show would use (Generic()), with the given number of digits
    --  after the decimal point, or as many as needed
    """  #575 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #575 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #575 (line in Coconut source)
        while True:  #575 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #575 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #575 (line in Coconut source)
            if not _coconut_match_check_12:  #583 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #583 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #583 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #583 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_70  #583 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_71  #583 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_72  #583 (line in Coconut source)
                    if not _coconut_match_kwargs:  #583 (line in Coconut source)
                        _coconut_match_check_12 = True  #583 (line in Coconut source)
                if _coconut_match_check_12:  #583 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #583 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #583 (line in Coconut source)
                    x = _coconut_match_set_name_x  #583 (line in Coconut source)
                    if x.coefficient < 0:  #583 (line in Coconut source)

                        return "-" + formatScientific(fmt, decs, -x)  #583 (line in Coconut source)
                    else:  #583 (line in Coconut source)
                        _coconut_match_check_12 = False  #583 (line in Coconut source)

            if not _coconut_match_check_12:  #584 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #584 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #584 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #584 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #584 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #584 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Exponent if TYPE_CHECKING or _coconut_type(Exponent) is _coconut_type else _coconut_checkable(Exponent)):  #584 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_73, Exponent, 'Exponent', 0)  # type: _coconut_matched_fields  #584 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_74  #584 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75  #584 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #584 (line in Coconut source)
                            if not _coconut_match_kwargs:  #584 (line in Coconut source)
                                _coconut_match_check_12 = True  #584 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #584 (line in Coconut source)
                            _coconut_match_check_12 = None  #584 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_73, Exponent, 'Exponent', 0, ())  #584 (line in Coconut source)
                if _coconut_match_check_12:  #584 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #584 (line in Coconut source)
                    x = _coconut_match_set_name_x  #584 (line in Coconut source)

                    return _coconut_tail_call_of(_fmt_exponent)(*toDecimalDigits(x), fmap(_coconut_partial(max, 1), decs))  #584 (line in Coconut source)

            if not _coconut_match_check_12:  #585 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #585 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #585 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0]  #585 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #585 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #585 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_77, Fixed if TYPE_CHECKING or _coconut_type(Fixed) is _coconut_type else _coconut_checkable(Fixed)):  #585 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_77, Fixed, 'Fixed', 0)  # type: _coconut_matched_fields  #585 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_78  #585 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_79  #585 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #585 (line in Coconut source)
                            if not _coconut_match_kwargs:  #585 (line in Coconut source)
                                _coconut_match_check_12 = True  #585 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #585 (line in Coconut source)
                            _coconut_match_check_12 = None  #585 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_77, Fixed, 'Fixed', 0, ())  #585 (line in Coconut source)
                if _coconut_match_check_12:  #585 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #585 (line in Coconut source)
                    x = _coconut_match_set_name_x  #585 (line in Coconut source)

                    return _coconut_tail_call_of(_fmt_fixed)(*toDecimalDigits(x), decs)  #585 (line in Coconut source)

            if not _coconut_match_check_12:  #586 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #586 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #586 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #586 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #586 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, Generic if TYPE_CHECKING or _coconut_type(Generic) is _coconut_type else _coconut_checkable(Generic)):  #586 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_81, Generic, 'Generic', 0)  # type: _coconut_matched_fields  #586 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_82  #586 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_83  #586 (line in Coconut source)
                        if _coconut_match_temp_84 is not None:  #586 (line in Coconut source)
                            if not _coconut_match_kwargs:  #586 (line in Coconut source)
                                _coconut_match_check_12 = True  #586 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #586 (line in Coconut source)
                            _coconut_match_check_12 = None  #586 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_81, Generic, 'Generic', 0, ())  #586 (line in Coconut source)
                if _coconut_match_check_12:  #586 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #586 (line in Coconut source)
                    x = _coconut_match_set_name_x  #586 (line in Coconut source)

                    _, e = toDecimalDigits(x)  #587 (line in Coconut source)
                    try:  #588 (line in Coconut source)
                        _coconut_tre_check_0 = formatScientific is _coconut_recursive_func_2  #588 (line in Coconut source)
                    except _coconut.NameError:  #588 (line in Coconut source)
                        _coconut_tre_check_0 = False  #588 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #588 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(Fixed() if 0 <= e <= 7 else Exponent(), decs, x)  #588 (line in Coconut source)
                        continue  #588 (line in Coconut source)
                    else:  #588 (line in Coconut source)
                        return _coconut_tail_call_of(formatScientific)(Fixed() if 0 <= e <= 7 else Exponent(), decs, x)  #588 (line in Coconut source)




            if not _coconut_match_check_12:  #575 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def formatScientific', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_0)  #575 (line in Coconut source)
            return None  #575 (line in Coconut source)

    _coconut_recursive_func_2 = formatScientific  #575 (line in Coconut source)



@_coconut_tco  #591 (line in Coconut source)
def _number(sign: str, whole: str, fraction: str, power: str) -> Scientific:  #591 (line in Coconut source)
    """The number that's written as those pieces."""  #592 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(int(sign + whole + fraction), int(power or 0) - len(fraction))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #591 (line in Coconut source)


_syntax = _re.compile(r"([+-]?)([0-9]+)(?:\.([0-9]+))?(?:[eE]([+-]?[0-9]+))?")  #596 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def _from_text(s: str) -> Maybe[Scientific]:  #599 (line in Coconut source)
    """The number that s is, for the modules that find numbers in text in their own ways."""  #600 (line in Coconut source)
    _coconut_where_m_0 = _syntax.fullmatch(s)  #602 (line in Coconut source)


    if _coconut_where_m_0 is None:  #601 (line in Coconut source)
        return nothing  #601 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_number(*_coconut_where_m_0.groups("")))  #601 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_text)  #599 (line in Coconut source)


def _simplest(x: Scientific) -> _coconut.typing.Union[float, Scientific]:  #605 (line in Coconut source)
    """x as a float, if that would be written in the same way, for the modules that prefer Python's numbers."""  #606 (line in Coconut source)
    _coconut_where_near_0 = toRealFloat(x)  #608 (line in Coconut source)


    return _coconut_where_near_0 if _math.isfinite(_coconut_where_near_0) and fromFloatDigits(_coconut_where_near_0) == x else x  #607 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplest)  #605 (line in Coconut source)


_digits: ReadP[str] = munch1(((lambda _: _ in "0123456789") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "0123456789")))  #611 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #611 (line in Coconut source)

_sign_char: ReadP[str] = option("", satisfy(((lambda _: _ in "+-") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "+-"))))  #613 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #613 (line in Coconut source)


_fraction: ReadP[str] = (seqAr)(char("."), _digits)  #616 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #616 (line in Coconut source)

_exponent: ReadP[str] = (seqAr)(satisfy(((lambda _: _ in "eE") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "eE"))), liftA2((_coconut.operator.add), _sign_char, _digits))  #618 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #618 (line in Coconut source)


@do  #621 (line in Coconut source)
@_coconut_lazy_annotated  #622 (line in Coconut source)
async def _scientific() -> ReadP[Scientific]:  #622 (line in Coconut source)
    sign = await _sign_char  #623 (line in Coconut source)
    whole = await _digits  #624 (line in Coconut source)
    fraction = await leftChoice(_fraction, ReadP.__pure__(""))  #625 (line in Coconut source)
    power = await option("", _exponent)  #626 (line in Coconut source)
    return pure(_number(sign, whole, fraction, power))  #627 (line in Coconut source)


#: scientificP :: ReadP Scientific
#: -- e.g. -3.0e-2 (of which -3.0 is also a parse)

scientificP: ReadP[Scientific] = _scientific()  #632 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #632 (line in Coconut source)

_reads = readParen(False, _coconut_partial(readP_to_S, (seqAr)(skipSpaces, scientificP)))  #634 (line in Coconut source)


__all__ = [  #637 (line in Coconut source)
    "FPFormat",  #638 (line in Coconut source)
    "Exponent",  #639 (line in Coconut source)
    "Fixed",  #640 (line in Coconut source)
    "Generic",  #641 (line in Coconut source)
    "scientific",  #642 (line in Coconut source)
    "Scientific",  #643 (line in Coconut source)
    "normalize",  #644 (line in Coconut source)
    "fromRationalRepetend",  #645 (line in Coconut source)
    "fromRationalRepetendLimited",  #646 (line in Coconut source)
    "fromRationalRepetendUnlimited",  #647 (line in Coconut source)
    "toRationalRepetend",  #648 (line in Coconut source)
    "unsafeFromRational",  #649 (line in Coconut source)
    "fromFloatDigits",  #650 (line in Coconut source)
    "toBoundedRealFloat",  #651 (line in Coconut source)
    "toRealFloat",  #652 (line in Coconut source)
    "isInteger",  #653 (line in Coconut source)
    "isFloating",  #654 (line in Coconut source)
    "toBoundedInteger",  #655 (line in Coconut source)
    "floatingOrInteger",  #656 (line in Coconut source)
    "toDecimalDigits",  #657 (line in Coconut source)
    "formatScientific",  #658 (line in Coconut source)
    "scientificP"]  #659 (line in Coconut source)
