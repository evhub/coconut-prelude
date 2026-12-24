#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x653e1a3c

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Statistics/Distribution/Geometric.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.Geometric (the statistics package): the geometric
distribution, of how many trials it takes until one succeeds, and
GeometricDistribution0's, of how many fail before it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import math as _math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.show import ShowS  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.util import readable_function  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import expm1  #13 (line in Coconut source)
from prelude.Numeric.SpecFunctions import log1p  #13 (line in Coconut source)
from prelude.Statistics.Distribution import DiscreteDistr  #14 (line in Coconut source)
from prelude.Statistics.Distribution import complCumulative  #14 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #14 (line in Coconut source)
from prelude.Statistics.Distribution import entropy  #14 (line in Coconut source)
from prelude.Statistics.Distribution import logProbability  #14 (line in Coconut source)
from prelude.Statistics.Distribution import probability  #14 (line in Coconut source)
from prelude.Statistics.Distribution import variance  #14 (line in Coconut source)
from prelude.Statistics.Internal import required  #17 (line in Coconut source)
from prelude.Statistics.Internal import shown  #17 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import geometric0 as _geometric0  #18 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import geometric1 as _geometric1  #18 (line in Coconut source)


class GeometricDistribution(_coconut.typing.NamedTuple("GeometricDistribution", [("gdSuccess", 'float')]), DiscreteDistr):  #21 (line in Coconut source)
    """
    newtype GeometricDistribution = GD {gdSuccess :: Double}
    """  #24 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('gdSuccess',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        gdSuccess: float  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gdSuccess,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    def __probability__(self, n: int) -> float:  #26 (line in Coconut source)
        _coconut_where_p_0 = self.gdSuccess  #28 (line in Coconut source)

        return 0.0 if n < 1 else _coconut_where_p_0 * (1 - _coconut_where_p_0)**(n - 1) if _coconut_where_p_0 >= 0.5 else _coconut_where_p_0 * _math.exp(log1p(-_coconut_where_p_0) * (n - 1))  #27 (line in Coconut source)


    def __logProbability__(self, n: int) -> float:  #30 (line in Coconut source)
        _coconut_where_p_1 = self.gdSuccess  #32 (line in Coconut source)

        return -_math.inf if n < 1 or _coconut_where_p_1 == 1 != n else 0.0 if _coconut_where_p_1 == 1 else _math.log(_coconut_where_p_1) + log1p(-_coconut_where_p_1) * (n - 1)  #31 (line in Coconut source)


    def __cumulative__(self, x: float) -> float:  #34 (line in Coconut source)
        return (  #35 (line in Coconut source)
            0.0 if x < 1  #36 (line in Coconut source)
            else 1.0 if x == _math.inf  #37 (line in Coconut source)
            else 1 - (1 - self.gdSuccess)**_math.floor(x) if self.gdSuccess >= 0.5  #38 (line in Coconut source)
            else -expm1(_math.floor(x) * log1p(-self.gdSuccess)))  #39 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #42 (line in Coconut source)
        if x < 1:  #44 (line in Coconut source)
            return 1.0  #44 (line in Coconut source)
        if x == _math.inf:  #45 (line in Coconut source)
            return 0.0  #45 (line in Coconut source)
        if self.gdSuccess >= 0.5:  #46 (line in Coconut source)
            return (1 - self.gdSuccess)**_math.floor(x)  #46 (line in Coconut source)
        return _coconut_tail_call_of(_math.exp)(_math.floor(x) * log1p(-self.gdSuccess))  #47 (line in Coconut source)


    def __mean__(self) -> float:  #50 (line in Coconut source)
        return 1 / self.gdSuccess  #50 (line in Coconut source)


    def __variance__(self) -> float:  #52 (line in Coconut source)
        return (1 - self.gdSuccess) / self.gdSuccess**2  #52 (line in Coconut source)


    def __entropy__(self) -> float:  #54 (line in Coconut source)
        _coconut_where_p_2 = self.gdSuccess  #56 (line in Coconut source)

        return 0.0 if _coconut_where_p_2 == 1 else -(_coconut_where_p_2 * _math.log(_coconut_where_p_2) + (1 - _coconut_where_p_2) * log1p(-_coconut_where_p_2)) / _coconut_where_p_2  #55 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __genDiscreteVar__(self, gen: T.Any) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(_geometric1)(self.gdSuccess, gen)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #60 (line in Coconut source)
        return _coconut_tail_call_of(shown("geometric", *self))(d)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gdSuccess',))  #60 (line in Coconut source)

class GeometricDistribution0(_coconut.typing.NamedTuple("GeometricDistribution0", [("gdSuccess0", 'float')]), DiscreteDistr):  #63 (line in Coconut source)
    """
    newtype GeometricDistribution0 = GD0 {gdSuccess0 :: Double}
    """  #66 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('gdSuccess0',)  #63 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        gdSuccess0: float  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gdSuccess0,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def _from1(self) -> GeometricDistribution:  #67 (line in Coconut source)
        return GeometricDistribution(self.gdSuccess0)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __probability__(self, n: int) -> float:  #69 (line in Coconut source)
        return _coconut_tail_call_of(probability)(self._from1(), n + 1)  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __logProbability__(self, n: int) -> float:  #71 (line in Coconut source)
        return _coconut_tail_call_of(logProbability)(self._from1(), n + 1)  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #73 (line in Coconut source)
        return _coconut_tail_call_of(cumulative)(self._from1(), x + 1)  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #75 (line in Coconut source)
        return _coconut_tail_call_of(complCumulative)(self._from1(), x + 1)  #75 (line in Coconut source)


    def __mean__(self) -> float:  #77 (line in Coconut source)
        return 1 / self.gdSuccess0 - 1  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __variance__(self) -> float:  #79 (line in Coconut source)
        return _coconut_tail_call_of(variance)(self._from1())  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __entropy__(self) -> float:  #81 (line in Coconut source)
        return _coconut_tail_call_of(entropy)(self._from1())  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __genDiscreteVar__(self, gen: T.Any) -> T.Any:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_geometric0)(self.gdSuccess0, gen)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #85 (line in Coconut source)
        return _coconut_tail_call_of(shown("geometric0", *self))(d)  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gdSuccess0',))  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def geometric(p: float) -> GeometricDistribution:  #88 (line in Coconut source)
    """
    geometric :: Double -> GeometricDistribution
    -- the probability that each trial succeeds
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(required)(f"geometric: probability must be in (0,1] range. Got {p}", geometricE(p))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometric)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def geometricE(p: float) -> Maybe[GeometricDistribution]:  #96 (line in Coconut source)
    """
    geometricE :: Double -> Maybe GeometricDistribution
    """  #99 (line in Coconut source)
    if 0 < p <= 1:  #100 (line in Coconut source)
        return _coconut_tail_call_of(Just)(GeometricDistribution(float(p)))  #100 (line in Coconut source)
    return nothing  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometricE)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def geometric0(p: float) -> GeometricDistribution0:  #103 (line in Coconut source)
    """
    geometric0 :: Double -> GeometricDistribution0
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(required)(f"geometric0: probability must be in (0,1] range. Got {p}", geometric0E(p))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometric0)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def geometric0E(p: float) -> Maybe[GeometricDistribution0]:  #110 (line in Coconut source)
    """
    geometric0E :: Double -> Maybe GeometricDistribution0
    """  #113 (line in Coconut source)
    if 0 < p <= 1:  #114 (line in Coconut source)
        return _coconut_tail_call_of(Just)(GeometricDistribution0(float(p)))  #114 (line in Coconut source)
    return nothing  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometric0E)  #110 (line in Coconut source)


readable_function(geometric, 1)  #117 (line in Coconut source)
readable_function(geometric0, 1)  #118 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "GeometricDistribution0",  #122 (line in Coconut source)
    "GeometricDistribution",  #123 (line in Coconut source)
    "geometric",  #124 (line in Coconut source)
    "geometricE",  #125 (line in Coconut source)
    "geometric0",  #126 (line in Coconut source)
    "geometric0E"]  #127 (line in Coconut source)
