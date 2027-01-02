#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe95ed47e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Quadratic/GaussianIntegers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Quadratic.GaussianIntegers (from arithmoi): a + b*ι for ints a and b, where ι
is the square root of -1. They have primes and unique factors of their own:

    from prelude.Math.NumberTheory.Primes import factorise
    from prelude.Math.NumberTheory.Quadratic.GaussianIntegers import ι

    (2 + 3*ι) * (1 - ι)                 # 5+ι
    factorise(5 + 0*ι)                  # [(Prime 2+ι,1),(Prime 1+2*ι,1)]
    primes$[:5]                         # 1+ι, 2+ι, 1+2*ι, 3, and 3+2*ι

An int can be used as one, beside another. (Python has j for its complex numbers, so ι is what
it's called here; a name in a program can have any letters.) Haskell's a :+ b is
GaussianInteger(a, b).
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



from math import isqrt as _isqrt  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #20 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #22 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic.Internal import primes_of  #23 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic.Internal import QuadraticInteger  #23 (line in Coconut source)


@deriving(Ord)  #26 (line in Coconut source)
class GaussianInteger(_coconut.NamedTuple("GaussianInteger", [("real", 'int'), ("imag", 'int')]), QuadraticInteger):  #27 (line in Coconut source)
    """
    data GaussianInteger = (:+) { real :: !Integer, imag :: !Integer }
    """  #30 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('real', 'imag')  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        real: int  #27 (line in Coconut source)
        imag: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (real, imag,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)
    _symbol = "ι"  #31 (line in Coconut source)
    _ramified = 2  #32 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #34 (line in Coconut source)
        return _coconut_tail_call_of(self._equals)(other)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __hash__(self) -> int:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self._hash)()  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def _times(self, other: GaussianInteger) -> GaussianInteger:  #38 (line in Coconut source)
        a, b = self  #39 (line in Coconut source)
        c, d = other  #40 (line in Coconut source)
        return _coconut_tail_call_of(GaussianInteger)(a * c - b * d, a * d + b * c)  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def conjugate(self) -> GaussianInteger:  #43 (line in Coconut source)
        return _coconut_tail_call_of(GaussianInteger)(self.real, -self.imag)  #43 (line in Coconut source)


    def norm(self) -> int:  #45 (line in Coconut source)
        return self.real**2 + self.imag**2  #45 (line in Coconut source)


    def _absSignum(self) -> (_coconut.typing.Tuple[GaussianInteger, GaussianInteger]):  #47 (line in Coconut source)
        a, b = self  #48 (line in Coconut source)
        if a == 0 and b == 0:  #49 (line in Coconut source)
            return self, self  #50 (line in Coconut source)
        if a > 0 and b >= 0:  #51 (line in Coconut source)
            return self, GaussianInteger(1, 0)  #52 (line in Coconut source)
        if a <= 0 and b > 0:  #53 (line in Coconut source)
            return GaussianInteger(b, -a), GaussianInteger(0, 1)  #54 (line in Coconut source)
        if a < 0 and b <= 0:  #55 (line in Coconut source)
            return -self, GaussianInteger(-1, 0)  #56 (line in Coconut source)
        return GaussianInteger(-b, a), GaussianInteger(0, -1)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def _root(self) -> GaussianInteger:  #59 (line in Coconut source)
        return _coconut_tail_call_of(GaussianInteger)(1, 1)  #59 (line in Coconut source)


    def _stays_prime(self, p: int) -> bool:  #61 (line in Coconut source)
        return p % 4 == 3  #61 (line in Coconut source)


    def _above(self, p: int) -> _coconut.typing.Sequence[GaussianInteger]:  #63 (line in Coconut source)
        _coconut_where_first_0 = findPrime(Prime(p)).unPrime  #66 (line in Coconut source)


        #: ι :: GaussianInteger
        #: the imaginary unit
        return (_coconut_where_first_0, abs(_coconut_where_first_0.conjugate()))  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('real', 'imag'))  #66 (line in Coconut source)

ι: GaussianInteger = GaussianInteger(0, 1)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: ids :: [GaussianInteger]
#: the units
ids: _coconut.typing.Sequence[GaussianInteger] = [GaussianInteger(1, 0), ι, GaussianInteger(-1, 0), -ι]  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


def associates(x: GaussianInteger) -> _coconut.typing.Sequence[GaussianInteger]:  #78 (line in Coconut source)
    """
    associates :: GaussianInteger -> [GaussianInteger]
    -- x times each of the units
    """  #82 (line in Coconut source)
    return [x * unit for unit in ids]  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(associates)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def conjugate(x: GaussianInteger) -> GaussianInteger:  #86 (line in Coconut source)
    """
    conjugate :: GaussianInteger -> GaussianInteger
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(x.conjugate)()  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugate)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def norm(x: GaussianInteger) -> int:  #93 (line in Coconut source)
    """
    norm :: GaussianInteger -> Integer
    -- the square of its distance from zero
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(x.norm)()  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def findPrime(p: Prime[int]) -> Prime[GaussianInteger]:  #101 (line in Coconut source)
    """
    findPrime :: Prime Integer -> U.Prime GaussianInteger
    -- a prime whose norm is p, which has to be one more than a multiple of 4
    """  #105 (line in Coconut source)
    from prelude.Math.NumberTheory.Moduli.Sqrt import sqrtsModPrime  #106 (line in Coconut source)

    _coconut_case_match_to_0 = list(sqrtsModPrime(-1, p))  #108 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #109 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #109 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #109 (line in Coconut source)
        _coconut_case_match_check_0 = True  #109 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #109 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
        return _coconut_tail_call_of(error)("findPrime: an argument must be prime p = 4k + 1")  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
        roots = _coconut_case_match_to_0  #111 (line in Coconut source)
        z = roots[0]  #112 (line in Coconut source)
        return _coconut_tail_call_of(Prime)(_descend(_isqrt(p.unPrime), p.unPrime, z))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findPrime)  #101 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _descend(root: int, g: int, h: int) -> GaussianInteger:  #116 (line in Coconut source)
    """The gcd of g and h + ι, for an h ** 2 that's -1 by the modulus g."""  #117 (line in Coconut source)
    while True:  #116 (line in Coconut source)
        if g <= root:  #118 (line in Coconut source)
            return _coconut_tail_call_of(GaussianInteger)(g, h)  #118 (line in Coconut source)
        try:  #118 (line in Coconut source)
            _coconut_tre_check_0 = _descend is _coconut_recursive_func_0  #118 (line in Coconut source)
        except _coconut.NameError:  #118 (line in Coconut source)
            _coconut_tre_check_0 = False  #118 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #118 (line in Coconut source)
            (root, g, h,) = (root, h, g % h,)  #118 (line in Coconut source)
            continue  #118 (line in Coconut source)
        else:  #118 (line in Coconut source)
            return _coconut_tail_call_of(_descend)(root, h, g % h)  #118 (line in Coconut source)
        return None  #116 (line in Coconut source)




_coconut_recursive_func_0 = _descend  #116 (line in Coconut source)
#: all of them up to units, by their norms
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descend)  #116 (line in Coconut source)


#: primes :: Infinite (U.Prime GaussianInteger)
primes: _coconut.typing.Iterable[Prime[GaussianInteger]] = primes_of(ι)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


__all__ = [  #126 (line in Coconut source)
    "GaussianInteger",  #127 (line in Coconut source)
    "ι",  #128 (line in Coconut source)
    "ids",  #129 (line in Coconut source)
    "primes",  #130 (line in Coconut source)
    "associates",  #131 (line in Coconut source)
    "conjugate",  #132 (line in Coconut source)
    "norm",  #133 (line in Coconut source)
    "findPrime"]  #134 (line in Coconut source)
