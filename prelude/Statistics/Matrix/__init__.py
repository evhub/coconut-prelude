#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x456430c0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Matrix/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Matrix (the dense-linear-algebra package): small matrices of floats,
in row-major order.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Data.Vector import Vector as _Vector  #10 (line in Coconut source)
from prelude.Statistics.Internal import _total  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", '_Vector[float]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', '_Vector[float]', _coconut.globals())  #14 (line in Coconut source)



class Matrix(_coconut.NamedTuple("Matrix", [("rows", 'int'), ("cols", 'int'), ("vector", '_Vector[float]')])):  #17 (line in Coconut source)
    """
    data Matrix = Matrix {rows :: Int, cols :: Int, vector :: Vector Double}
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('rows', 'cols', 'vector')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        rows: int  #17 (line in Coconut source)
        cols: int  #17 (line in Coconut source)
        vector: _Vector[float]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, cols, vector,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @_coconut_tco  #21 (line in Coconut source)
    def __matmul__(self, other: Matrix) -> Matrix:  #21 (line in Coconut source)
        return _coconut_tail_call_of(multiply)(self, other)  #21 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'cols', 'vector'))  #21 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def fromVector(r: int, c: int, xs: _coconut.typing.Sequence[float]) -> Matrix:  #24 (line in Coconut source)
    """
    fromVector :: Int -> Int -> Vector Double -> Matrix
    -- how many rows and columns there are, and all of it, row by row
    """  #28 (line in Coconut source)
    if r * c == len(xs):  #31 (line in Coconut source)
        return Matrix(r, c, tuple((float(x) for x in xs)))  #30 (line in Coconut source)
    return _coconut_tail_call_of(error)("fromVector: input size mismatch")  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVector)  #24 (line in Coconut source)


fromList = fromVector  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def fromRows(xss: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]) -> Matrix:  #39 (line in Coconut source)
    """
    fromRows :: [Vector] -> Matrix
    """  #42 (line in Coconut source)
    if not xss:  #43 (line in Coconut source)
        return _coconut_tail_call_of(error)("fromRows: empty list of rows!")  #44 (line in Coconut source)
    elif any((len(xs) != len(xss[0]) for xs in xss)):  #45 (line in Coconut source)
        return _coconut_tail_call_of(error)("fromRows: row sizes do not match")  #46 (line in Coconut source)
    elif not xss[0]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(error)("fromRows: zero columns in matrix")  #48 (line in Coconut source)
    return _coconut_tail_call_of(fromVector)(len(xss), len(xss[0]), (list)((flatten)(xss)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRows)  #39 (line in Coconut source)


fromRowLists = fromRows  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def fromColumns(xss: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]) -> Matrix:  #55 (line in Coconut source)
    """
    fromColumns :: [Vector] -> Matrix
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(transpose)(fromRows(xss))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColumns)  #55 (line in Coconut source)


def toVector(m: Matrix) -> _Vector[float]:  #62 (line in Coconut source)
    """
    toVector :: Matrix -> Vector Double
    """  #65 (line in Coconut source)
    return m.vector  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVector)  #62 (line in Coconut source)


def toList(m: Matrix) -> T.List[float]:  #69 (line in Coconut source)
    """
    toList :: Matrix -> [Double]
    """  #72 (line in Coconut source)
    return list(m.vector)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #69 (line in Coconut source)


def toRows(m: Matrix) -> T.List[_Vector[float]]:  #76 (line in Coconut source)
    """
    toRows :: Matrix -> [Vector]
    """  #79 (line in Coconut source)
    return [row(m, i) for i in range(m.rows)]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRows)  #76 (line in Coconut source)


def toRowLists(m: Matrix) -> T.List[T.List[float]]:  #83 (line in Coconut source)
    """
    toRowLists :: Matrix -> [[Double]]
    """  #86 (line in Coconut source)
    return [list(r) for r in toRows(m)]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRowLists)  #83 (line in Coconut source)


def toColumns(m: Matrix) -> T.List[_Vector[float]]:  #90 (line in Coconut source)
    """
    toColumns :: Matrix -> [Vector]
    """  #93 (line in Coconut source)
    return [column(m, j) for j in range(m.cols)]  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColumns)  #90 (line in Coconut source)


def generate(r: int, c: int, func: _coconut.typing.Callable[[int, int], float]) -> Matrix:  #97 (line in Coconut source)
    """
    generate :: Int -> Int -> (Int -> Int -> Double) -> Matrix
    """  #100 (line in Coconut source)
    return Matrix(r, c, tuple((func(i, j) for i, j in cartesian_product(range(r), range(c)))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def generateSym(n: int, func: _coconut.typing.Callable[[int, int], float]) -> Matrix:  #104 (line in Coconut source)
    """
    generateSym :: Int -> (Int -> Int -> Double) -> Matrix
    -- a symmetric one, calling func only for j >= i
    """  #108 (line in Coconut source)
    _coconut_where_half_0 = [[func(i, j) for j in range(i, n)] for i in range(n)]  #110 (line in Coconut source)


    return _coconut_tail_call_of(generate)(n, n, lambda i, j: _coconut_where_half_0[min(i, j)][abs(i - j)])  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateSym)  #104 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def ident(n: int) -> Matrix:  #113 (line in Coconut source)
    """
    ident :: Int -> Matrix
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(diag)((1.0,) * n)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ident)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def diag(xs: _coconut.typing.Sequence[float]) -> Matrix:  #120 (line in Coconut source)
    """
    diag :: Vector -> Matrix
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(generate)(len(xs), len(xs), lambda i, j: xs[i] if i == j else 0.0)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diag)  #120 (line in Coconut source)


def dimension(m: Matrix) -> (_coconut.typing.Tuple[int, int]):  #127 (line in Coconut source)
    """
    dimension :: Matrix -> (Int, Int)
    """  #130 (line in Coconut source)
    return (m.rows, m.cols)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimension)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def center(m: Matrix) -> float:  #134 (line in Coconut source)
    """
    center :: Matrix -> Double
    -- the element in the middle
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(unsafeIndex)(m, m.rows // 2, m.cols // 2)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _dot(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> float:  #142 (line in Coconut source)
    return _coconut_tail_call_of(_total)([x * y for x, y in zip(xs, ys)])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot)  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def multiply(m1: Matrix, m2: Matrix) -> Matrix:  #145 (line in Coconut source)
    """
    multiply :: Matrix -> Matrix -> Matrix
    """  #148 (line in Coconut source)
    if m1.cols == m2.rows:  #157 (line in Coconut source)
        return Matrix(  #150 (line in Coconut source)
                m1.rows,  #151 (line in Coconut source)
                m2.cols,  #152 (line in Coconut source)
                tuple(  #153 (line in Coconut source)
                    (_dot(xs, ys) for xs, ys in cartesian_product(toRows(m1), toColumns(m2)))))  #154 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"multiply: matrices unconformable {(m1.cols, m2.rows)}")  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiply)  #145 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def multiplyV(m: Matrix, xs: _coconut.typing.Sequence[float]) -> _Vector[float]:  #162 (line in Coconut source)
    """
    multiplyV :: Matrix -> Vector -> Vector
    """  #165 (line in Coconut source)
    if m.cols == len(xs):  #167 (line in Coconut source)
        return tuple((_dot(xs, ys) for ys in toRows(m)))  #167 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"multiplyV: matrix/vector unconformable {(m.cols, len(xs))}")  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplyV)  #162 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def transpose(m: Matrix) -> Matrix:  #172 (line in Coconut source)
    """
    transpose :: Matrix -> Matrix
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(generate)(m.cols, m.rows, lambda i, j: unsafeIndex(m, j, i))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #172 (line in Coconut source)


def power(m: Matrix, n: int) -> Matrix:  #179 (line in Coconut source)
    """
    power :: Matrix -> Int -> Matrix
    -- for a positive n
    """  #183 (line in Coconut source)
    if n == 1:  #184 (line in Coconut source)
        return m  #185 (line in Coconut source)
    half = power(m, n // 2)  #186 (line in Coconut source)
    return half @ half @ m if n % 2 else half @ half  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #179 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def norm(xs: _coconut.typing.Sequence[float]) -> float:  #190 (line in Coconut source)
    """
    norm :: Vector -> Double
    -- the length of a vector
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of((_math.sqrt))(_dot(xs, xs))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #190 (line in Coconut source)


def column(m: Matrix, j: int) -> _Vector[float]:  #198 (line in Coconut source)
    """
    column :: Matrix -> Int -> Vector
    """  #201 (line in Coconut source)
    return m.vector[j::m.cols]  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #198 (line in Coconut source)


def row(m: Matrix, i: int) -> _Vector[float]:  #205 (line in Coconut source)
    """
    row :: Matrix -> Int -> Vector
    """  #208 (line in Coconut source)
    return m.vector[i * m.cols:(i + 1) * m.cols]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row)  #205 (line in Coconut source)


def unsafeIndex(m: Matrix, i: int, j: int) -> float:  #212 (line in Coconut source)
    """
    unsafeIndex :: Matrix -> Int -> Int -> Double
    -- the element in a row and a column
    """  #216 (line in Coconut source)
    return m.vector[i * m.cols + j]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeIndex)  #212 (line in Coconut source)


def map(func: _coconut.typing.Callable[[float], float], m: Matrix) -> Matrix:  #220 (line in Coconut source)
    """
    map :: (Double -> Double) -> Matrix -> Matrix
    """  #223 (line in Coconut source)
    return Matrix(m.rows, m.cols, tuple((func(x) for x in m.vector)))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #220 (line in Coconut source)


def hasNaN(m: Matrix) -> bool:  #227 (line in Coconut source)
    """
    hasNaN :: Matrix -> Bool
    """  #230 (line in Coconut source)
    return any((_math.isnan(x) for x in m.vector))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasNaN)  #227 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def bounds(func: _coconut.typing.Callable[[_Vector[float], int], _coconut_typevar_R_0], m: Matrix, i: int, j: int) -> _coconut_typevar_R_0:  #234 (line in Coconut source)
    """
    bounds :: (Vector -> Int -> r) -> Matrix -> Int -> Int -> r
    -- func with the vector and where the element of a row and a column is in it
    """  #238 (line in Coconut source)
    if not 0 <= i < m.rows:  #240 (line in Coconut source)
        return _coconut_tail_call_of(error)("bounds: row out of bounds")  #240 (line in Coconut source)
    if not 0 <= j < m.cols:  #241 (line in Coconut source)
        return _coconut_tail_call_of(error)("bounds: column out of bounds")  #241 (line in Coconut source)
    return _coconut_tail_call_of(func)(m.vector, i * m.cols + j)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #234 (line in Coconut source)


__all__ = [  #246 (line in Coconut source)
    "Matrix",  #247 (line in Coconut source)
    "fromVector",  #248 (line in Coconut source)
    "fromList",  #249 (line in Coconut source)
    "fromRows",  #250 (line in Coconut source)
    "fromRowLists",  #251 (line in Coconut source)
    "fromColumns",  #252 (line in Coconut source)
    "toVector",  #253 (line in Coconut source)
    "toList",  #254 (line in Coconut source)
    "toRows",  #255 (line in Coconut source)
    "toRowLists",  #256 (line in Coconut source)
    "toColumns",  #257 (line in Coconut source)
    "generate",  #258 (line in Coconut source)
    "generateSym",  #259 (line in Coconut source)
    "ident",  #260 (line in Coconut source)
    "diag",  #261 (line in Coconut source)
    "dimension",  #262 (line in Coconut source)
    "center",  #263 (line in Coconut source)
    "multiply",  #264 (line in Coconut source)
    "multiplyV",  #265 (line in Coconut source)
    "transpose",  #266 (line in Coconut source)
    "power",  #267 (line in Coconut source)
    "norm",  #268 (line in Coconut source)
    "column",  #269 (line in Coconut source)
    "row",  #270 (line in Coconut source)
    "unsafeIndex",  #271 (line in Coconut source)
    "map",  #272 (line in Coconut source)
    "hasNaN",  #273 (line in Coconut source)
    "bounds",  #274 (line in Coconut source)
    "Vector"]  #275 (line in Coconut source)
