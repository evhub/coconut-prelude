#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65e7cc32

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/Mod.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Mod (the mod package), and the residues of arithmoi's Math.NumberTheory.Moduli.Class:
modular arithmetic.

    Mod(7, 10) + 5                       # Mod(2, 10), which is shown as (2 `modulo` 10)
    1 / Mod(3, 10)                       # Mod(7, 10)
    Mod(3, 10) ^% (10 ** 100)            # Mod(1, 10)
    invertMod(Mod(4, 10))                # Nothing()

In Haskell, the modulus of a Mod is in its type; here, it's in the value. So a Mod does what
arithmoi's SomeMod does, whose modulus isn't known until it runs: a number beside a Mod is taken
by its modulus (as InfMod is), and two Mods with different moduli are taken by the greatest common
divisor of them, which is as much as is known about the result.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from fractions import Fraction as _Fraction  #17 (line in Coconut source)
from math import gcd as _gcd  #18 (line in Coconut source)

from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)



def _inverse(x: int, m: int) -> _coconut.typing.Optional[int]:  #25 (line in Coconut source)
    """The inverse of x by the modulus m, if x has one."""  #26 (line in Coconut source)
    return pow(x, -1, m) if _gcd(x, m) == 1 else None  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inverse)  #25 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Mod(_coconut.data_ops, _coconut.NamedTuple("Mod", [("unMod", 'int'), ("modulus", 'int')])):  #30 (line in Coconut source)
        pass  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_data_fields_Mod = _coconut.NamedTuple("Mod", [("unMod", 'int'), ("modulus", 'int')])  #30 (line in Coconut source)
class Mod(_coconut_data_fields_Mod):  #30 (line in Coconut source)
    """
    newtype Mod (m :: Nat)
    -- an int by a modulus: Mod(n, m) is Haskell's (fromInteger n :: Mod m)
    """  #34 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('unMod', 'modulus')  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        unMod: int  #30 (line in Coconut source)
        modulus: int  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMod, modulus,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if T.TYPE_CHECKING:  #35 (line in Coconut source)
        def __init__(self, unMod: int, modulus: int) -> None:  #36 (line in Coconut source)
            ...  #36 (line in Coconut source)


    def __new__(cls, unMod: int, modulus: int) -> T.Any:  #38 (line in Coconut source)
        if modulus < 1:  #39 (line in Coconut source)
            raise ValueError("Mod: the modulus must be positive")  #40 (line in Coconut source)
        return makedata(cls, unMod % modulus, modulus)  #41 (line in Coconut source)


    def _of(self, other: T.Any) -> T.Any:  #43 (line in Coconut source)
        """Another number by the modulus that it has in common with this one."""  #44 (line in Coconut source)
        _coconut_case_match_to_0 = other  #45 (line in Coconut source)
        if not TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #46 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #46 (line in Coconut source)
            m = _coconut.unmatched  #46 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Mod):  #46 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Mod, 'Mod', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #46 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0[1]  #46 (line in Coconut source)
                _coconut_case_match_check_0 = True  #46 (line in Coconut source)
        if _coconut_case_match_check_0:  #46 (line in Coconut source)
            m = _coconut_match_set_name_m  #46 (line in Coconut source)
        if _coconut_case_match_check_0 and not (m == self.modulus):  #46 (line in Coconut source)
            _coconut_case_match_check_0 = False  #46 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                assert _coconut.isinstance(other, Mod)  #46 (line in Coconut source)
                assert m == self.modulus  #46 (line in Coconut source)
            return other  #46 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #47 (line in Coconut source)
                y = _coconut.unmatched  #47 (line in Coconut source)
                m = _coconut.unmatched  #47 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Mod)):  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Mod, 'Mod', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #47 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_1[1]  #47 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_case_match_check_0:  #47 (line in Coconut source)
                y = _coconut_match_set_name_y  #47 (line in Coconut source)
                m = _coconut_match_set_name_m  #47 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
                return Mod(y, _gcd(m, self.modulus))  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                m = _coconut_sentinel  #48 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #48 (line in Coconut source)
                y = _coconut.unmatched  #48 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_match_to_0, int):  #48 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_0  #48 (line in Coconut source)
                _coconut_case_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_case_match_check_0:  #48 (line in Coconut source)
                y = _coconut_match_set_name_y  #48 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
                return Mod(y, self.modulus)  #48 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #49 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #49 (line in Coconut source)
                y = _coconut.unmatched  #49 (line in Coconut source)
            if (isinstance)(_coconut_case_match_to_0, _Fraction):  #49 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_0  #49 (line in Coconut source)
                _coconut_case_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_case_match_check_0:  #49 (line in Coconut source)
                y = _coconut_match_set_name_y  #49 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
                return (Mod(y.numerator, self.modulus) / Mod(y.denominator, self.modulus))  #50 (line in Coconut source)
        return NotImplemented  #52 (line in Coconut source)


    def _with(self, func: _coconut.typing.Callable[[int, int], int], other: T.Any) -> T.Any:  #54 (line in Coconut source)
        """What func makes of both numbers."""  #55 (line in Coconut source)
        _coconut_where_y_0 = self._of(other)  #61 (line in Coconut source)

        return (  #56 (line in Coconut source)
            NotImplemented  #57 (line in Coconut source)
            if _coconut_where_y_0 is NotImplemented  #58 (line in Coconut source)
            else Mod(func(self.unMod, _coconut_where_y_0.unMod), _coconut_where_y_0.modulus))  #59 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #63 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #63 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other)  # type: ignore[override]  #63 (line in Coconut source)


    __radd__ = __add__  # type: ignore  #65 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Self:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(flip((_coconut_minus)), other)  #69 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #71 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #71 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other)  # type: ignore[override]  #71 (line in Coconut source)


    __rmul__ = __mul__  # type: ignore  #73 (line in Coconut source)

    def __truediv__(self, other: T.Any) -> T.Any:  #75 (line in Coconut source)
        _coconut_where_y_1 = self._of(other)  #78 (line in Coconut source)

        return (NotImplemented if _coconut_where_y_1 is NotImplemented else self * _recip(_coconut_where_y_1))  #76 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> T.Self:  #80 (line in Coconut source)
        return self._of(other) / self  #80 (line in Coconut source)


    def __pow__(self, n: int) -> T.Self:  #82 (line in Coconut source)
        if n < 0:  #83 (line in Coconut source)
            return _recip(self)**-n  # type: ignore  #84 (line in Coconut source)
        return Mod(pow(self.unMod, n, self.modulus), self.modulus)  # type: ignore  #85 (line in Coconut source)


    def __neg__(self) -> T.Self:  # type: ignore  #87 (line in Coconut source)
        return Mod(-self.unMod, self.modulus)  # type: ignore  #87 (line in Coconut source)


    def __pos__(self) -> T.Self:  #89 (line in Coconut source)
        return self  #89 (line in Coconut source)

    # (as in Haskell, where abs(x) * signum(x) == x is all that's asked of them)

    def __abs__(self) -> T.Self:  #92 (line in Coconut source)
        return self  #92 (line in Coconut source)


    def __signum__(self) -> T.Self:  # type: ignore  #94 (line in Coconut source)
        return Mod(1, self.modulus)  # type: ignore  #94 (line in Coconut source)


    def __int__(self) -> int:  #96 (line in Coconut source)
        return self.unMod  #96 (line in Coconut source)


    def __bool__(self) -> bool:  #98 (line in Coconut source)
        return self.unMod != 0  #98 (line in Coconut source)


    def __show__(self) -> str:  #100 (line in Coconut source)
        return f"({self.unMod} `modulo` {self.modulus})"  #100 (line in Coconut source)


    def __succ__(self) -> T.Self:  #102 (line in Coconut source)
        if self.unMod == self.modulus - 1:  #103 (line in Coconut source)
            raise ValueError("succ: tried to take the succ of the largest Mod")  #104 (line in Coconut source)
        return self + 1  #105 (line in Coconut source)


    def __pred__(self) -> T.Self:  #107 (line in Coconut source)
        if self.unMod == 0:  #108 (line in Coconut source)
            raise ValueError("pred: tried to take the pred of the smallest Mod")  #109 (line in Coconut source)
        return self - 1  #110 (line in Coconut source)


    def __fromEnum__(self) -> int:  #112 (line in Coconut source)
        return self.unMod  #112 (line in Coconut source)


    def _range(self, step: int, last: int) -> _coconut.typing.Sequence[T.Self]:  # type: ignore  #114 (line in Coconut source)
        return ((map)(_coconut_complex_partial(Mod, {1: self.modulus}, 2, ()), range(self.unMod, last + (1 if step > 0 else -1), step)))  # type: ignore  #114 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __enumFrom__(self) -> _coconut.typing.Sequence[T.Self]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(self._range)(1, self.modulus - 1)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __enumFromTo__(self, last: T.Self) -> _coconut.typing.Sequence[T.Self]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(self._range)(1, last.unMod)  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __enumFromThen__(self, second: T.Self) -> _coconut.typing.Sequence[T.Self]:  #123 (line in Coconut source)
        step = second.unMod - self.unMod  #124 (line in Coconut source)
        return _coconut_tail_call_of(self._range)(step, self.modulus - 1 if step > 0 else 0)  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __enumFromThenTo__(self, second: T.Self, last: T.Self) -> _coconut.typing.Sequence[T.Self]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(self._range)(second.unMod - self.unMod, last.unMod)  #128 (line in Coconut source)


    def __minBound__(self) -> T.Self:  # type: ignore  #130 (line in Coconut source)
        return Mod(0, self.modulus)  # type: ignore  #130 (line in Coconut source)


    def __maxBound__(self) -> T.Self:  # type: ignore  #132 (line in Coconut source)
        return Mod(-1, self.modulus)  # type: ignore  #132 (line in Coconut source)

    # Semiring, Ring, GcdDomain, and Euclidean:


    def __plus__(self, other: T.Any) -> T.Self:  #136 (line in Coconut source)
        return self + other  #136 (line in Coconut source)


    def __times__(self, other: T.Any) -> T.Self:  #138 (line in Coconut source)
        return self * other  #138 (line in Coconut source)


    def __negate__(self) -> T.Self:  #140 (line in Coconut source)
        return -self  #140 (line in Coconut source)


    def __fromNatural__(self, n: int) -> T.Self:  # type: ignore  #142 (line in Coconut source)
        return Mod(n, self.modulus)  # type: ignore  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __divide__(self, other: T.Any) -> Maybe[T.Self]:  #144 (line in Coconut source)
        """Some z with z * other == self, if there's one (even if other has no inverse)."""  #145 (line in Coconut source)
        y = self._of(other)  #146 (line in Coconut source)
        common = _gcd(y.unMod, y.modulus)  #147 (line in Coconut source)
        if self.unMod % common:  #148 (line in Coconut source)
            return nothing  #149 (line in Coconut source)
        m = y.modulus // common  #150 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Mod(self.unMod // common * (_inverse(y.unMod // common, m) or 0), y.modulus))  # type: ignore  #151 (line in Coconut source)


    def __gcd__(self, other: T.Any) -> T.Self:  #155 (line in Coconut source)
        y = self._of(other)  #156 (line in Coconut source)
        return Mod(_gcd(self.unMod, y.unMod, y.modulus), y.modulus)  # type: ignore  #157 (line in Coconut source)


    def __quotRem__(self, other: T.Any) -> (_coconut.typing.Tuple[T.Self, T.Self]):  #159 (line in Coconut source)
        nil: T.Any = Mod(0, self.modulus)  #160 (line in Coconut source)
        _coconut_case_match_to_1 = self.__divide__(other)  #161 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #162 (line in Coconut source)
            q = _coconut.unmatched  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #162 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #162 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_2[0]  #162 (line in Coconut source)
                _coconut_case_match_check_1 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_1:  #162 (line in Coconut source)
            q = _coconut_match_set_name_q  #162 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
            return q, nil  #163 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #164 (line in Coconut source)
            return nil, self  #165 (line in Coconut source)


    def __degree__(self) -> int:  #167 (line in Coconut source)
        return _gcd(self.unMod, self.modulus) % self.modulus  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMod', 'modulus'))  #167 (line in Coconut source)

def _recip(x: Mod) -> Mod:  #170 (line in Coconut source)
    inverse = _inverse(x.unMod, x.modulus)  #171 (line in Coconut source)
    if inverse is None:  #172 (line in Coconut source)
        raise ZeroDivisionError(  #173 (line in Coconut source)
            f"recip: {x.unMod} is not coprime with the modulus {x.modulus}")  #174 (line in Coconut source)
    return Mod(inverse, x.modulus)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recip)  #170 (line in Coconut source)


def unMod(x: Mod) -> int:  #179 (line in Coconut source)
    """
    unMod :: Mod m -> Natural
    -- the canonical representative, from 0 to one less than the modulus
    """  #183 (line in Coconut source)
    return x.unMod  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unMod)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def invertMod(x: Mod) -> Maybe[Mod]:  #187 (line in Coconut source)
    """
    invertMod :: KnownNat m => Mod m -> Maybe (Mod m)
    -- 1 / x, if x is coprime with the modulus
    """  #191 (line in Coconut source)
    _coconut_where_inverse_0 = _inverse(x.unMod, x.modulus)  #193 (line in Coconut source)


    if _coconut_where_inverse_0 is None:  #192 (line in Coconut source)
        return nothing  #192 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Mod(_coconut_where_inverse_0, x.modulus))  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(invertMod)  #187 (line in Coconut source)


def _coconut_op_U5e_U25(x: Mod, n: int) -> Mod:  #196 (line in Coconut source)
    """
    (^%) :: (KnownNat m, Integral a) => Mod m -> a -> Mod m
    -- x ** n, for any int n: a negative one inverts x first
    """  #200 (line in Coconut source)
    return x**n  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U25)  #196 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U25",  #204 (line in Coconut source)
    "Mod",  #206 (line in Coconut source)
    "unMod",  #207 (line in Coconut source)
    "invertMod"]  #208 (line in Coconut source)
