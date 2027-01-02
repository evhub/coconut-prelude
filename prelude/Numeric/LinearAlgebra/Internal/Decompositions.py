#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x777605cb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Numeric/LinearAlgebra/Internal/Decompositions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What hmatrix has LAPACK do: the algorithms themselves, on matrices as tuples of rows, of
floats or complex numbers. Those that only add, multiply, and divide also work on other
fields, such as Fractions and Mods.

They follow LAPACK's conventions, so that the results are as similar as they can be, except
for the singular values, which come from Jacobi's rotations rather than from a bidiagonal matrix.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from math import copysign as _copysign  #11 (line in Coconut source)
from math import hypot as _hypot  #11 (line in Coconut source)
from math import sqrt as _sqrt  #11 (line in Coconut source)

if TYPE_CHECKING:  #13 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", '_coconut.typing.Sequence[T.Any]')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    Row = _coconut_type_alias('Row', '_coconut.typing.Sequence[T.Any]', _coconut.globals())  #13 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    Rows = _coconut.TypeAliasType("Rows", '_coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Rows = _coconut_type_alias('Rows', '_coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]', _coconut.globals())  #14 (line in Coconut source)


_EPS: float = 2.0**-52  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


# Small things:


def transposed(a: Rows) -> Rows:  #22 (line in Coconut source)
    """a's columns."""  #23 (line in Coconut source)
    return tuple(zip(*a))  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposed)  #22 (line in Coconut source)


def adjoint(a: Rows) -> Rows:  #27 (line in Coconut source)
    """a's columns, with their conjugates."""  #28 (line in Coconut source)
    return tuple((tuple((x.conjugate() for x in xs)) for xs in zip(*a)))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjoint)  #27 (line in Coconut source)


def identity(n: int, k: _coconut.typing.Optional[int]=None) -> Rows:  #32 (line in Coconut source)
    """The first k columns of the identity (or all of them)."""  #33 (line in Coconut source)
    return tuple((tuple((1.0 if i == j else 0.0 for j in range((n if k is None else k)))) for i in range(n)))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identity)  #32 (line in Coconut source)


def product(a: Rows, b: Rows) -> Rows:  #37 (line in Coconut source)
    """The product of matrices."""  #38 (line in Coconut source)
    _coconut_where_columns_0 = transposed(b)  #40 (line in Coconut source)


    return tuple((tuple((sum(map((_coconut.operator.mul), xs, col)) for col in _coconut_where_columns_0)) for xs in a))  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #37 (line in Coconut source)


def _flipped(a: Rows) -> Rows:  #43 (line in Coconut source)
    """Upside down, and from right to left."""  #44 (line in Coconut source)
    return tuple((xs[::-1] for xs in a[::-1]))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #43 (line in Coconut source)


def _replaced(xs: _coconut.typing.Sequence[T.Any], i: int, x: T.Any) -> T.Tuple[T.Any, ...]:  #48 (line in Coconut source)
    """xs, with x in place of the ith."""  #49 (line in Coconut source)
    return (*xs[:i], x, *xs[i + 1:])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _swapped(xs: _coconut.typing.Sequence[T.Any], i: int, j: int) -> _coconut.typing.Sequence[T.Any]:  #53 (line in Coconut source)
    """xs, where the ith and jth have changed places."""  #54 (line in Coconut source)
    if i == j:  #55 (line in Coconut source)
        return xs  #55 (line in Coconut source)
    return _coconut_tail_call_of(_replaced)(_replaced(xs, i, xs[j]), j, xs[i])  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #53 (line in Coconut source)


def _weight(x: T.Any) -> T.Any:  #58 (line in Coconut source)
    """How good a pivot an element is."""  #59 (line in Coconut source)
    return (  #60 (line in Coconut source)
        abs(x.real) + abs(x.imag)  #61 (line in Coconut source)
        if (_coconut.isinstance)(x, complex)  #62 (line in Coconut source)
        else abs(x)  #63 (line in Coconut source)
        if (hasattr)(x, "__abs__")  #64 (line in Coconut source)
        else int(x != x - x))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weight)  #58 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def norm(xs: _coconut.typing.Iterable[T.Any]) -> float:  #69 (line in Coconut source)
    """A vector's length."""  #70 (line in Coconut source)
    return _coconut_tail_call_of(_hypot)(*map(abs, xs))  #71 (line in Coconut source)


# LU:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #69 (line in Coconut source)


def lu(a: Rows) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[int]]):  #77 (line in Coconut source)
    """
    The LU decomposition, in one matrix (whose lower part has a diagonal of ones that isn't
    there), and which row each was swapped with.
    """  #81 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[Rows, Rows, _coconut.typing.Sequence[int]]), k: int) -> (_coconut.typing.Tuple[Rows, Rows, _coconut.typing.Sequence[int]]):  #83 (line in Coconut source)
        done, rest, swaps = state  #84 (line in Coconut source)
        p = max(range(len(rest)), key=lambda i: _weight(rest[i][k]))  #85 (line in Coconut source)
        pivot, *others = _swapped(rest, 0, p)  #86 (line in Coconut source)
        return (  #87 (line in Coconut source)
            (*done, pivot),  #88 (line in Coconut source)
            tuple((_eliminated(pivot, xs, k) for xs in others)),  #89 (line in Coconut source)
            (*swaps, p + k))  #90 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Rows": lambda: Rows, "int": lambda: int})  #83 (line in Coconut source)


    start: (_coconut.typing.Tuple[Rows, Rows, _coconut.typing.Sequence[int]]) = ((), a, ())  #93 (line in Coconut source)
    done, rest, swaps = reduce(step, range(min(len(a), len(a[0]) if a else 0)), start)  #94 (line in Coconut source)
    return ((*done, *rest), swaps)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lu)  #77 (line in Coconut source)


def _eliminated(pivot: Row, xs: Row, k: int) -> Row:  #98 (line in Coconut source)
    """A row without its kth element, in whose place is what the pivot's row was multiplied by."""  #99 (line in Coconut source)
    _coconut_where_f_0 = xs[k] / pivot[k] if _weight(pivot[k]) else pivot[k]  #105 (line in Coconut source)


    return (  #100 (line in Coconut source)
        xs  #101 (line in Coconut source)
        if not _weight(pivot[k]) or not _weight(xs[k])  #102 (line in Coconut source)
        else (*xs[:k], _coconut_where_f_0, *[x - _coconut_where_f_0 * y for x, y in zip(xs[k + 1:], pivot[k + 1:])]))  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eliminated)  #98 (line in Coconut source)


def permuted(swaps: _coconut.typing.Sequence[int], b: Rows) -> Rows:  #108 (line in Coconut source)
    """b, with the rows swapped as lu did."""  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _coconut_lambda_0(acc: Rows, ip: (_coconut.typing.Tuple[int, int])) -> Rows:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_swapped)(acc, *ip)  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #110 (line in Coconut source)
        lambda: {"Rows": lambda: Rows, "_coconut": lambda: _coconut, "int": lambda: int})  #111 (line in Coconut source)



    return reduce(  #110 (line in Coconut source)
        (_coconut_lambda_0),  #111 (line in Coconut source)
        enumerate(swaps),  #112 (line in Coconut source)
        b)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permuted)  #108 (line in Coconut source)


def forward(l: Rows, b: Rows, unit: bool=False) -> Rows:  #117 (line in Coconut source)
    """
    The solution of a lower triangular system, whose matrix's other half isn't looked at (nor its
    diagonal, if it's all ones).
    """  #121 (line in Coconut source)
    def _coconut_where_solved_0(xs: Rows, i: int) -> Rows:  #122 (line in Coconut source)
        return (*xs, _over_diagonal(l[i][i], _less(b[i], l[i][:i], xs), unit))  #124 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_solved_0, None, lambda: {"Rows": lambda: Rows, "int": lambda: int})  #123 (line in Coconut source)


    return reduce(_coconut_where_solved_0, range(len(l)), ())  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(forward)  #117 (line in Coconut source)


def backward(u: Rows, b: Rows) -> Rows:  #128 (line in Coconut source)
    """The solution of an upper triangular system."""  #129 (line in Coconut source)
    return forward(_flipped(u), b[::-1])[::-1]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backward)  #128 (line in Coconut source)


def _less(y: Row, cs: Row, xs: Rows) -> Row:  #133 (line in Coconut source)
    """A row less the product of a row and a matrix."""  #134 (line in Coconut source)
    return (  #135 (line in Coconut source)
        tuple((z - sum(map((_coconut.operator.mul), cs, col)) for z, col in zip(y, zip(*xs))))  #136 (line in Coconut source)
        if cs  #137 (line in Coconut source)
        else tuple(y))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_less)  #133 (line in Coconut source)


def _over_diagonal(d: T.Any, y: Row, unit: bool) -> Row:  #142 (line in Coconut source)
    """A row divided by an element of the diagonal."""  #143 (line in Coconut source)
    return y if unit else tuple((z / d for z in y))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_diagonal)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def lu_solve(packed: Rows, swaps: _coconut.typing.Sequence[int], b: Rows) -> Rows:  #147 (line in Coconut source)
    """The solution of a system whose matrix lu has taken apart."""  #148 (line in Coconut source)
    return _coconut_tail_call_of(backward)(packed, forward(packed, permuted(swaps, b), True))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lu_solve)  #147 (line in Coconut source)


def is_singular(packed: Rows) -> bool:  #152 (line in Coconut source)
    """Whether there's a zero on lu's diagonal."""  #153 (line in Coconut source)
    return any((not _weight(xs[i]) for i, xs in enumerate(packed)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_singular)  #152 (line in Coconut source)


def tridiagonal_solve(dl: Row, d: Row, du: Row, b: Rows) -> Rows:  #157 (line in Coconut source)
    """The solution of a system whose matrix only has elements beside its diagonal."""  #158 (line in Coconut source)

    # each row of the upper triangular matrix has three elements, and the right-hand sides
    def step(state: (_coconut.typing.Tuple[Rows, Row]), line: Row) -> (_coconut.typing.Tuple[Rows, Row]):  #161 (line in Coconut source)
        done, last = state  #162 (line in Coconut source)
        (x0, *xs), (y0, *ys) = last, line  #163 (line in Coconut source)
        return (  #164 (line in Coconut source)
            ((*done, last), combined(y0 / x0, xs, ys))  #165 (line in Coconut source)
            if _weight(x0) >= _weight(y0)  #166 (line in Coconut source)
            else ((*done, line), combined(x0 / y0, ys, xs)))  #167 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Rows": lambda: Rows, "Row": lambda: Row})  #161 (line in Coconut source)


    def combined(f: T.Any, pivot: Row, other: Row) -> Row:  #170 (line in Coconut source)
        return (other[0] - f * pivot[0],  #171 (line in Coconut source)
            other[1] - f * pivot[1],  #172 (line in Coconut source)
            0.0,  #173 (line in Coconut source)
            tuple((y - f * x for x, y in zip(pivot[2], other[2]))))  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combined, None, lambda: {"T": lambda: T, "Row": lambda: Row})  #170 (line in Coconut source)


    def back(xss: Rows, line: Row) -> Rows:  #177 (line in Coconut source)
        x0, x1, x2, ys = line  #178 (line in Coconut source)
        known = [(x1, xss[0]),] if xss else []  #179 (line in Coconut source)
        further = [(x2, xss[1]),] if len(xss) > 1 else []  #180 (line in Coconut source)
        return (  #181 (line in Coconut source)
            tuple(  #182 (line in Coconut source)
                ((y - sum((c * xs[j] for c, xs in known + further))) / x0  #183 (line in Coconut source)
                for j, y in enumerate(ys))),  #184 (line in Coconut source)
            *xss)  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(back, None, lambda: {"Rows": lambda: Rows, "Row": lambda: Row})  #177 (line in Coconut source)


    upper = (*du, 0.0)  #189 (line in Coconut source)
    done, last = reduce(  #190 (line in Coconut source)
        step,  #191 (line in Coconut source)
        [(dl[i], d[i + 1], upper[i + 1], b[i + 1]) for i in range(len(d) - 1)],  #192 (line in Coconut source)
        ((), (d[0], upper[0], 0.0, b[0])))  #193 (line in Coconut source)
    return reduce(back, reversed((*done, last)), ())  #195 (line in Coconut source)


# Positive definite and symmetric matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tridiagonal_solve)  #157 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def cholesky(a: Rows) -> _coconut.typing.Optional[Rows]:  #201 (line in Coconut source)
    """The upper triangular c whose adjoint(c) by c is a, of which only the upper half is used."""  #202 (line in Coconut source)

    @_coconut_tco  #204 (line in Coconut source)
    def go(rest: Rows, done: Rows) -> _coconut.typing.Optional[Rows]:  #204 (line in Coconut source)
        while True:  #204 (line in Coconut source)
            if not rest:  #205 (line in Coconut source)
                return tuple(((*([0.0,] * i), *xs) for i, xs in enumerate(done)))  #206 (line in Coconut source)
            first, *others = rest  #207 (line in Coconut source)
            if not first[0].real > 0:  #208 (line in Coconut source)
                return None  #209 (line in Coconut source)
            d = _sqrt(first[0].real)  #210 (line in Coconut source)
            u = (d, *[x / d for x in first[1:]])  #211 (line in Coconut source)
            try:  #212 (line in Coconut source)
                _coconut_tre_check_0 = go is _coconut_recursive_func_0  #212 (line in Coconut source)
            except _coconut.NameError:  #212 (line in Coconut source)
                _coconut_tre_check_0 = False  #212 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #212 (line in Coconut source)
                (rest, done,) = (  #212 (line in Coconut source)
                    tuple(  #213 (line in Coconut source)
                        (_minus_scaled(u[i].conjugate(), u[i:], xs)  #214 (line in Coconut source)
                        for i, xs in enumerate(others, 1))),  #215 (line in Coconut source)
                    (*done, u),)  #217 (line in Coconut source)
                continue  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                return _coconut_tail_call_of(go)(  #212 (line in Coconut source)
                    tuple(  #213 (line in Coconut source)
                        (_minus_scaled(u[i].conjugate(), u[i:], xs)  #214 (line in Coconut source)
                        for i, xs in enumerate(others, 1))),  #215 (line in Coconut source)
                    (*done, u))  #217 (line in Coconut source)
            return None  #204 (line in Coconut source)

    _coconut_recursive_func_0 = go  #204 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Rows": lambda: Rows, "_coconut": lambda: _coconut})  #204 (line in Coconut source)


    return _coconut_tail_call_of(go)(tuple((tuple(xs[i:]) for i, xs in enumerate(a))), ())  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cholesky)  #201 (line in Coconut source)


def _minus_scaled(f: T.Any, us: Row, xs: Row) -> Row:  #223 (line in Coconut source)
    """xs, less f of us."""  #224 (line in Coconut source)
    return tuple([x - f * u for x, u in zip(xs, us)])  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minus_scaled)  #223 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def ldl(a: Rows) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[int]]):  #228 (line in Coconut source)
    """
    The LDL decomposition of a Hermitian matrix (Bunch and Kaufman's), from its lower half, as
    LAPACK's zhetrf gives it: with blocks of one or two rows on the diagonal, and for each row,
    what it was swapped with (from 1, and negative for a block of two).
    """  #233 (line in Coconut source)

    @_coconut_tco  #235 (line in Coconut source)
    def go(s: Rows, columns: Rows, swaps: _coconut.typing.Sequence[int]) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[int]]):  #235 (line in Coconut source)
        while True:  #235 (line in Coconut source)
            if not s:  #236 (line in Coconut source)
                return (transposed(columns), swaps)  #237 (line in Coconut source)
            k = len(columns)  #238 (line in Coconut source)
            size, kp = _pivot(s)  #239 (line in Coconut source)
            kk = size - 1  #240 (line in Coconut source)
            t = transposed(_swapped(transposed(_swapped(s, kk, kp)), kk, kp))  #241 (line in Coconut source)
            corner = [xs[:size] for xs in t[:size]]  #242 (line in Coconut source)
            below = [xs[:size] for xs in t[size:]]  #243 (line in Coconut source)
            ls = (  #244 (line in Coconut source)
                [_divided(corner, xs) for xs in below]  #245 (line in Coconut source)
                if any((_weight(x) for xs in corner for x in xs))  #246 (line in Coconut source)
                else below)  #247 (line in Coconut source)
            rest = tuple(  #249 (line in Coconut source)
                (tuple(  #250 (line in Coconut source)
                    (y - sum((x * z.conjugate() for x, z in zip(li, wj)))  #251 (line in Coconut source)
                    for y, wj in zip(t[i + size][size:], below)))  #252 (line in Coconut source)
                for i, li in enumerate(ls)))  #254 (line in Coconut source)
            found = [  #256 (line in Coconut source)
                (0.0,) * k  #257 (line in Coconut source)
                + tuple((corner[i][j] if i >= j else 0.0 for i in range(size)))  #258 (line in Coconut source)
                + tuple((li[j] for li in ls))  #259 (line in Coconut source)
                for j in range(size)]  #260 (line in Coconut source)
            place = k + kp + 1  #262 (line in Coconut source)
            try:  #263 (line in Coconut source)
                _coconut_tre_check_0 = go is _coconut_recursive_func_1  #263 (line in Coconut source)
            except _coconut.NameError:  #263 (line in Coconut source)
                _coconut_tre_check_0 = False  #263 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #263 (line in Coconut source)
                (s, columns, swaps,) = (  #263 (line in Coconut source)
                    rest, (*columns, *found), (*swaps, *([place,] if size == 1 else [-place,] * 2)),)  #264 (line in Coconut source)
                continue  #263 (line in Coconut source)
            else:  #263 (line in Coconut source)
                return _coconut_tail_call_of(go)(  #263 (line in Coconut source)
                    rest, (*columns, *found), (*swaps, *([place,] if size == 1 else [-place,] * 2)))  #264 (line in Coconut source)
            return None  #235 (line in Coconut source)

    _coconut_recursive_func_1 = go  #235 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Rows": lambda: Rows, "_coconut": lambda: _coconut, "int": lambda: int})  #235 (line in Coconut source)


    lower = [  #267 (line in Coconut source)
        tuple(  #268 (line in Coconut source)
            (xs[j] if j < i else xs[i].real if i == j else a[j][i].conjugate()  #269 (line in Coconut source)
            for j in range(len(a))))  #270 (line in Coconut source)
        for i, xs in enumerate(a)]  #272 (line in Coconut source)
    return _coconut_tail_call_of(go)(tuple(lower), (), ())  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ldl)  #228 (line in Coconut source)


def _pivot(s: Rows) -> (_coconut.typing.Tuple[int, int]):  #277 (line in Coconut source)
    """How many rows the next block has, and which one to swap its last with."""  #278 (line in Coconut source)
    alpha = (1 + _sqrt(17)) / 8  #279 (line in Coconut source)
    first = abs(s[0][0])  #280 (line in Coconut source)
    if len(s) == 1:  #281 (line in Coconut source)
        return (1, 0)  #282 (line in Coconut source)
    at = max(range(1, len(s)), key=lambda i: _weight(s[i][0]))  #283 (line in Coconut source)
    greatest = _weight(s[at][0])  #284 (line in Coconut source)
    if first >= alpha * greatest:  #285 (line in Coconut source)
        return (1, 0)  #286 (line in Coconut source)
    other = max((_weight(x) for j, x in enumerate(s[at]) if j != at))  #287 (line in Coconut source)
    return (  #288 (line in Coconut source)
        (1, 0)  #289 (line in Coconut source)
        if first >= alpha * greatest * (greatest / other)  #290 (line in Coconut source)
        else (1, at)  #291 (line in Coconut source)
        if abs(s[at][at]) >= alpha * other  #292 (line in Coconut source)
        else (2, at))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pivot)  #277 (line in Coconut source)


def _divided(corner: Rows, xs: Row) -> Row:  #297 (line in Coconut source)
    """A row by the inverse of a block of one or two rows."""  #298 (line in Coconut source)
    if len(xs) == 1:  #299 (line in Coconut source)
        return (xs[0] / corner[0][0],)  #300 (line in Coconut source)
    (a, b), (c, d) = corner  #301 (line in Coconut source)
    x, y = xs  #302 (line in Coconut source)
    return ((x * d - y * c) / (a * d - b * c), (y * a - x * b) / (a * d - b * c))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #297 (line in Coconut source)


def ldl_solve(packed: Rows, swaps: _coconut.typing.Sequence[int], b: Rows) -> Rows:  #306 (line in Coconut source)
    """The solution of a system whose matrix ldl has taken apart."""  #307 (line in Coconut source)

    @_coconut_tco  #309 (line in Coconut source)
    def blocks(k: int, found: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, int])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, int])]:  #309 (line in Coconut source)
        while True:  #309 (line in Coconut source)
            if k >= len(swaps):  #311 (line in Coconut source)
                return found  #311 (line in Coconut source)
            if swaps[k] > 0:  #313 (line in Coconut source)
                try:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = blocks is _coconut_recursive_func_2  #312 (line in Coconut source)
                except _coconut.NameError:  #312 (line in Coconut source)
                    _coconut_tre_check_0 = False  #312 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #312 (line in Coconut source)
                    (k, found,) = (k + 1, (*found, (k, 1, swaps[k] - 1)),)  #312 (line in Coconut source)
                    continue  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    return _coconut_tail_call_of(blocks)(k + 1, (*found, (k, 1, swaps[k] - 1)))  #312 (line in Coconut source)
            try:  #314 (line in Coconut source)
                _coconut_tre_check_0 = blocks is _coconut_recursive_func_2  #314 (line in Coconut source)
            except _coconut.NameError:  #314 (line in Coconut source)
                _coconut_tre_check_0 = False  #314 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #314 (line in Coconut source)
                (k, found,) = (k + 2, (*found, (k, 2, -swaps[k] - 1)),)  #314 (line in Coconut source)
                continue  #314 (line in Coconut source)
            else:  #314 (line in Coconut source)
                return _coconut_tail_call_of(blocks)(k + 2, (*found, (k, 2, -swaps[k] - 1)))  #314 (line in Coconut source)
            return None  #309 (line in Coconut source)

    _coconut_recursive_func_2 = blocks  #309 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(blocks, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #309 (line in Coconut source)


    def down(ys: Rows, block: (_coconut.typing.Tuple[int, int, int])) -> Rows:  #317 (line in Coconut source)
        k, size, kp = block  #318 (line in Coconut source)
        xs = _swapped(ys, k + size - 1, kp)  #319 (line in Coconut source)
        pivots = xs[k:k + size]  #320 (line in Coconut source)
        corner = [[  #321 (line in Coconut source)
                packed[k + i][k + j] if i >= j else packed[k + j][k + i].conjugate()  #323 (line in Coconut source)
                for j in range(size)]  #324 (line in Coconut source)
            for i in range(size)]  #326 (line in Coconut source)
        return (  #328 (line in Coconut source)
            *xs[:k],  #329 (line in Coconut source)
            *transposed([_divided(transposed(corner), ys) for ys in zip(*pivots)]), *[  #330 (line in Coconut source)
                _less(ys, packed[i][k:k + size], pivots)  #332 (line in Coconut source)
                for i, ys in enumerate(xs[k + size:], k + size)])  #333 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(down, None, lambda: {"Rows": lambda: Rows, "_coconut": lambda: _coconut, "int": lambda: int})  #317 (line in Coconut source)


    @_coconut_tco  #337 (line in Coconut source)
    def up(xs: Rows, block: (_coconut.typing.Tuple[int, int, int])) -> Rows:  #337 (line in Coconut source)
        k, size, kp = block  #338 (line in Coconut source)
        known = xs[k + size:]  #339 (line in Coconut source)
        found = [  #340 (line in Coconut source)
            _less(  #341 (line in Coconut source)
                xs[k + j],  #342 (line in Coconut source)
                [packed[i][k + j].conjugate() for i in range(k + size, len(xs))],  #343 (line in Coconut source)
                known)  #344 (line in Coconut source)
            for j in range(size)]  #346 (line in Coconut source)
        return _coconut_tail_call_of(_swapped)((*xs[:k], *found, *known), k + size - 1, kp)  #348 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(up, None, lambda: {"Rows": lambda: Rows, "_coconut": lambda: _coconut, "int": lambda: int})  #337 (line in Coconut source)


    steps = blocks(0, ())  #350 (line in Coconut source)
    return reduce(up, reversed(steps), reduce(down, steps, b))  #351 (line in Coconut source)


# Householder's reflections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ldl_solve)  #306 (line in Coconut source)


def reflector(xs: Row) -> (_coconut.typing.Tuple[T.Any, T.Any, Row]):  #357 (line in Coconut source)
    """
    The reflection H = I - t v v* whose adjoint takes xs to (b, 0, 0, …), as (b, t, v), where v
    starts with 1.
    """  #361 (line in Coconut source)
    x, *rest = xs  #362 (line in Coconut source)
    length = norm(rest)  #363 (line in Coconut source)
    if not length and not x.imag:  #364 (line in Coconut source)
        return (x, 0.0, (1.0, *([0.0,] * len(rest))))  #365 (line in Coconut source)
    b = -_copysign(_hypot(abs(x), length), x.real)  #366 (line in Coconut source)
    return (b, (b - x) / b, (1.0, *[y / (x - b) for y in rest]))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflector)  #357 (line in Coconut source)


def reflect(t: T.Any, v: Row, a: Rows) -> Rows:  #370 (line in Coconut source)
    """(I - t v v*) a."""  #371 (line in Coconut source)
    _coconut_where_conjugates_0 = [y.conjugate() for y in v]  #380 (line in Coconut source)
    _coconut_where_ws_0 = [t * sum(map((_coconut.operator.mul), _coconut_where_conjugates_0, col)) for col in zip(*a)] if t else []  #381 (line in Coconut source)


    return (  #372 (line in Coconut source)
        tuple(  #373 (line in Coconut source)
            (tuple([x - y * w for x, w in zip(xs, _coconut_where_ws_0)]) if y else xs  #374 (line in Coconut source)
            for xs, y in zip(a, v)))  #375 (line in Coconut source)
        if t  #377 (line in Coconut source)
        else tuple(a))  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #370 (line in Coconut source)


def _reflect_row(t: T.Any, v: Row, k: int, xs: Row) -> Row:  #384 (line in Coconut source)
    """xs (I - t v v*), where v is for the elements from the kth on."""  #385 (line in Coconut source)
    if not t:  #386 (line in Coconut source)
        return xs  #387 (line in Coconut source)
    part = xs[k:k + len(v)]  #388 (line in Coconut source)
    f = t * sum(map((_coconut.operator.mul), part, v))  #389 (line in Coconut source)
    return (  #390 (line in Coconut source)
        *xs[:k],  #391 (line in Coconut source)
        *[x - f * y.conjugate() for x, y in zip(part, v)],  #392 (line in Coconut source)
        *xs[k + len(v):])  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reflect_row)  #384 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def qr(a: Rows) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])]]):  #397 (line in Coconut source)
    """
    R (without the zeros below its diagonal, so each row is shorter than the one above), and the
    reflections (t, v) whose product is Q.
    """  #401 (line in Coconut source)

    @_coconut_tco  #403 (line in Coconut source)
    def go(rest: Rows, found: Rows, steps: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])]) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])]]):  #403 (line in Coconut source)
        while True:  #403 (line in Coconut source)
            if not rest or not rest[0]:  #404 (line in Coconut source)
                return (found, steps)  #405 (line in Coconut source)
            b, t, v = reflector([xs[0] for xs in rest])  #406 (line in Coconut source)
            first, *others = reflect(t.conjugate(), v, [xs[1:] for xs in rest])  #407 (line in Coconut source)
            try:  #408 (line in Coconut source)
                _coconut_tre_check_0 = go is _coconut_recursive_func_3  #408 (line in Coconut source)
            except _coconut.NameError:  #408 (line in Coconut source)
                _coconut_tre_check_0 = False  #408 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #408 (line in Coconut source)
                (rest, found, steps,) = (tuple(others), (*found, (b, *first)), (*steps, (t, v)),)  #408 (line in Coconut source)
                continue  #408 (line in Coconut source)
            else:  #408 (line in Coconut source)
                return _coconut_tail_call_of(go)(tuple(others), (*found, (b, *first)), (*steps, (t, v)))  #408 (line in Coconut source)
            return None  #403 (line in Coconut source)

    _coconut_recursive_func_3 = go  #403 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Rows": lambda: Rows, "_coconut": lambda: _coconut, "T": lambda: T, "Row": lambda: Row})  #403 (line in Coconut source)


    return _coconut_tail_call_of(go)(a, (), ())  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qr)  #397 (line in Coconut source)


def packed_qr(a: Rows) -> (_coconut.typing.Tuple[Rows, Row]):  #413 (line in Coconut source)
    """The QR decomposition as LAPACK's geqrf gives it: the vs are below R, and the ts beside."""  #414 (line in Coconut source)
    r, steps = qr(a)  #415 (line in Coconut source)
    packed = [  #416 (line in Coconut source)
        tuple(  #417 (line in Coconut source)
            (r[i][j - i] if j >= i else steps[j][1][i - j] if j < len(steps) else 0.0  #418 (line in Coconut source)
            for j in range(len(xs))))  #419 (line in Coconut source)
        for i, xs in enumerate(a)]  #421 (line in Coconut source)
    return (tuple(packed), tuple((t for t, _v in steps)))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packed_qr)  #413 (line in Coconut source)


def unpacked_steps(packed: Rows, ts: Row) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])]:  #426 (line in Coconut source)
    """The reflections in what packed_qr gave."""  #427 (line in Coconut source)
    return tuple(  #428 (line in Coconut source)
        ((t, (1.0, *[xs[j] for xs in packed[j + 1:]])) for j, t in enumerate(ts)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpacked_steps)  #426 (line in Coconut source)


def _reflected(xs: Rows, step: (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[T.Any, Row])])) -> Rows:  #433 (line in Coconut source)
    """One more reflection, of the rows from the kth on."""  #434 (line in Coconut source)
    k, (t, v) = step  #435 (line in Coconut source)
    return (*xs[:k], *reflect(t, v, xs[k:]))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reflected)  #433 (line in Coconut source)


def by_q(steps: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])], b: Rows, shift: int=0) -> Rows:  #439 (line in Coconut source)
    """Q b, where Q is the product of reflections, each of which begins a row lower."""  #440 (line in Coconut source)
    return reduce(_reflected, reversed([*enumerate(steps, shift),]), b)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_q)  #439 (line in Coconut source)


def by_q_adjoint(steps: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])], b: Rows) -> Rows:  #444 (line in Coconut source)
    """Q* b."""  #445 (line in Coconut source)
    return reduce(_reflected, [(k, (t.conjugate(), v)) for k, (t, v) in enumerate(steps)], b)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_q_adjoint)  #444 (line in Coconut source)


def full_r(r: Rows, m: int, n: int) -> Rows:  #449 (line in Coconut source)
    """R, as (m >< n)."""  #450 (line in Coconut source)
    return tuple(((0.0,) * i + tuple(r[i]) if i < len(r) else (0.0,) * n for i in range(m)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(full_r)  #449 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def least_squares(a: Rows, b: Rows) -> Rows:  #454 (line in Coconut source)
    """The best solution of a system with more rows than columns, or the shortest one."""  #455 (line in Coconut source)
    m, n = len(a), len(a[0])  #456 (line in Coconut source)
    r, steps = qr(a if m >= n else adjoint(a))  #457 (line in Coconut source)
    if any((not xs[0] for xs in r)):  #458 (line in Coconut source)
        raise ValueError(  #459 (line in Coconut source)
            "linearSolveLS: the matrix's rank is too low (see linearSolveSVD)")  #460 (line in Coconut source)
    k = min(m, n)  #462 (line in Coconut source)
    square = full_r([xs[:k - i] for i, xs in enumerate(r)], k, k)  #463 (line in Coconut source)
    if m >= n:  #466 (line in Coconut source)
        return _coconut_tail_call_of(backward)(square, by_q_adjoint(steps, b)[:n])  #465 (line in Coconut source)
    return _coconut_tail_call_of(by_q)(  #467 (line in Coconut source)
            steps,  #468 (line in Coconut source)
            (*forward(adjoint(square), b), *([(0.0,) * len(b[0]),] * (n - m))))  #469 (line in Coconut source)


# Eigenvalues:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(least_squares)  #454 (line in Coconut source)


def hessenberg(a: Rows) -> (_coconut.typing.Tuple[Rows, Rows]):  #477 (line in Coconut source)
    """p and h, where a is p h p*, and h has zeros below the elements under its diagonal."""  #478 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])]]), k: int) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, Row])]]):  #480 (line in Coconut source)
        h, steps = state  #481 (line in Coconut source)
        b, t, v = reflector([xs[k] for xs in h[k + 1:]])  #482 (line in Coconut source)
        lower = reflect(t.conjugate(), v, [xs[k + 1:] for xs in h[k + 1:]])  #483 (line in Coconut source)
        found = (  #484 (line in Coconut source)
            *h[:k + 1], *[  #485 (line in Coconut source)
                (*h[i][:k], b if i == k + 1 else 0.0, *xs)  #487 (line in Coconut source)
                for i, xs in enumerate(lower, k + 1)])  #488 (line in Coconut source)
        return (  #491 (line in Coconut source)
            tuple((_reflect_row(t, v, k + 1, xs) for xs in found)), (*steps, (t, v)))  #492 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Rows": lambda: Rows, "T": lambda: T, "Row": lambda: Row, "int": lambda: int})  #480 (line in Coconut source)


    h, steps = reduce(step, range(len(a) - 2), (a, ()))  #495 (line in Coconut source)
    return (by_q(steps, identity(len(a)), 1), h)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessenberg)  #477 (line in Coconut source)


def schur(a: Rows, vectors: bool=True) -> (_coconut.typing.Tuple[Rows, Rows]):  #499 (line in Coconut source)
    """
    u and s, where a is u s u*, and s is upper triangular, but for blocks of two rows on a real
    matrix's diagonal, for its complex eigenvalues. Without vectors, u is empty.
    """  #503 (line in Coconut source)
    p, h = hessenberg(a)  #504 (line in Coconut source)
    is_complex = any(((_coconut.isinstance)(x, complex) for xs in a for x in xs[:1]))  #505 (line in Coconut source)
    s, ut = _iterated(  #506 (line in Coconut source)
        h, transposed(p) if vectors else (), len(a) - 1, 0, 2 if is_complex else 3)  #507 (line in Coconut source)
    return (transposed(ut), s)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schur)  #499 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def _iterated(h: Rows, ut: Rows, hi: int, tries: int, size: int) -> (_coconut.typing.Tuple[Rows, Rows]):  #512 (line in Coconut source)
    """
    The QR algorithm on h's rows up to hi. ut is u's transpose. size is how many rows a
    reflection changes: two with one shift, for complex matrices, and three with two shifts, for
    real ones.
    """  #517 (line in Coconut source)
    def _coconut_mock_0(h, ut, hi, tries, size):  # type: (...) -> _coconut.typing.Any  #512 (line in Coconut source)
        return (h, ut, hi, tries, size,)  #512 (line in Coconut source)
    while True:  #512 (line in Coconut source)
        if hi <= 0:  #518 (line in Coconut source)
            return (h, ut)  #519 (line in Coconut source)
        lo = _start(h, hi)  #520 (line in Coconut source)
        cut = (  #521 (line in Coconut source)
            _replaced(h, lo, _replaced(h[lo], lo - 1, 0.0))  #522 (line in Coconut source)
            if lo and h[lo][lo - 1]  #523 (line in Coconut source)
            else h)  #524 (line in Coconut source)
        if lo == hi:  #526 (line in Coconut source)
            try:  #527 (line in Coconut source)
                _coconut_tre_check_0 = _iterated is _coconut_recursive_func_4  #527 (line in Coconut source)
            except _coconut.NameError:  #527 (line in Coconut source)
                _coconut_tre_check_0 = False  #527 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #527 (line in Coconut source)
                (h, ut, hi, tries, size,) = (cut, ut, hi - 1, 0, size,)  #527 (line in Coconut source)
                continue  #527 (line in Coconut source)
            else:  #527 (line in Coconut source)
                return _coconut_tail_call_of(_iterated)(cut, ut, hi - 1, 0, size)  #527 (line in Coconut source)

        if lo == hi - 1 and size == 3:  #528 (line in Coconut source)
            try:  #529 (line in Coconut source)
                _coconut_tre_check_0 = _iterated is _coconut_recursive_func_4  #529 (line in Coconut source)
            except _coconut.NameError:  #529 (line in Coconut source)
                _coconut_tre_check_0 = False  #529 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #529 (line in Coconut source)
                (h, ut, hi, tries, size,) = _coconut_mock_0(*_standardized(cut, ut, lo), hi - 2, 0, size)  #529 (line in Coconut source)
                continue  #529 (line in Coconut source)
            else:  #529 (line in Coconut source)
                return _coconut_tail_call_of(_iterated)(*_standardized(cut, ut, lo), hi - 2, 0, size)  #529 (line in Coconut source)

        if tries > 30 * max(10, len(h)):  #530 (line in Coconut source)
            raise ValueError("schur: the QR algorithm didn't converge")  #531 (line in Coconut source)
        s, qt = _sweep(cut, ut, lo, hi, _shifted(cut, lo, hi, tries, size), size)  #532 (line in Coconut source)
        try:  #533 (line in Coconut source)
            _coconut_tre_check_0 = _iterated is _coconut_recursive_func_4  #533 (line in Coconut source)
        except _coconut.NameError:  #533 (line in Coconut source)
            _coconut_tre_check_0 = False  #533 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #533 (line in Coconut source)
            (h, ut, hi, tries, size,) = (s, qt, hi, tries + 1, size,)  #533 (line in Coconut source)
            continue  #533 (line in Coconut source)
        else:  #533 (line in Coconut source)
            return _coconut_tail_call_of(_iterated)(s, qt, hi, tries + 1, size)  #533 (line in Coconut source)
        return None  #512 (line in Coconut source)


_coconut_recursive_func_4 = _iterated  #512 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterated)  #512 (line in Coconut source)


def _start(h: Rows, hi: int) -> int:  #536 (line in Coconut source)
    """The first row of the part that ends at hi, where the element before the diagonal is 0."""  #537 (line in Coconut source)
    return next((  #538 (line in Coconut source)
            k  #540 (line in Coconut source)
            for k in range(hi, 0, -1)  #541 (line in Coconut source)
            if abs(h[k][k - 1])  #542 (line in Coconut source)
            <= _EPS * ((abs(h[k - 1][k - 1]) + abs(h[k][k])) or norm(h[k - 1]))),  #543 (line in Coconut source)
        0)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #536 (line in Coconut source)


def _shifted(h: Rows, lo: int, hi: int, tries: int, size: int) -> Row:  #549 (line in Coconut source)
    """The first column of (h - shift), or of the product of two of those, as far as it's not 0."""  #550 (line in Coconut source)
    a, b = h[hi - 1][hi - 1:hi + 1]  #551 (line in Coconut source)
    c, d = h[hi][hi - 1:hi + 1]  #552 (line in Coconut source)
    stuck = tries % 10 == 9  # (then another shift gets it going again)  #553 (line in Coconut source)
    w = abs(c) + (abs(h[hi - 1][hi - 2]) if hi - 2 >= lo else 0.0)  #554 (line in Coconut source)
    x, y = h[lo][lo:lo + 2]  #555 (line in Coconut source)
    z = h[lo + 1][lo]  #556 (line in Coconut source)
    if size == 2:  #557 (line in Coconut source)
        middle = (a + d) / 2  #558 (line in Coconut source)
        root = (((a - d) / 2)**2 + b * c)**0.5  #559 (line in Coconut source)
        shift = (  #560 (line in Coconut source)
            d + w  #561 (line in Coconut source)
            if stuck  #562 (line in Coconut source)
            else min(middle + root, middle - root, key=lambda e: abs(e - d)))  #563 (line in Coconut source)
        return (x - shift, z)  #565 (line in Coconut source)
    trace = 1.5 * w if stuck else a + d  #566 (line in Coconut source)
    det = w * w if stuck else a * d - b * c  #567 (line in Coconut source)
    return (  #568 (line in Coconut source)
        x * x + y * z - trace * x + det,  #569 (line in Coconut source)
        z * (x + h[lo + 1][lo + 1] - trace),  #570 (line in Coconut source)
        z * h[lo + 2][lo + 1])  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #549 (line in Coconut source)


def _sweep(h: Rows, ut: Rows, lo: int, hi: int, first: Row, size: int) -> (_coconut.typing.Tuple[Rows, Rows]):  #575 (line in Coconut source)
    """One step of the QR algorithm, which chases a bulge from lo to hi."""  #576 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[Rows, Rows]), k: int) -> (_coconut.typing.Tuple[Rows, Rows]):  #578 (line in Coconut source)
        s, qt = state  #579 (line in Coconut source)
        end = min(k + size, hi + 1)  #580 (line in Coconut source)
        b, t, v = reflector(first if k == lo else [xs[k - 1] for xs in s[k:end]])  #581 (line in Coconut source)
        changed = reflect(t.conjugate(), v, [xs[k:] for xs in s[k:end]])  #582 (line in Coconut source)
        before = [  #583 (line in Coconut source)
            xs[:k] if k == lo else (*xs[:k - 1], b if i == 0 else 0.0)  #584 (line in Coconut source)
            for i, xs in enumerate(s[k:end])]  #585 (line in Coconut source)
        found = (*s[:k], *[(*xs, *ys) for xs, ys in zip(before, changed)], *s[end:])  #587 (line in Coconut source)
        touched = min(k + size + 1, hi + 1)  #588 (line in Coconut source)
        return (  #589 (line in Coconut source)
            (*[_reflect_row(t, v, k, xs) for xs in found[:touched]], *found[touched:]),  #590 (line in Coconut source)
            _reflect_u(t, v, k, qt))  #591 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Rows": lambda: Rows, "int": lambda: int})  #578 (line in Coconut source)


    return reduce(step, range(lo, hi), (h, ut))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sweep)  #575 (line in Coconut source)


def _reflect_u(t: T.Any, v: Row, k: int, ut: Rows) -> Rows:  #597 (line in Coconut source)
    """u's transpose, when u is multiplied by a reflection."""  #598 (line in Coconut source)
    return (  #599 (line in Coconut source)
        *ut[:k],  #600 (line in Coconut source)
        *reflect(t, [y.conjugate() for y in v], ut[k:k + len(v)]),  #601 (line in Coconut source)
        *ut[k + len(v):])  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reflect_u)  #597 (line in Coconut source)


def _rotated(cs: float, sn: float, a: Rows, k: int) -> Rows:  #606 (line in Coconut source)
    """a, whose rows k and k + 1 are turned."""  #607 (line in Coconut source)
    return (  #608 (line in Coconut source)
        *a[:k],  #609 (line in Coconut source)
        tuple([cs * x + sn * y for x, y in zip(a[k], a[k + 1])]),  #610 (line in Coconut source)
        tuple([cs * y - sn * x for x, y in zip(a[k], a[k + 1])]),  #611 (line in Coconut source)
        *a[k + 2:]  #612 (line in Coconut source)
        ) if a else a  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rotated)  #606 (line in Coconut source)


def _standardized(h: Rows, ut: Rows, k: int) -> (_coconut.typing.Tuple[Rows, Rows]):  #616 (line in Coconut source)
    """
    The block of rows k and k + 1 made upper triangular, if its eigenvalues are real, or else so
    that both elements of its diagonal are the same.
    """  #620 (line in Coconut source)
    (a, b), (c, d) = h[k][k:k + 2], h[k + 1][k:k + 2]  #621 (line in Coconut source)
    cs, sn, block = standard_block(a, b, c, d)  #622 (line in Coconut source)
    turned = transposed(_rotated(cs, sn, transposed(_rotated(cs, sn, h, k)), k))  #623 (line in Coconut source)
    found = (  #624 (line in Coconut source)
        *turned[:k], *[  #625 (line in Coconut source)
            (*turned[k + i][:k], *xs, *turned[k + i][k + 2:])  #627 (line in Coconut source)
            for i, xs in enumerate(block)],  #628 (line in Coconut source)
        *turned[k + 2:])  #630 (line in Coconut source)
    return (found, _rotated(cs, sn, ut, k))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_standardized)  #616 (line in Coconut source)


def standard_block(a: float, b: float, c: float, d: float) -> (_coconut.typing.Tuple[float, float, Rows]):  #635 (line in Coconut source)
    """LAPACK's dlanv2: a rotation (its cosine and sine), and what it makes of a block."""  #636 (line in Coconut source)
    sign = lambda x: _copysign(1.0, x)  #637 (line in Coconut source)
    if c == 0:  #638 (line in Coconut source)
        return (1.0, 0.0, ((a, b), (0.0, d)))  #639 (line in Coconut source)
    if b == 0:  #640 (line in Coconut source)
        return (0.0, 1.0, ((d, -c), (0.0, a)))  #641 (line in Coconut source)
    if a == d and sign(b) != sign(c):  #642 (line in Coconut source)
        return (1.0, 0.0, ((a, b), (c, d)))  #643 (line in Coconut source)
    diff = a - d  #644 (line in Coconut source)
    p = diff / 2  #645 (line in Coconut source)
    most = max(abs(b), abs(c))  #646 (line in Coconut source)
    least = min(abs(b), abs(c)) * sign(b) * sign(c)  #647 (line in Coconut source)
    size = max(abs(p), most)  #648 (line in Coconut source)
    z = p / size * p + most / size * least  #649 (line in Coconut source)
    if z >= 4 * _EPS:  #650 (line in Coconut source)
        root = p + _copysign(_sqrt(size) * _sqrt(z), p)  #651 (line in Coconut source)
        length = _hypot(c, root)  #652 (line in Coconut source)
        return (  #653 (line in Coconut source)
            root / length,  #654 (line in Coconut source)
            c / length,  #655 (line in Coconut source)
            ((d + root, b - c), (0.0, d - most / root * least)))  #656 (line in Coconut source)
    sigma = b + c  #658 (line in Coconut source)
    tau = _hypot(sigma, diff)  #659 (line in Coconut source)
    cs = _sqrt((1 + abs(sigma) / tau) / 2)  #660 (line in Coconut source)
    sn = -(p / (tau * cs)) * sign(sigma)  #661 (line in Coconut source)
    aa, bb = a * cs + b * sn, b * cs - a * sn  #662 (line in Coconut source)
    cc, dd = c * cs + d * sn, d * cs - c * sn  #663 (line in Coconut source)
    b1, c1 = bb * cs + dd * sn, cc * cs - aa * sn  #664 (line in Coconut source)
    middle = ((aa * cs + cc * sn) + (dd * cs - bb * sn)) / 2  #665 (line in Coconut source)
    if c1 == 0 or (b1 != 0 and sign(b1) != sign(c1)):  #666 (line in Coconut source)
        return (cs, sn, ((middle, b1), (c1, middle)))  #667 (line in Coconut source)
    if b1 == 0:  #668 (line in Coconut source)
        return (-sn, cs, ((middle, -c1), (0.0, middle)))  #669 (line in Coconut source)
    sab, sac = _sqrt(abs(b1)), _sqrt(abs(c1))  #670 (line in Coconut source)
    shift = _copysign(sab * sac, c1)  #671 (line in Coconut source)
    scale = 1 / _sqrt(abs(b1 + c1))  #672 (line in Coconut source)
    cs1, sn1 = sab * scale, sac * scale  #673 (line in Coconut source)
    return (  #674 (line in Coconut source)
        cs * cs1 - sn * sn1,  #675 (line in Coconut source)
        cs * sn1 + sn * cs1,  #676 (line in Coconut source)
        ((middle + shift, b1 - c1), (0.0, middle - shift)))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(standard_block)  #635 (line in Coconut source)


def eigenvalues_of(s: Rows) -> T.List[complex]:  #681 (line in Coconut source)
    """The eigenvalues of what schur gave."""  #682 (line in Coconut source)

    @_coconut_tco  #684 (line in Coconut source)
    def at(k: int) -> complex:  #684 (line in Coconut source)
        """The one at the kth row, which may be half of a pair."""  #685 (line in Coconut source)
        if (w := imaginary(k)):  #688 (line in Coconut source)
            return _coconut_tail_call_of(complex)(s[k][k], w)  #687 (line in Coconut source)
        if (_coconut.isinstance)(s[k][k], float):  #690 (line in Coconut source)
            return _coconut_tail_call_of(complex)(s[k][k], -imaginary(k - 1) if k else 0.0)  #689 (line in Coconut source)
        return _coconut_tail_call_of(complex)(s[k][k])  #690 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at, None, lambda: {"int": lambda: int, "complex": lambda: complex})  #684 (line in Coconut source)


    def imaginary(k: int) -> float:  #694 (line in Coconut source)
        """The imaginary part of the first of a pair at the kth row, or 0."""  #695 (line in Coconut source)
        return (  #696 (line in Coconut source)
            _sqrt(abs(s[k][k + 1])) * _sqrt(abs(s[k + 1][k]))  #697 (line in Coconut source)
            if k + 1 < len(s) and s[k + 1][k]  #698 (line in Coconut source)
            else 0.0)  #699 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(imaginary, None, lambda: {"int": lambda: int, "float": lambda: float})  #694 (line in Coconut source)


    return [at(k) for k in range(len(s))]  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigenvalues_of)  #681 (line in Coconut source)


def _triangular(u: Rows, s: Rows) -> (_coconut.typing.Tuple[Rows, Rows]):  #705 (line in Coconut source)
    """A real matrix's u and s, turned into complex ones where s is triangular."""  #706 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[Rows, Rows]), k: int) -> (_coconut.typing.Tuple[Rows, Rows]):  #708 (line in Coconut source)
        ut, t = state  #709 (line in Coconut source)
        (a, b), (c, _) = t[k][k:k + 2], t[k + 1][k:k + 2]  #710 (line in Coconut source)
        w = 1j * _sqrt(abs(b)) * _sqrt(abs(c))  #711 (line in Coconut source)
        length = _hypot(abs(b), abs(w))  #712 (line in Coconut source)
        x, y = b / length, w / length  #713 (line in Coconut source)
        # z is the unitary matrix ((x, -y*), (y, x*)), whose first column is an eigenvector
        rows = (  #715 (line in Coconut source)
            *t[:k],  #716 (line in Coconut source)
            tuple((x.conjugate() * p + y.conjugate() * q for p, q in zip(t[k], t[k + 1]))),  #717 (line in Coconut source)
            tuple((x * q - y * p for p, q in zip(t[k], t[k + 1]))),  #718 (line in Coconut source)
            *t[k + 2:])  #719 (line in Coconut source)
        columns = transposed(rows)  #721 (line in Coconut source)
        turned = transposed(mixed(columns, k, x, y))  #722 (line in Coconut source)
        return (  #723 (line in Coconut source)
            mixed(ut, k, x, y),  #724 (line in Coconut source)
            _replaced(  #725 (line in Coconut source)
                _replaced(turned, k, _replaced(turned[k], k, a + w)),  #726 (line in Coconut source)
                k + 1,  #727 (line in Coconut source)
                _replaced(_replaced(turned[k + 1], k, 0j), k + 1, a - w)))  #728 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Rows": lambda: Rows, "int": lambda: int})  #708 (line in Coconut source)


    def mixed(columns: Rows, k: int, x: complex, y: complex) -> Rows:  #732 (line in Coconut source)
        """Columns k and k + 1, by z."""  #733 (line in Coconut source)
        return (  #734 (line in Coconut source)
            *columns[:k],  #735 (line in Coconut source)
            tuple((x * p + y * q for p, q in zip(columns[k], columns[k + 1]))),  #736 (line in Coconut source)
            tuple(  #737 (line in Coconut source)
                (x.conjugate() * q - y.conjugate() * p  #738 (line in Coconut source)
                for p, q in zip(columns[k], columns[k + 1]))),  #739 (line in Coconut source)
            *columns[k + 2:])  #741 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixed, None, lambda: {"Rows": lambda: Rows, "int": lambda: int, "complex": lambda: complex})  #732 (line in Coconut source)


    pairs = [k for k in range(len(s) - 1) if s[k + 1][k]]  #744 (line in Coconut source)
    ut, t = reduce(  #745 (line in Coconut source)
        step,  #746 (line in Coconut source)
        pairs,  #747 (line in Coconut source)
        (transposed(u), tuple((tuple(_coconut.map(complex, xs)) for xs in s))))  #748 (line in Coconut source)
    return (transposed(ut), t)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_triangular)  #705 (line in Coconut source)


def eigen(a: Rows) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[complex], Rows]):  #753 (line in Coconut source)
    """
    The eigenvalues, and their vectors, each of whose lengths is 1, and whose greatest element
    is real, as the rows of a matrix.
    """  #757 (line in Coconut source)
    u, s = schur(a)  #758 (line in Coconut source)
    values = eigenvalues_of(s)  #759 (line in Coconut source)
    is_real = not any(((_coconut.isinstance)(x, complex) for xs in s for x in xs))  #760 (line in Coconut source)
    q, t = _triangular(u, s) if is_real else (u, s)  #761 (line in Coconut source)
    small = _EPS * max((norm(xs) for xs in t), default=0.0) or _EPS  #762 (line in Coconut source)

    def vector(k: int) -> Row:  #764 (line in Coconut source)
        def back(xs: Row, i: int) -> Row:  #765 (line in Coconut source)
            """One more element, from those after it."""  #766 (line in Coconut source)
            gap = t[i][i] - values[k]  #767 (line in Coconut source)
            total = sum(map((_coconut.operator.mul), t[i][i + 1:k + 1], xs))  #768 (line in Coconut source)
            return (-total / (gap if abs(gap) > small else small), *xs)  #769 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(back, None, lambda: {"Row": lambda: Row, "int": lambda: int})  #765 (line in Coconut source)


        xs = reduce(back, range(k - 1, -1, -1), (1.0,))  #771 (line in Coconut source)
        found = [sum(map((_coconut.operator.mul), ys, xs)) for ys in q]  #772 (line in Coconut source)
        greatest = max(found, key=abs)  #773 (line in Coconut source)
        f = greatest.conjugate() / abs(greatest) / norm(found)  #774 (line in Coconut source)
        return tuple(  #775 (line in Coconut source)
            (complex((x * f).real) if is_real and not values[k].imag else x * f  #776 (line in Coconut source)
            for x in found))  #777 (line in Coconut source)

    # (the second of a pair is the first's conjugate)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector, None, lambda: {"int": lambda: int, "Row": lambda: Row})  #764 (line in Coconut source)


    return (  #781 (line in Coconut source)
        values,  #782 (line in Coconut source)
        tuple(  #783 (line in Coconut source)
            (tuple((x.conjugate() for x in vector(k - 1)))  #784 (line in Coconut source)
            if is_real and values[k].imag < 0  #785 (line in Coconut source)
            else vector(k)  #786 (line in Coconut source)
            for k in range(len(a)))))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigen)  #753 (line in Coconut source)


def hermitian_eigen(a: Rows, vectors: bool=True) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[float], Rows]):  #792 (line in Coconut source)
    """
    A Hermitian matrix's eigenvalues, from the greatest to the least, and their vectors, as the
    rows of a matrix. Only its upper half is used.
    """  #796 (line in Coconut source)
    whole = tuple(  #797 (line in Coconut source)
        (tuple(  #798 (line in Coconut source)
            (xs[j] if j > i else xs[i].real if i == j else a[j][i].conjugate()  #799 (line in Coconut source)
            for j in range(len(a))))  #800 (line in Coconut source)
        for i, xs in enumerate(a)))  #802 (line in Coconut source)
    p, h = hessenberg(whole)  #804 (line in Coconut source)
    below = [h[i + 1][i] for i in range(len(a) - 1)]  #805 (line in Coconut source)
    phases = [*scan(lambda f, x: f * (x / abs(x) if x else 1.0), below, 1.0),]  #806 (line in Coconut source)
    columns = [tuple((f * x for x in xs)) for f, xs in zip(phases, transposed(p))]  #807 (line in Coconut source)
    values, found = _ql(  #808 (line in Coconut source)
        tuple((h[i][i].real for i in range(len(a)))),  #809 (line in Coconut source)
        (*map(abs, below), 0.0),  #810 (line in Coconut source)
        tuple(columns) if vectors else ((),) * len(a),  #811 (line in Coconut source)
        0,  #812 (line in Coconut source)
        0)  #813 (line in Coconut source)
    order = sorted(range(len(a)), key=lambda i: -values[i])  #815 (line in Coconut source)
    return ([values[i] for i in order], tuple((found[i] for i in order)))  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hermitian_eigen)  #792 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def _ql(d: Row, e: Row, z: Rows, l: int, tries: int) -> (_coconut.typing.Tuple[Row, Rows]):  #819 (line in Coconut source)
    """
    The QL algorithm, on a tridiagonal matrix whose diagonal is d and whose other elements are e.
    z has the vectors found so far, as rows.
    """  #823 (line in Coconut source)
    while True:  #819 (line in Coconut source)
        if l >= len(d):  #824 (line in Coconut source)
            return (d, z)  #825 (line in Coconut source)
        m = next(  #826 (line in Coconut source)
            (i  #827 (line in Coconut source)
            for i in range(l, len(d))  #828 (line in Coconut source)
            if i == len(d) - 1 or abs(e[i]) <= _EPS * (abs(d[i]) + abs(d[i + 1]))))  #829 (line in Coconut source)
        if m == l:  #831 (line in Coconut source)
            try:  #832 (line in Coconut source)
                _coconut_tre_check_0 = _ql is _coconut_recursive_func_5  #832 (line in Coconut source)
            except _coconut.NameError:  #832 (line in Coconut source)
                _coconut_tre_check_0 = False  #832 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #832 (line in Coconut source)
                (d, e, z, l, tries,) = (d, e, z, l + 1, 0,)  #832 (line in Coconut source)
                continue  #832 (line in Coconut source)
            else:  #832 (line in Coconut source)
                return _coconut_tail_call_of(_ql)(d, e, z, l + 1, 0)  #832 (line in Coconut source)

        if tries > 300:  #833 (line in Coconut source)
            raise ValueError("eigSH: the QL algorithm didn't converge")  #834 (line in Coconut source)

        def step(state: T.Any, i: int) -> T.Any:  #836 (line in Coconut source)
            s, c, p, g, xs, ds, es, zs = state  #837 (line in Coconut source)
            f, b = s * e[i], c * e[i]  #838 (line in Coconut source)
            r = _hypot(f, g)  #839 (line in Coconut source)
            s1, c1 = (f / r, g / r) if r else (0.0, 1.0)  #840 (line in Coconut source)
            g1 = d[i + 1] - p  #841 (line in Coconut source)
            r1 = (d[i] - g1) * s1 + 2 * c1 * b  #842 (line in Coconut source)
            return (  #843 (line in Coconut source)
                s1,  #844 (line in Coconut source)
                c1,  #845 (line in Coconut source)
                s1 * r1,  #846 (line in Coconut source)
                c1 * r1 - b,  #847 (line in Coconut source)
                tuple([c1 * y - s1 * x for x, y in zip(xs, z[i])]),  #848 (line in Coconut source)
                (g1 + s1 * r1, *ds),  #849 (line in Coconut source)
                (r, *es),  #850 (line in Coconut source)
                (tuple([s1 * y + c1 * x for x, y in zip(xs, z[i])]), *zs))  #851 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "int": lambda: int})  #836 (line in Coconut source)


        ratio = (d[l + 1] - d[l]) / (2 * e[l])  #854 (line in Coconut source)
        shift = d[m] - d[l] + e[l] / (ratio + _copysign(_hypot(ratio, 1.0), ratio))  #855 (line in Coconut source)
        _, _, p, g, xs, ds, es, zs = reduce(  #856 (line in Coconut source)
            step, range(m - 1, l - 1, -1), (1.0, 1.0, 0.0, shift, z[m], (), (), ()))  #857 (line in Coconut source)
        return _coconut_tail_call_of(_ql)(  #859 (line in Coconut source)
            (*d[:l], d[l] - p, *ds, *d[m + 1:]),  #860 (line in Coconut source)
            (*e[:l], g, *es[:-1], 0.0, *e[m + 1:]),  #861 (line in Coconut source)
            (*z[:l], xs, *zs, *z[m + 1:]),  #862 (line in Coconut source)
            l,  #863 (line in Coconut source)
            tries + 1)  #864 (line in Coconut source)
        return None  #819 (line in Coconut source)





_coconut_recursive_func_5 = _ql  #819 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ql)  #819 (line in Coconut source)


# Singular values:
def svd(a: Rows, vectors: bool=True) -> (_coconut.typing.Tuple[Rows, _coconut.typing.Sequence[float], Rows]):  #871 (line in Coconut source)
    """
    The singular values, from the greatest to the least, and their left and right vectors, as the
    rows of two matrices, for a matrix that has at least as many rows as columns.
    """  #875 (line in Coconut source)
    n = len(a[0])  #876 (line in Coconut source)
    size = max((abs(x) for xs in a for x in xs), default=0.0) or 1.0  #877 (line in Coconut source)
    r, steps = qr([[x / size for x in xs] for xs in a])  #878 (line in Coconut source)
    # r* j is made into a matrix whose columns are orthogonal; then those are the right vectors,
    # and q j has the left ones
    conjugates = [tuple((x.conjugate() for x in xs)) for xs in full_r(r, n, n)]  #881 (line in Coconut source)
    left = (  #882 (line in Coconut source)
        transposed(by_q(steps, identity(len(a), n))) if vectors else ((),) * n)  #883 (line in Coconut source)
    found = _orthogonal([*zip(conjugates, left),], 0)  #885 (line in Coconut source)
    values = [norm(xs) for xs, _ in found]  #886 (line in Coconut source)
    rights = [  #887 (line in Coconut source)
        tuple((x / v for x in xs)) for (xs, _), v in zip(found, values) if v > 1e-200]  #888 (line in Coconut source)
    return (  #890 (line in Coconut source)
        tuple((ys for _, ys in found)),  #891 (line in Coconut source)
        [v * size for v in values],  #892 (line in Coconut source)
        completed(rights, n) if vectors else ())  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svd)  #871 (line in Coconut source)


@_coconut_tco  #897 (line in Coconut source)
def _orthogonal(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[Row, Row])], tries: int) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Row, Row])]:  #897 (line in Coconut source)
    """
    Jacobi's rotations of every two columns, until all of them are orthogonal. What's done to a
    column is also done to the one it's paired with.
    """  #901 (line in Coconut source)
    ordered = sorted(pairs, key=lambda pair: -norm(pair[0]))  #902 (line in Coconut source)
    n = len(ordered)  #903 (line in Coconut source)
    if TYPE_CHECKING:  #904 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(_turned(done, xss, i, j)) for [done, xss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [i, j] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #905 (line in Coconut source)
    else:  #904 (line in Coconut source)
        @_coconut_tco  #904 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #904 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #904 (line in Coconut source)
            if TYPE_CHECKING:  #904 (line in Coconut source)
                _coconut_match_set_name_done = _coconut.unmatched  #904 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut.unmatched  #904 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #904 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #904 (line in Coconut source)
                done = _coconut.unmatched  #905 (line in Coconut source)
                xss = _coconut.unmatched  #905 (line in Coconut source)
                i = _coconut.unmatched  #905 (line in Coconut source)
                j = _coconut.unmatched  #905 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #904 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #904 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #904 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((done, xss), (i, j))', _coconut_match_args, _coconut_match_kwargs)  #904 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #904 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #904 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #904 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((done, xss), (i, j))', _coconut_match_args, _coconut_match_kwargs)  #904 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #904 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((done, xss), (i, j))', _coconut_match_args, _coconut_match_kwargs)  #904 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_temp_0[0]  #904 (line in Coconut source)
            _coconut_match_set_name_xss = _coconut_match_temp_0[1]  #904 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_1[0]  #904 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_1[1]  #904 (line in Coconut source)
            if _coconut_match_kwargs:  #904 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((done, xss), (i, j))', _coconut_match_args, _coconut_match_kwargs)  #904 (line in Coconut source)
            done = _coconut_match_set_name_done  #904 (line in Coconut source)
            xss = _coconut_match_set_name_xss  #904 (line in Coconut source)
            i = _coconut_match_set_name_i  #904 (line in Coconut source)
            j = _coconut_match_set_name_j  #904 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #904 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((done, xss), (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #904 (line in Coconut source)
            return _coconut_tail_call_of(_turned)(done, xss, i, j)  #905 (line in Coconut source)

    turned, found = reduce(  #904 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(_turned(done, xss, i, j)) for [done, xss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [i, j] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #905 (line in Coconut source)
        [(i, j) for i in range(n) for j in range(i + 1, n)],  #906 (line in Coconut source)
        (True, tuple(ordered)))  #907 (line in Coconut source)
    if turned or tries > 60:  #909 (line in Coconut source)
        return found  #909 (line in Coconut source)
    return _coconut_tail_call_of(_orthogonal)(found, tries + 1)  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_orthogonal)  #897 (line in Coconut source)


def _turned(done: bool, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[Row, Row])], i: int, j: int) -> (_coconut.typing.Tuple[bool, _coconut.typing.Sequence[(_coconut.typing.Tuple[Row, Row])]]):  #912 (line in Coconut source)
    """One rotation, if the columns i and j aren't orthogonal yet."""  #913 (line in Coconut source)
    (xs, us), (ys, vs) = pairs[i], pairs[j]  #914 (line in Coconut source)
    conjugates = [x.conjugate() for x in xs]  #915 (line in Coconut source)
    a = sum(map((_coconut.operator.mul), conjugates, xs)).real  #916 (line in Coconut source)
    b = sum((y.real * y.real + y.imag * y.imag for y in ys))  #917 (line in Coconut source)
    g = sum(map((_coconut.operator.mul), conjugates, ys))  #918 (line in Coconut source)
    size = abs(g)  #919 (line in Coconut source)
    if not size or size <= _EPS * _sqrt(a) * _sqrt(b):  #920 (line in Coconut source)
        return (done, pairs)  #921 (line in Coconut source)
    ratio = (b - a) / (2 * size)  #922 (line in Coconut source)
    t = _copysign(1.0, ratio) / (abs(ratio) + _hypot(1.0, ratio))  #923 (line in Coconut source)
    c = 1 / _hypot(1.0, t)  #924 (line in Coconut source)
    s = c * t  #925 (line in Coconut source)
    f = g.conjugate() / size  #926 (line in Coconut source)
    turn = lambda p, q: (  #927 (line in Coconut source)
        tuple([c * x - s * f * y for x, y in zip(p, q)]),  #928 (line in Coconut source)
        tuple([s * x + c * f * y for x, y in zip(p, q)]))  #929 (line in Coconut source)
    (x1, y1), (u1, v1) = turn(xs, ys), turn(us, vs)  #931 (line in Coconut source)
    return (False, _replaced(_replaced(pairs, i, (x1, u1)), j, (y1, v1)))  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned)  #912 (line in Coconut source)


@_coconut_tco  #935 (line in Coconut source)
def completed(found: Rows, n: int) -> Rows:  #935 (line in Coconut source)
    """Orthonormal vectors with n elements, and as many more as make n of them."""  #936 (line in Coconut source)
    _coconut_where_steps_0 = qr(transposed(found))[1] if found else ()  #944 (line in Coconut source)


    if len(found) == n:  #939 (line in Coconut source)
        return tuple(found)  #938 (line in Coconut source)
    if not found:  #941 (line in Coconut source)
        return _coconut_tail_call_of(identity)(n)  #941 (line in Coconut source)
    return (*found, *transposed(by_q(_coconut_where_steps_0, identity(n)))[len(found):])  #942 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(completed)  #935 (line in Coconut source)


__all__ = [  #947 (line in Coconut source)
    "adjoint",  #948 (line in Coconut source)
    "backward",  #949 (line in Coconut source)
    "by_q",  #950 (line in Coconut source)
    "by_q_adjoint",  #951 (line in Coconut source)
    "cholesky",  #952 (line in Coconut source)
    "completed",  #953 (line in Coconut source)
    "eigen",  #954 (line in Coconut source)
    "eigenvalues_of",  #955 (line in Coconut source)
    "forward",  #956 (line in Coconut source)
    "full_r",  #957 (line in Coconut source)
    "hermitian_eigen",  #958 (line in Coconut source)
    "hessenberg",  #959 (line in Coconut source)
    "identity",  #960 (line in Coconut source)
    "is_singular",  #961 (line in Coconut source)
    "ldl",  #962 (line in Coconut source)
    "ldl_solve",  #963 (line in Coconut source)
    "least_squares",  #964 (line in Coconut source)
    "lu",  #965 (line in Coconut source)
    "lu_solve",  #966 (line in Coconut source)
    "norm",  #967 (line in Coconut source)
    "packed_qr",  #968 (line in Coconut source)
    "permuted",  #969 (line in Coconut source)
    "product",  #970 (line in Coconut source)
    "qr",  #971 (line in Coconut source)
    "reflect",  #972 (line in Coconut source)
    "reflector",  #973 (line in Coconut source)
    "Row",  #974 (line in Coconut source)
    "Rows",  #975 (line in Coconut source)
    "schur",  #976 (line in Coconut source)
    "standard_block",  #977 (line in Coconut source)
    "svd",  #978 (line in Coconut source)
    "transposed",  #979 (line in Coconut source)
    "tridiagonal_solve",  #980 (line in Coconut source)
    "unpacked_steps"]  #981 (line in Coconut source)
