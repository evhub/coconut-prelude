#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb447d47

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Math/NumberTheory/Prefactored.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Prefactored (from arithmoi): numbers that remember which factors they were
multiplied from, so that a large product can still be factored.

    x = fromValue(2 ** 89 - 1) * fromValue(2 ** 107 - 1)
    factorise(x)                        # at once, where the product alone could take years
    totient(x ** 2).prefValue
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
from math import prod as _prod  #11 (line in Coconut source)

from prelude.Math.NumberTheory.Euclidean.Coprimes import Coprimes  #13 (line in Coconut source)
from prelude.Math.NumberTheory.Euclidean.Coprimes import singleton  #13 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import factorise  #14 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import isPrime  #14 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.num import signum  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_Prefactored(_coconut.data_ops, _coconut.typing.Tuple['_coconut_typevar_A_0', 'Coprimes[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('prefValue', 'prefFactors')  #20 (line in Coconut source)
        def __new__(cls, prefValue: '_coconut_typevar_A_0', prefFactors: 'Coprimes[_coconut_typevar_A_0]'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def prefValue(self) -> '_coconut_typevar_A_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def prefFactors(self) -> 'Coprimes[_coconut_typevar_A_0]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Prefactored(_coconut.typing.NamedTuple("Prefactored", [("prefValue", '_coconut_typevar_A_0'), ("prefFactors", 'Coprimes[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class Prefactored(_coconut_data_fields_Prefactored[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    data Prefactored a = Prefactored { prefValue :: a, prefFactors :: Coprimes a Word }
    -- a number, and coprime factors of it. Multiplying keeps the factors; adding doesn't.
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('prefValue', 'prefFactors')  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        prefValue: _coconut_typevar_A_0  #20 (line in Coconut source)
        prefFactors: Coprimes[_coconut_typevar_A_0]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefValue, prefFactors,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

    @_coconut_tco  #25 (line in Coconut source)
    def _with(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #25 (line in Coconut source)
        return _coconut_tail_call_of(fromValue)(  #25 (line in Coconut source)
            func(  #26 (line in Coconut source)
                self.prefValue,  #27 (line in Coconut source)
                other.prefValue if (isinstance)(other, Prefactored) else other))  #28 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #32 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #32 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other)  # type: ignore[override]  #32 (line in Coconut source)


    __radd__ = __add__  #34 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other)  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(flip((_coconut_minus)), other)  #38 (line in Coconut source)


    def __mul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #40 (line in Coconut source)
        y: T.Any = other if (isinstance)(other, Prefactored) else fromValue(other)  #41 (line in Coconut source)
        return Prefactored(  #42 (line in Coconut source)
            self.prefValue * y.prefValue,  #43 (line in Coconut source)
            (mappend)(self.prefFactors, y.prefFactors))  #44 (line in Coconut source)


    __rmul__ = __mul__  #47 (line in Coconut source)

    def __pow__(self, n: int) -> T.Any:  # type: ignore  #49 (line in Coconut source)
        return Prefactored(self.prefValue**n, Coprimes([(x, k * n) for x, k in self.prefFactors.unCoprimes] if n else []))  # type: ignore  #49 (line in Coconut source)


    def __neg__(self) -> T.Any:  # type: ignore  #54 (line in Coconut source)
        return Prefactored(-self.prefValue, self.prefFactors)  # type: ignore  #54 (line in Coconut source)


    def __abs__(self) -> T.Any:  # type: ignore  #56 (line in Coconut source)
        return Prefactored(abs(self.prefValue), self.prefFactors)  # type: ignore  #56 (line in Coconut source)


    def __signum__(self) -> T.Any:  # type: ignore  #58 (line in Coconut source)
        return Prefactored(signum(self.prefValue), Coprimes([]))  # type: ignore  #58 (line in Coconut source)


    def __plus__(self, other: T.Any) -> T.Any:  #60 (line in Coconut source)
        return self + other  #60 (line in Coconut source)


    def __times__(self, other: T.Any) -> T.Any:  #62 (line in Coconut source)
        return self * other  #62 (line in Coconut source)


    def __negate__(self) -> T.Any:  #64 (line in Coconut source)
        return -self  #64 (line in Coconut source)


    @_coconut_tco  # type: ignore  #66 (line in Coconut source)
    def __fromNatural__(self, n: int) -> T.Any:  # type: ignore  #66 (line in Coconut source)
        return _coconut_tail_call_of(fromValue)(self.prefValue * 0 + n)  # type: ignore  #66 (line in Coconut source)


    def __factorise__(self) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[T.Any], int])]:  #68 (line in Coconut source)
        return [(Prime(fromValue(p.unPrime)), k * n)  #69 (line in Coconut source)
            for x, n in self.prefFactors.unCoprimes  #70 (line in Coconut source)
            for p, k in factorise(x)]  #71 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __isPrime__(self) -> Maybe[Prime[T.Any]]:  #74 (line in Coconut source)
        _coconut_case_match_to_0 = self.prefFactors.unCoprimes  #75 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
            x = _coconut_sentinel  #76 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #76 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #76 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] == 1):  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            x = _coconut_match_set_name_x  #76 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #76 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(x, 1)]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda p: Prime(fromValue(p.unPrime)), isPrime(x))  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
            return nothing  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefValue', 'prefFactors'))  #79 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

def fromValue(x: _coconut_typevar_A_1) -> Prefactored[_coconut_typevar_A_1]:  #82 (line in Coconut source)
    """
    fromValue :: (Eq a, GcdDomain a) => a -> Prefactored a
    """  #85 (line in Coconut source)
    return Prefactored(x, singleton(x, 1))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromValue)  #82 (line in Coconut source)


def fromFactors(factors: Coprimes[T.Any]) -> Prefactored[T.Any]:  #89 (line in Coconut source)
    """
    fromFactors :: Semiring a => Coprimes a Word -> Prefactored a
    """  #92 (line in Coconut source)
    return Prefactored(_prod((x**k for x, k in factors.unCoprimes)), factors)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFactors)  #89 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "Prefactored",  #97 (line in Coconut source)
    "fromValue",  #98 (line in Coconut source)
    "fromFactors"]  #99 (line in Coconut source)
