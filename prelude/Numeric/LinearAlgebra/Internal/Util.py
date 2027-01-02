#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1228bb2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Numeric/LinearAlgebra/Internal/Util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What's left of hmatrix: correlation and convolution, statistics, and random matrices.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from math import cos  #6 (line in Coconut source)
from math import log  #6 (line in Coconut source)
from math import pi  #6 (line in Coconut source)
from math import sin  #6 (line in Coconut source)
from math import sqrt  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Algorithms import chol  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Algorithms import Herm  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Algorithms import mTm  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cols  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flatten_  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fliprl  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flipud  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromColumns  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromList  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromRows  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import konst  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Matrix  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import mXm  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import reshape  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import rows  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import shSize  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toColumns  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toRows  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import tr_  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Vector  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import zero_like  #11 (line in Coconut source)
from prelude.System.Random import mkStdGen  #31 (line in Coconut source)
from prelude.System.Random import randomIO  #31 (line in Coconut source)
from prelude.System.Random import randoms  #31 (line in Coconut source)

#: The imaginary unit.
iC: complex = 1j  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


# Correlation and convolution:


@_coconut_tco  #40 (line in Coconut source)
def corr(ker: Vector[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #40 (line in Coconut source)
    """
    corr :: (Container Vector t, Product t) => Vector t -> Vector t -> Vector t
    -- the dot product of a kernel with each part of v that's as long
    """  #44 (line in Coconut source)
    if not ker:  #47 (line in Coconut source)
        return _coconut_tail_call_of(konst)(0.0, len(v))  #46 (line in Coconut source)
    if len(ker) <= len(v):  #49 (line in Coconut source)
        return _coconut_tail_call_of(Vector)((sum(map((_coconut.operator.mul), ker, part)) for part in windowsof(len(ker), v)))  #48 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"corr: dim kernel ({len(ker)}) > dim vector ({len(v)})")  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(corr)  #40 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def conv(ker: Vector[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #54 (line in Coconut source)
    """
    conv :: (Container Vector t, Product t, Num t) => Vector t -> Vector t -> Vector t
    -- convolution, where conv(p, q) has the coefficients of the product of two polynomials
    """  #58 (line in Coconut source)
    _coconut_where_ends_0 = (zero_like(v),) * (len(ker) - 1)  #64 (line in Coconut source)


    if ker:  #61 (line in Coconut source)
        return _coconut_tail_call_of(corr)(Vector(ker[::-1]), Vector((*_coconut_where_ends_0, *v, *_coconut_where_ends_0)))  #60 (line in Coconut source)
    return _coconut_tail_call_of(konst)(0.0, len(v))  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conv)  #54 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def corrMin(ker: Vector[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #67 (line in Coconut source)
    """
    corrMin :: (Container Vector t, RealElement t, Product t) => Vector t -> Vector t -> Vector t
    -- corr, with the lesser of two elements in place of their product
    """  #71 (line in Coconut source)
    if ker:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Vector)((sum(_coconut.map(min, part, ker)) for part in windowsof(len(ker), v)))  #73 (line in Coconut source)
    return _coconut_tail_call_of(error)("corrMin: empty kernel")  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(corrMin)  #67 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def corr2(ker: Matrix[T.Any], m: Matrix[T.Any]) -> Matrix[T.Any]:  #79 (line in Coconut source)
    """
    corr2 :: Product a => Matrix a -> Matrix a -> Matrix a
    -- corr, in two dimensions
    """  #83 (line in Coconut source)
    _coconut_where_r_0, _coconut_where_c_0 = rows(ker), cols(ker)  #98 (line in Coconut source)


    if _coconut_where_r_0 <= rows(m) and _coconut_where_c_0 <= cols(m):  #95 (line in Coconut source)
        return _coconut_tail_call_of(fromRows)([[  #85 (line in Coconut source)
                    sum(  #87 (line in Coconut source)
                        (sum(map((_coconut.operator.mul), ks, xs[j:j + _coconut_where_c_0]))  #88 (line in Coconut source)
                        for ks, xs in zip(ker.elements, m.elements[i:i + _coconut_where_r_0])))  #89 (line in Coconut source)
                    for j in range(cols(m) - _coconut_where_c_0 + 1)]  #91 (line in Coconut source)
                for i in range(rows(m) - _coconut_where_r_0 + 1)])  #93 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"corr2: dim kernel ({shSize(ker)}) > dim matrix ({shSize(m)})")  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(corr2)  #79 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def conv2(ker: Matrix[T.Any], m: Matrix[T.Any]) -> Matrix[T.Any]:  #101 (line in Coconut source)
    """
    conv2 :: (Num (Matrix a), Product a, Container Vector a) => Matrix a -> Matrix a -> Matrix a
    -- conv, in two dimensions
    """  #105 (line in Coconut source)
    _coconut_where_zero_0 = zero_like(flatten_(m))  #107 (line in Coconut source)
    _coconut_where_width_0 = cols(m) + 2 * (cols(ker) - 1)  #108 (line in Coconut source)
    _coconut_where_sides_0 = (_coconut_where_zero_0,) * (cols(ker) - 1)  #109 (line in Coconut source)
    _coconut_where_ends_1 = ((_coconut_where_zero_0,) * _coconut_where_width_0,) * (rows(ker) - 1)  #110 (line in Coconut source)
    _coconut_where_padded_0 = (*_coconut_where_ends_1, *((*_coconut_where_sides_0, *xs, *_coconut_where_sides_0) for xs in m.elements), *_coconut_where_ends_1)  #111 (line in Coconut source)


    return _coconut_tail_call_of(corr2)(fliprl(flipud(ker)), Matrix(_coconut_where_padded_0, _coconut_where_width_0))  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conv2)  #101 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def separable(func: _coconut.typing.Callable[[Vector[T.Any]], Vector[T.Any]], m: Matrix[T.Any]) -> Matrix[T.Any]:  #114 (line in Coconut source)
    """
    separable :: Element t => (Vector t -> Vector t) -> Matrix t -> Matrix t
    -- a function of vectors, for the rows and then the columns
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of((fromColumns))(  #119 (line in Coconut source)
        (map)(func,  #125 (line in Coconut source)
        (toColumns)(  #124 (line in Coconut source)
        (fromRows)(  #123 (line in Coconut source)
        (map)(func,  #122 (line in Coconut source)
        (toRows)(m))))))  #121 (line in Coconut source)


# Statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separable)  #114 (line in Coconut source)


def meanCov(m: Matrix[float]) -> (_coconut.typing.Tuple[Vector[float], Herm[float]]):  #133 (line in Coconut source)
    """
    meanCov :: Matrix Double -> (Vector Double, Herm Double)
    -- the mean and the covariance matrix of observations, which are m's rows
    """  #137 (line in Coconut source)
    n = rows(m)  #138 (line in Coconut source)
    mean = Vector((sum(xs) / n for xs in zip(*m.elements)))  #139 (line in Coconut source)
    return (mean, mTm(m - fromRows([mean,])) * (1 / (n - 1)))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanCov)  #133 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def rowOuters(a: Matrix[float], b: Matrix[float]) -> Matrix[float]:  #143 (line in Coconut source)
    """
    rowOuters :: Matrix Double -> Matrix Double -> Matrix Double
    -- the outer product of each row of a with b's, as a row
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(Matrix)(  #148 (line in Coconut source)
        tuple(  #149 (line in Coconut source)
            (tuple((x * y for x in xs for y in ys))  #150 (line in Coconut source)
            for xs, ys in zip(a.elements, b.elements))),  #151 (line in Coconut source)
        cols(a) * cols(b))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowOuters)  #143 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def pairwiseD2(x: Matrix[float], y: Matrix[float]) -> Matrix[float]:  #157 (line in Coconut source)
    """
    pairwiseD2 :: Matrix Double -> Matrix Double -> Matrix Double
    -- the squares of the distances from each row of x to each row of y
    """  #161 (line in Coconut source)
    def _coconut_where_squares_0(xs: _coconut.typing.Sequence[float]) -> float:  #163 (line in Coconut source)
        return sum((z * z for z in xs))  #170 (line in Coconut source)


    # Random matrices:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_squares_0, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float})  #170 (line in Coconut source)


    if cols(x) == cols(y):  #165 (line in Coconut source)
        return fromRows([[_coconut_where_squares_0(xs) + _coconut_where_squares_0(ys) for ys in y.elements] for xs in x.elements]) - mXm(x, tr_(y)) * 2  #163 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #166 (line in Coconut source)
            f"pairwiseD2 with different number of columns: {shSize(x)}, {shSize(y)}")  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairwiseD2)  #157 (line in Coconut source)


class _coconut_union_RandDist(_coconut.union_base):  #176 (line in Coconut source)
    """
    data RandDist = Uniform | Gaussian
    -- numbers from 0 to 1, or from the standard normal distribution
    """  #180 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    if TYPE_CHECKING:  #176 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Uniform], _coconut.typing.Type[Gaussian]], ...]]'  #176 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RandDist]]'  #176 (line in Coconut source)
    else:  #176 (line in Coconut source)
        _coconut_union_variants = ('Uniform', 'Gaussian')  #176 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RandDist = _coconut.class_named(_coconut_py_str('RandDist'))(_coconut_union_RandDist)  #176 (line in Coconut source)
class Uniform(_coconut_union_RandDist, _coconut.collections.namedtuple("Uniform", ()), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

class Gaussian(_coconut_union_RandDist, _coconut.collections.namedtuple("Gaussian", ()), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)



if TYPE_CHECKING:  #176 (line in Coconut source)
    RandDist: _coconut.typing.TypeAlias = Uniform | Gaussian  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    _coconut_union_RandDist.__union_variants__ = (Uniform, Gaussian)  #176 (line in Coconut source)
    _coconut_union_RandDist.__union__ = _coconut_union_RandDist  #176 (line in Coconut source)
    RandDist = _coconut_union_RandDist  #176 (line in Coconut source)

if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def randomVector(seed: int, dist: RandDist, n: int) -> Vector[float]:  #185 (line in Coconut source)
        """
    randomVector :: Seed -> RandDist -> Int -> Vector Double
    -- the same seed always gives the same numbers, but not the ones that it does in Haskell
    """  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(dist, Uniform) or _coconut.isinstance(dist, Gaussian):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(dist)  #185 (line in Coconut source)
        if _coconut.isinstance(dist, Uniform):  #191 (line in Coconut source)
            return Vector(_coconut_iter_getitem(randoms(float, mkStdGen(seed)), _coconut.slice(None, n)))  #191 (line in Coconut source)
        if _coconut.isinstance(dist, Gaussian):  #192 (line in Coconut source)
            found = randomVector(seed, Uniform(), n + n % 2)  #193 (line in Coconut source)
            pairs = (  #194 (line in Coconut source)
                (r * cos(t), r * sin(t))  #195 (line in Coconut source)
                for u, v in groupsof(2, found)  #196 (line in Coconut source)
                for r, t in [(sqrt(-2 * log(1 - u)), 2 * pi * v),])  #197 (line in Coconut source)
            return Vector(tuple(flatten(pairs))[:n])  #199 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('2 seed, dist, n', {"seed": 'int', "dist": 'RandDist', "n": 'int', "return": 'Vector[float]'})  #185 (line in Coconut source)
    def randomVector(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    randomVector :: Seed -> RandDist -> Int -> Vector Double
    -- the same seed always gives the same numbers, but not the ones that it does in Haskell
    """  #185 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_0:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("seed" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #191 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Uniform):  #191 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Uniform and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Uniform, 'Uniform', 0)  #191 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #191 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #191 (line in Coconut source)
                n = _coconut_match_set_name_n  #191 (line in Coconut source)

                return _coconut_tail_call_of(Vector)(_coconut_iter_getitem(randoms(float, mkStdGen(seed)), _coconut.slice(None, n)))  #191 (line in Coconut source)

        if not _coconut_match_check_0:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("seed" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Gaussian):  #192 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Gaussian and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Gaussian, 'Gaussian', 0)  #192 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4  #192 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_0 = True  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)
                seed = _coconut_match_set_name_seed  #192 (line in Coconut source)
                n = _coconut_match_set_name_n  #192 (line in Coconut source)

                found = randomVector(seed, Uniform(), n + n % 2)  #193 (line in Coconut source)
                pairs = (  #194 (line in Coconut source)
                    (r * cos(t), r * sin(t))  #195 (line in Coconut source)
                    for u, v in groupsof(2, found)  #196 (line in Coconut source)
                    for r, t in [(sqrt(-2 * log(1 - u)), 2 * pi * v),])  #197 (line in Coconut source)
                return _coconut_tail_call_of(Vector)(tuple(flatten(pairs))[:n])  #199 (line in Coconut source)



        if _coconut_match_check_0 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def randomVector', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@_coconut_tco  #202 (line in Coconut source)
def _random(dist: RandDist, r: int, c: int) -> IO[Matrix[float]]:  #202 (line in Coconut source)
    """A matrix from a random seed."""  #203 (line in Coconut source)
    return _coconut_tail_call_of(randomIO(int).__fmap__)(lambda seed: reshape(c, randomVector(seed, dist, r * c)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random)  #202 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def rand(r: int, c: int) -> IO[Matrix[float]]:  #207 (line in Coconut source)
    """
    rand :: Int -> Int -> IO (Matrix Double)
    -- an (r >< c) matrix of random numbers from 0 to 1
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_random)(Uniform(), r, c)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rand)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def randn(r: int, c: int) -> IO[Matrix[float]]:  #215 (line in Coconut source)
    """
    randn :: Int -> Int -> IO (Matrix Double)
    -- an (r >< c) matrix of random numbers from the standard normal distribution
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_random)(Gaussian(), r, c)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randn)  #215 (line in Coconut source)


def gaussianSample(  #223 (line in Coconut source)
    seed: int,  #224 (line in Coconut source)
    n: int,  #225 (line in Coconut source)
    mean: Vector[float],  #226 (line in Coconut source)
    cov: Herm[float]  #227 (line in Coconut source)
    ) -> Matrix[float]:  #228 (line in Coconut source)
    """
    gaussianSample :: Seed -> Int -> Vector Double -> Herm Double -> Matrix Double
    -- n rows from a multivariate normal distribution
    """  #232 (line in Coconut source)
    return mXm(  #233 (line in Coconut source)
        reshape(len(mean), randomVector(seed, Gaussian(), n * len(mean))), chol(cov)  #234 (line in Coconut source)
        ) + fromRows([mean,])  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gaussianSample)  #223 (line in Coconut source)


def uniformSample(seed: int, n: int, bounds: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Matrix[float]:  #238 (line in Coconut source)
    """
    uniformSample :: Seed -> Int -> [(Double, Double)] -> Matrix Double
    -- n rows, whose elements are between each column's bounds
    """  #242 (line in Coconut source)
    return (  #243 (line in Coconut source)
        reshape(len(bounds), randomVector(seed, Uniform(), n * len(bounds)))  #244 (line in Coconut source)
        * fromRows([fromList([b - a for a, b in bounds]),])  #245 (line in Coconut source)
        + fromRows([fromList([a for a, _ in bounds]),]))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformSample)  #238 (line in Coconut source)


__all__ = [  #250 (line in Coconut source)
    "conv",  #251 (line in Coconut source)
    "conv2",  #252 (line in Coconut source)
    "corr",  #253 (line in Coconut source)
    "corr2",  #254 (line in Coconut source)
    "corrMin",  #255 (line in Coconut source)
    "Gaussian",  #256 (line in Coconut source)
    "gaussianSample",  #257 (line in Coconut source)
    "iC",  #258 (line in Coconut source)
    "meanCov",  #259 (line in Coconut source)
    "pairwiseD2",  #260 (line in Coconut source)
    "rand",  #261 (line in Coconut source)
    "RandDist",  #262 (line in Coconut source)
    "randn",  #263 (line in Coconut source)
    "randomVector",  #264 (line in Coconut source)
    "rowOuters",  #265 (line in Coconut source)
    "separable",  #266 (line in Coconut source)
    "Uniform",  #267 (line in Coconut source)
    "uniformSample"]  #268 (line in Coconut source)
