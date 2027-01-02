#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31f950b3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Quadratic/EisensteinIntegers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Quadratic.EisensteinIntegers (from arithmoi): a + b*ω for ints a and b, where ω
is a cube root of 1 (so ω**2 + ω + 1 == 0). They're the points of a triangular grid:

    from prelude.Math.NumberTheory.Primes import factorise
    from prelude.Math.NumberTheory.Quadratic.EisensteinIntegers import ω

    ω**3                                # 1
    factorise(7 + 0*ω)                  # [(Prime 3+2*ω,1),(Prime 3+ω,1)]

An int can be used as one, beside another. Haskell's a :+ b is EisensteinInteger(a, b).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Data.Euclidean import gcd  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.deriving import Ord  #17 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #19 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic.Internal import primes_of  #20 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic.Internal import QuadraticInteger  #20 (line in Coconut source)


@deriving(Ord)  #23 (line in Coconut source)
class EisensteinInteger(_coconut.NamedTuple("EisensteinInteger", [("a", 'int'), ("b", 'int')]), QuadraticInteger):  #24 (line in Coconut source)
    """
    data EisensteinInteger = !Integer :+ !Integer
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('a', 'b')  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        a: int  #24 (line in Coconut source)
        b: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #24 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #24 (line in Coconut source)
        __iter_getitem__ = None  #24 (line in Coconut source)
    _symbol = "ω"  #28 (line in Coconut source)
    _ramified = 3  #29 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #31 (line in Coconut source)
        return _coconut_tail_call_of(self._equals)(other)  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __hash__(self) -> int:  #33 (line in Coconut source)
        return _coconut_tail_call_of(self._hash)()  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def _times(self, other: EisensteinInteger) -> EisensteinInteger:  #35 (line in Coconut source)
        a, b = self  #36 (line in Coconut source)
        c, d = other  #37 (line in Coconut source)
        return _coconut_tail_call_of(EisensteinInteger)(a * c - b * d, b * (c - d) + a * d)  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def conjugate(self) -> EisensteinInteger:  #40 (line in Coconut source)
        return _coconut_tail_call_of(EisensteinInteger)(  #40 (line in Coconut source)
            self.a - self.b, -self.b)  #41 (line in Coconut source)


    def norm(self) -> int:  #44 (line in Coconut source)
        return self.a**2 - self.a * self.b + self.b**2  #44 (line in Coconut source)


    def _absSignum(self) -> (_coconut.typing.Tuple[EisensteinInteger, EisensteinInteger]):  #46 (line in Coconut source)
        a, b = self  #47 (line in Coconut source)
        if a == 0 and b == 0:  #48 (line in Coconut source)
            return self, self  #49 (line in Coconut source)
        if a > b >= 0:  #50 (line in Coconut source)
            return self, EisensteinInteger(1, 0)  #51 (line in Coconut source)
        if b >= a > 0:  #52 (line in Coconut source)
            return EisensteinInteger(b, b - a), EisensteinInteger(1, 1)  #53 (line in Coconut source)
        if b > 0 >= a:  #54 (line in Coconut source)
            return EisensteinInteger(b - a, -a), EisensteinInteger(0, 1)  #55 (line in Coconut source)
        if a < b <= 0:  #56 (line in Coconut source)
            return -self, EisensteinInteger(-1, 0)  #57 (line in Coconut source)
        if b <= a < 0:  #58 (line in Coconut source)
            return EisensteinInteger(-b, a - b), EisensteinInteger(-1, -1)  #59 (line in Coconut source)
        return EisensteinInteger(a - b, a), EisensteinInteger(0, -1)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def _root(self) -> EisensteinInteger:  #62 (line in Coconut source)
        return _coconut_tail_call_of(EisensteinInteger)(2, 1)  #62 (line in Coconut source)


    def _stays_prime(self, p: int) -> bool:  #64 (line in Coconut source)
        return p % 3 == 2  #64 (line in Coconut source)


    def _above(self, p: int) -> _coconut.typing.Sequence[EisensteinInteger]:  #66 (line in Coconut source)
        _coconut_where_first_0 = findPrime(Prime(p)).unPrime  #69 (line in Coconut source)


        #: ω :: EisensteinInteger
        #: the cube root of 1 with a positive imaginary part
        return (_coconut_where_first_0, EisensteinInteger(_coconut_where_first_0.a, _coconut_where_first_0.a - _coconut_where_first_0.b))  #67 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #69 (line in Coconut source)

ω: EisensteinInteger = EisensteinInteger(0, 1)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: ids :: [EisensteinInteger]
#: the units: the powers of 1 + ω, the sixth root of 1
ids: _coconut.typing.Sequence[EisensteinInteger] = [(1 + ω)**k for k in range(6)]  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


def associates(x: EisensteinInteger) -> _coconut.typing.Sequence[EisensteinInteger]:  #81 (line in Coconut source)
    """
    associates :: EisensteinInteger -> [EisensteinInteger]
    -- x times each of the units
    """  #85 (line in Coconut source)
    return [x * unit for unit in ids]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(associates)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def conjugate(x: EisensteinInteger) -> EisensteinInteger:  #89 (line in Coconut source)
    """
    conjugate :: EisensteinInteger -> EisensteinInteger
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(x.conjugate)()  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugate)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def norm(x: EisensteinInteger) -> int:  #96 (line in Coconut source)
    """
    norm :: EisensteinInteger -> Integer
    -- the square of its distance from zero
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(x.norm)()  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def findPrime(p: Prime[int]) -> Prime[EisensteinInteger]:  #104 (line in Coconut source)
    """
    findPrime :: Prime Integer -> U.Prime EisensteinInteger
    -- a prime whose norm is p, which has to be one more than a multiple of 6
    """  #108 (line in Coconut source)
    from prelude.Math.NumberTheory.Moduli.Sqrt import sqrtsModPrime  #109 (line in Coconut source)

    q, r = divmod(p.unPrime, 6)  #111 (line in Coconut source)
    _coconut_case_match_to_0 = list(sqrtsModPrime(9 * q * q - 1, p)) if r == 1 else []  #112 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #113 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #113 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #113 (line in Coconut source)
        _coconut_case_match_check_0 = True  #113 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #113 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
        return _coconut_tail_call_of(error)("findPrime: argument must be prime p = 6k + 1")  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
        roots = _coconut_case_match_to_0  #115 (line in Coconut source)
        z = roots[0]  #116 (line in Coconut source)
        return _coconut_tail_call_of(Prime)(  #117 (line in Coconut source)
            abs(  #118 (line in Coconut source)
                gcd(  #119 (line in Coconut source)
                    EisensteinInteger(p.unPrime, 0), EisensteinInteger(z - 3 * q, 1))))  #120 (line in Coconut source)


#: primes :: Infinite (Prime EisensteinInteger)
#: all of them up to units, by their norms
if not TYPE_CHECKING: _coconut_lazy_annotate_def(findPrime)  #104 (line in Coconut source)


primes: _coconut.typing.Iterable[Prime[EisensteinInteger]] = primes_of(ω)  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "EisensteinInteger",  #132 (line in Coconut source)
    "ω",  #133 (line in Coconut source)
    "ids",  #134 (line in Coconut source)
    "primes",  #135 (line in Coconut source)
    "associates",  #136 (line in Coconut source)
    "conjugate",  #137 (line in Coconut source)
    "norm",  #138 (line in Coconut source)
    "findPrime"]  #139 (line in Coconut source)
