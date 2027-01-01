#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9fc92fd1

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Statistics/Distribution/Normal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.Normal (the statistics package): the normal
distribution.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.show import ShowS  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.util import readable_function  #11 (line in Coconut source)
from prelude.Data.Either import either  #12 (line in Coconut source)
from prelude.Data.Either.Extra import eitherToMaybe  #13 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_ln_sqrt_2_pi  #14 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_sqrt_2  #14 (line in Coconut source)
from prelude.Numeric.SpecFunctions import erfc  #15 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invErfc  #15 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #16 (line in Coconut source)
from prelude.Statistics.Internal import shown  #17 (line in Coconut source)
from prelude.Statistics.Sample import meanVariance  #18 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import normal as _normal  #19 (line in Coconut source)


class NormalDistribution(_coconut.NamedTuple("NormalDistribution", [("mu", 'float'), ("sigma", 'float')]), ContDistr):  #22 (line in Coconut source)
    """
    data NormalDistribution
    -- its mean and standard deviation
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('mu', 'sigma')  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        mu: float  #22 (line in Coconut source)
        sigma: float  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mu, sigma,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)

    def __cumulative__(self, x: float) -> float:  #28 (line in Coconut source)
        return (erfc((self.mu - x) / (m_sqrt_2 * self.sigma)) / 2)  #29 (line in Coconut source)


    def __complCumulative__(self, x: float) -> float:  #32 (line in Coconut source)
        return (erfc((x - self.mu) / (m_sqrt_2 * self.sigma)) / 2)  #33 (line in Coconut source)


    def __logDensity__(self, x: float) -> float:  #36 (line in Coconut source)
        _coconut_where_y_0 = (x - self.mu) / self.sigma  #38 (line in Coconut source)

        return -_coconut_where_y_0 * _coconut_where_y_0 / 2 - _math.log(self.sigma) - m_ln_sqrt_2_pi  #37 (line in Coconut source)


    def __quantile__(self, p: float) -> float:  #40 (line in Coconut source)
        return self.mu if p == 0.5 else self.mu - invErfc(2 * p) * m_sqrt_2 * self.sigma  #41 (line in Coconut source)


    def __complQuantile__(self, p: float) -> float:  #43 (line in Coconut source)
        return self.mu if p == 0.5 else self.mu + invErfc(2 * p) * m_sqrt_2 * self.sigma  #44 (line in Coconut source)


    def __mean__(self) -> float:  #46 (line in Coconut source)
        return self.mu  #46 (line in Coconut source)


    def __variance__(self) -> float:  #48 (line in Coconut source)
        return self.sigma**2  #48 (line in Coconut source)


    def __entropy__(self) -> float:  #50 (line in Coconut source)
        return 0.5 * _math.log(  #50 (line in Coconut source)
            2 * _math.pi * _math.e * self.sigma**2)  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __genContVar__(self, gen: T.Any) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(_normal)(self.mu, self.sigma, gen)  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __fromSample__(xs: _coconut.typing.Sequence[float]) -> Maybe[NormalDistribution]:  #57 (line in Coconut source)
        _coconut_where_m_0, _coconut_where_v_0 = meanVariance(xs) if xs else (0.0, 0.0)  #59 (line in Coconut source)

        if len(xs) > 1:  #58 (line in Coconut source)
            return _coconut_tail_call_of(normalDistrE)(_coconut_where_m_0, _math.sqrt(_coconut_where_v_0))  #58 (line in Coconut source)
        return nothing  #58 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #61 (line in Coconut source)
        return _coconut_tail_call_of(shown("normalDistr", *self))(d)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mu', 'sigma'))  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def normalDistr(mu: float, sigma: float) -> NormalDistribution:  #64 (line in Coconut source)
    """
    normalDistr :: Double -> Double -> NormalDistribution
    -- its mean and standard deviation
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, normalDistrErr(mu, sigma))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalDistr)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def normalDistrE(mu: float, sigma: float) -> Maybe[NormalDistribution]:  #72 (line in Coconut source)
    """
    normalDistrE :: Double -> Double -> Maybe NormalDistribution
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(eitherToMaybe)(normalDistrErr(mu, sigma))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalDistrE)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def normalDistrErr(mu: float, sigma: float) -> Either[str, NormalDistribution]:  #79 (line in Coconut source)
    """
    normalDistrErr :: Double -> Double -> Either String NormalDistribution
    """  #82 (line in Coconut source)
    if sigma > 0:  #84 (line in Coconut source)
        return _coconut_tail_call_of(Right)(NormalDistribution(float(mu), float(sigma)))  #84 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"normalDistr: standard deviation must be positive. Got {sigma}")  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalDistrErr)  #79 (line in Coconut source)


readable_function(normalDistr, 2)  #89 (line in Coconut source)


#: standard :: NormalDistribution
#: -- with a mean of 0 and a standard deviation of 1
standard = normalDistr(0, 1)  #94 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "NormalDistribution",  #98 (line in Coconut source)
    "normalDistr",  #99 (line in Coconut source)
    "normalDistrE",  #100 (line in Coconut source)
    "normalDistrErr",  #101 (line in Coconut source)
    "standard"]  #102 (line in Coconut source)
