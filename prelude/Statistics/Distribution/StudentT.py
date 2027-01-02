#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39763a53

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Statistics/Distribution/StudentT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.StudentT (the statistics package): Student's t
distribution, of a sample's mean divided by its standard error.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.show import ShowS  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.util import readable_function  #10 (line in Coconut source)
from prelude.Numeric.SpecFunctions import digamma  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import incompleteBeta  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invIncompleteBeta  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import log1p  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logBeta  #11 (line in Coconut source)
from prelude.Statistics.Distribution.Transform import LinearTransform  #18 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #19 (line in Coconut source)
from prelude.Statistics.Internal import required  #20 (line in Coconut source)
from prelude.Statistics.Internal import shown  #20 (line in Coconut source)


class StudentT(_coconut.NamedTuple("StudentT", [("studentTndf", 'float')]), ContDistr):  #23 (line in Coconut source)
    """
    newtype StudentT = StudentT {studentTndf :: Double}
    """  #26 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('studentTndf',)  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        studentTndf: float  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (studentTndf,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)

    def _tail(self, x: float) -> float:  #28 (line in Coconut source)
        """The probability of being at least this far from 0, on one side."""  #29 (line in Coconut source)
        return 0.5 * incompleteBeta(  #30 (line in Coconut source)
            0.5 * self.studentTndf, 0.5, self.studentTndf / (self.studentTndf + x * x))  #31 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #34 (line in Coconut source)
        if x > 0:  #35 (line in Coconut source)
            return 1 - self._tail(x)  #35 (line in Coconut source)
        return _coconut_tail_call_of(self._tail)(x)  #35 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.__cumulative__)(-x)  #38 (line in Coconut source)


    def __logDensity__(self, x: float) -> float:  #40 (line in Coconut source)
        _coconut_where_n_0 = self.studentTndf  #45 (line in Coconut source)

        return (-log1p(x * x / _coconut_where_n_0) * 0.5 * (1 + _coconut_where_n_0)  #41 (line in Coconut source)
            - logBeta(0.5, 0.5 * _coconut_where_n_0)  #42 (line in Coconut source)
            - 0.5 * _math.log(_coconut_where_n_0))  #43 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __quantile__(self, p: float) -> float:  #47 (line in Coconut source)
        _coconut_where_n_1 = self.studentTndf  #51 (line in Coconut source)
        _coconut_where_x_0 = invIncompleteBeta(0.5 * _coconut_where_n_1, 0.5, 2 * min(p, 1 - p))  #52 (line in Coconut source)

        return _coconut_tail_call_of(_math.copysign)(  #48 (line in Coconut source)
            _math.sqrt(_coconut_where_n_1 * (1 - _coconut_where_x_0) / _coconut_where_x_0) if _coconut_where_x_0 > 0 else _math.inf, p - 0.5)  #49 (line in Coconut source)


    def __complQuantile__(self, p: float) -> float:  #54 (line in Coconut source)
        return -self.__quantile__(p)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __mean__(self) -> float:  #56 (line in Coconut source)
        return _coconut_tail_call_of(required)(  #56 (line in Coconut source)
            "mean: StudentT doesn't have one", self.__maybeMean__())  #57 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __maybeMean__(self) -> Maybe[float]:  #60 (line in Coconut source)
        if self.studentTndf > 1:  #61 (line in Coconut source)
            return _coconut_tail_call_of(Just)(0.0)  #61 (line in Coconut source)
        return nothing  #61 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __variance__(self) -> float:  #64 (line in Coconut source)
        return _coconut_tail_call_of(required)(  #64 (line in Coconut source)
            "variance: StudentT doesn't have one", self.__maybeVariance__())  #65 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __maybeVariance__(self) -> Maybe[float]:  #68 (line in Coconut source)
        if self.studentTndf > 2:  #70 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self.studentTndf / (self.studentTndf - 2))  #69 (line in Coconut source)
        return nothing  #71 (line in Coconut source)


    def __entropy__(self) -> float:  #74 (line in Coconut source)
        _coconut_where_n_2 = self.studentTndf  #79 (line in Coconut source)

        return (0.5 * (_coconut_where_n_2 + 1) * (digamma((1 + _coconut_where_n_2) / 2) - digamma(_coconut_where_n_2 / 2))  #75 (line in Coconut source)
            + 0.5 * _math.log(_coconut_where_n_2)  #76 (line in Coconut source)
            + logBeta(_coconut_where_n_2 / 2, 0.5))  #77 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #81 (line in Coconut source)
        return _coconut_tail_call_of(shown("studentT", *self))(d)  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('studentTndf',))  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def studentT(ndf: float) -> StudentT:  #84 (line in Coconut source)
    """
    studentT :: Double -> StudentT
    -- the number of degrees of freedom
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(required)("studentT: non-positive number of degrees of freedom", studentTE(ndf))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(studentT)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def studentTE(ndf: float) -> Maybe[StudentT]:  #92 (line in Coconut source)
    """
    studentTE :: Double -> Maybe StudentT
    """  #95 (line in Coconut source)
    if ndf > 0:  #96 (line in Coconut source)
        return _coconut_tail_call_of(Just)(StudentT(float(ndf)))  #96 (line in Coconut source)
    return nothing  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(studentTE)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def studentTUnstandardized(  #99 (line in Coconut source)
    ndf: float,  #100 (line in Coconut source)
    mu: float,  #101 (line in Coconut source)
    sigma: float  #102 (line in Coconut source)
    ) -> LinearTransform[StudentT]:  #103 (line in Coconut source)
    """
    studentTUnstandardized :: Double -> Double -> Double -> LinearTransform StudentT
    -- the number of degrees of freedom, the middle, and the scale
    """  #107 (line in Coconut source)
    if sigma > 0:  #109 (line in Coconut source)
        return _coconut_tail_call_of(LinearTransform)(mu, sigma, studentT(ndf))  #109 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"studentTUnstandardized: sigma must be > 0. Got: {sigma}")  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(studentTUnstandardized)  #99 (line in Coconut source)


readable_function(studentT, 1)  #114 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "StudentT",  #118 (line in Coconut source)
    "studentT",  #119 (line in Coconut source)
    "studentTE",  #120 (line in Coconut source)
    "studentTUnstandardized"]  #121 (line in Coconut source)
