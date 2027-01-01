#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b873cf6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_linear_algebra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.LinearAlgebra, mostly with the tests of hmatrix-tests, whose tolerances these have too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import math  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.Data.Array import listArray  #14 (line in Coconut source)
from prelude.Data.Mod import Mod  #15 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Numeric.LinearAlgebra")  # NOQA (all of it is tested)  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import *  # NOQA (all of it is tested)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import _coconut_op_U3e_U3c  #17 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import _coconut_op_U7c_U7c_U7c  #17 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import _coconut_op_U3d_U3d_U3d  #17 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import _coconut_op_U3c_U5c_U3e  #18 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import _coconut_op_U3c_U2e_U3e  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)
from prelude.Text.Read import readMaybe  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def distance(a: T.Any, b: T.Any) -> float:  #23 (line in Coconut source)
    """The greatest difference between two matrices, or vectors, which have to be as large."""  #24 (line in Coconut source)
    if size(a) == size(b):  #27 (line in Coconut source)
        return _coconut_tail_call_of(max)((abs(x - y) for x, y in zip(elements(a), elements(b))), default=0.0)  #26 (line in Coconut source)
    return _coconut_tail_call_of(float)("inf")  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance)  #23 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def elements(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #32 (line in Coconut source)
    if (isinstance)(x, Matrix):  #33 (line in Coconut source)
        return _coconut_tail_call_of(flatten_)(x)  #33 (line in Coconut source)
    return x  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #32 (line in Coconut source)


def near(a: T.Any, b: T.Any, digits: int=10) -> bool:  #36 (line in Coconut source)
    """hmatrix-tests' |~|, or :~digits~:."""  #37 (line in Coconut source)
    return distance(a, b) <= 10.0**-digits * max([1.0, *map(abs, elements(a))])  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(near)  #36 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def is_unitary(m: Matrix[T.Any]) -> bool:  #41 (line in Coconut source)
    return _coconut_tail_call_of(near)(tr(m) @ m, ident_(cols(m)))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_unitary)  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def is_upper(m: Matrix[T.Any], below: int=0) -> bool:  #44 (line in Coconut source)
    """Whether the elements that are more than `below` under the diagonal are zero."""  #45 (line in Coconut source)
    return _coconut_tail_call_of(near)(  #46 (line in Coconut source)
        fromLists([  #47 (line in Coconut source)
            [x if j < i - below else 0.0 for j, x in enumerate(xs)]  #48 (line in Coconut source)
            for i, xs in enumerate(toLists(m))]),  #49 (line in Coconut source)
        m * 0.0)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_upper)  #44 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def some(seed: int, r: int, c: int, kind: str) -> Matrix[T.Any]:  #55 (line in Coconut source)
    """A matrix of random numbers."""  #56 (line in Coconut source)
    a = reshape(c, randomVector(seed, Gaussian(), r * c))  #57 (line in Coconut source)
    b = reshape(c, randomVector(seed + 1000, Gaussian(), r * c))  #58 (line in Coconut source)
    if kind == "complex":  #59 (line in Coconut source)
        return _coconut_tail_call_of(toComplex)((a, b))  #59 (line in Coconut source)
    return a  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #55 (line in Coconut source)


KINDS = ["real", "complex"]  #62 (line in Coconut source)
SQUARES = [  #63 (line in Coconut source)
    (seed, n, kind)  #64 (line in Coconut source)
    for kind in KINDS  #65 (line in Coconut source)
    for seed, n in [(1, 1), (2, 2), (3, 3), (4, 4), (5, 7)]]  #66 (line in Coconut source)
SIZES = [  #68 (line in Coconut source)
    (seed, r, c, kind)  #69 (line in Coconut source)
    for kind in KINDS  #70 (line in Coconut source)
    for seed, (r, c) in enumerate(  #71 (line in Coconut source)
        [(1, 1), (1, 3), (3, 1), (3, 3), (5, 3), (3, 5), (6, 6)])]  #72 (line in Coconut source)

A = ((_coconut_op_U3e_U3c)(3, 3))([1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 2.0, 8.0, 4.0])  #76 (line in Coconut source)
AC = ((_coconut_op_U3e_U3c)(2, 3))([1, 2, 3, 4, 5, 6j])  #77 (line in Coconut source)


# Matrices and their parts:


def test_documentation():  #83 (line in Coconut source)
    a = ((_coconut_op_U3e_U3c)(3, 3))([2, 1, 0, 1, 3, 1, 0, 1, 4])  #84 (line in Coconut source)
    b = vector([1, 2, 3])  #85 (line in Coconut source)
    assert norm_2(a @ ((_coconut_op_U3c_U5c_U3e)(a, b)) - b) < 1e-12  #86 (line in Coconut source)
    values, vectors = eigSH(sym(a))  #87 (line in Coconut source)
    assert near(a @ vectors, vectors @ diag(values))  #88 (line in Coconut source)
    assert 5 + 2 * ident_(3) == ((_coconut_op_U3e_U3c)(3, 3))([7, 5, 5, 5, 7, 5, 5, 5, 7])  #89 (line in Coconut source)
    assert ((_coconut_op_U3e_U3c)(4, 3))(range(1, 13)) + row([10, 20, 30]) == ((_coconut_op_U3e_U3c)(4, 3))(  #90 (line in Coconut source)
        [11, 22, 33, 14, 25, 36, 17, 28, 39, 20, 31, 42])  #91 (line in Coconut source)
    assert vector([1, 2, 3]) * vector([3, 0, -2]) == vector([3, 0, -6])  #93 (line in Coconut source)
    assert matrix(3, range(1, 10)) * ident_(3) == diag(vector([1, 5, 9]))  #94 (line in Coconut source)



def test_products():  #97 (line in Coconut source)
    a = matrix(3, range(1, 7))  #98 (line in Coconut source)
    v = vector([10, 20, 30])  #99 (line in Coconut source)
    assert a @ v == (app)(a, v) == mXv(a, v) == vector([140, 320])  #100 (line in Coconut source)
    assert vector([1, 2]) @ a == vXm(vector([1, 2]), a) == vector([9, 12, 15])  #101 (line in Coconut source)
    assert a @ tr(a) == (mXm)(a, tr(a)) == ((_coconut_op_U3e_U3c)(2, 2))([14, 32, 32, 77])  #102 (line in Coconut source)
    assert v @ v == (_coconut_op_U3c_U2e_U3e)(v, v) == (dot)(v, v) == udot(v, v) == 1400  #103 (line in Coconut source)
    assert (_coconut_op_U3c_U2e_U3e)(fromList([1, 1j]), fromList([1, 1j])) == 2  #104 (line in Coconut source)
    assert udot(fromList([1, 1j]), fromList([1, 1j])) == 0  #105 (line in Coconut source)
    assert outer(vector([1, 2, 3]), vector([5, 2, 3])) == ((_coconut_op_U3e_U3c)(3, 3))(  #106 (line in Coconut source)
        [5, 2, 3, 10, 4, 6, 15, 6, 9])  #107 (line in Coconut source)
    assert kronecker(matrix(2, [1, 2, 3, 4]), matrix(1, [0, 1])) == ((_coconut_op_U3e_U3c)(4, 2))(  #109 (line in Coconut source)
        [0, 0, 1, 2, 0, 0, 3, 4])  #110 (line in Coconut source)
    assert cross(vector([1, 0, 0]), vector([0, 1, 0])) == vector([0, 0, 1])  #112 (line in Coconut source)
    assert "2><3" in str(raised(lambda: a @ a))  #113 (line in Coconut source)



def test_slices():  #116 (line in Coconut source)
    m = matrix(4, range(20))  #117 (line in Coconut source)
    assert m[1:3, ::2] == m[Range(1, 1, 2), Range(0, 2, 3)] == ((_coconut_op_U3e_U3c)(2, 2))([4, 6, 8, 10])  #118 (line in Coconut source)
    assert m[All(), Pos([3, 0])] == m[:, [3, 0]] == extractColumns([3, 0], m)  #119 (line in Coconut source)
    assert m[Take(2), TakeLast(1)] == col([3, 7])  #120 (line in Coconut source)
    assert m[Drop(3), DropLast(2)] == ((_coconut_op_U3e_U3c)(2, 2))([12, 13, 16, 17])  #121 (line in Coconut source)
    assert m[PosCyc([-1, 5]), All()] == m[[4, 0]]  #122 (line in Coconut source)
    assert m[1, 2] == 6 and m[1] == vector([4, 5, 6, 7]) and m[-1, -1] == 19  #123 (line in Coconut source)
    assert subMatrix((2, 1), (2, 3), m) == takeRows(2, dropRows(2, dropColumns(1, m)))  #124 (line in Coconut source)
    assert flipud(fliprl(m)) == matrix(4, reversed(range(20)))  #125 (line in Coconut source)
    assert atIndex(m, (4, 3)) == 19 and atIndex(vector([5, 6]), 1) == 6  #126 (line in Coconut source)
    assert (isinstance)(raised(lambda: m[5]), IndexError)  #127 (line in Coconut source)
    assert raised(lambda: m[All(), Pos([4,])]) is not None  #128 (line in Coconut source)



def test_blocks():  #131 (line in Coconut source)
    a, b = ident_(2), konst(7, (2, 3))  #132 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7c)(a, b)) == fromLists([[1, 0, 7, 7, 7], [0, 1, 7, 7, 7]])  #133 (line in Coconut source)
    assert ((_coconut_op_U3d_U3d_U3d)(a, a * 2)) == fromLists([[1, 0], [0, 1], [2, 0], [0, 2]])  #134 (line in Coconut source)
    assert fromBlocks([[ident_(2), 7], [0, ident_(1)]]) == fromLists(  #135 (line in Coconut source)
        [[1, 0, 7], [0, 1, 7], [0, 0, 1]])  #136 (line in Coconut source)
    assert diagBlock([a, konst(2, (1, 2))]) == fromLists(  #138 (line in Coconut source)
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 2, 2]])  #139 (line in Coconut source)
    assert repmat(row([1, 2]), 2, 2) == fromLists([[1, 2, 1, 2],] * 2)  #141 (line in Coconut source)
    m = matrix(5, range(20))  #142 (line in Coconut source)
    assert fromBlocks(toBlocks([1, 3], [2, 3], m)) == m  #143 (line in Coconut source)
    assert [[size(x) for x in xs] for xs in toBlocksEvery(3, 2, m)] == [  #144 (line in Coconut source)
        [(3, 2), (3, 2), (3, 1)], [(1, 2), (1, 2), (1, 1)]]  #145 (line in Coconut source)
    assert vjoin([vector([1,]), vector([2, 3])]) == vector([1, 2, 3])  #147 (line in Coconut source)
    assert takesV([1, 2], vector([1, 2, 3])) == [vector([1,]), vector([2, 3])]  #148 (line in Coconut source)



def test_conform():  #151 (line in Coconut source)
    assert 1 + row([1, 2, 3]) + col([10, 20, 30, 40]) + ((_coconut_op_U3e_U3c)(4, 3))(range(1, 13)) == (  #152 (line in Coconut source)
        ((_coconut_op_U3e_U3c)(4, 3))([13, 15, 17, 26, 28, 30, 39, 41, 43, 52, 54, 56]))  #153 (line in Coconut source)
    assert "nonconformable" in str(raised(lambda: ident_(2) + ident_(3)))  #155 (line in Coconut source)



def test_arithmetic():  #158 (line in Coconut source)
    """hmatrix-tests' arith1, arith2, and arith3."""  #159 (line in Coconut source)
    v = vector(range(1, 11))  #160 (line in Coconut source)
    assert near(  #161 (line in Coconut source)
        scale(5, v**2 - 3 * v + 2) / 2 + 7,  #162 (line in Coconut source)
        vector([7, 7, 12, 22, 37, 57, 82, 112, 147, 187]))  #163 (line in Coconut source)
    w = fromList([-3, 0, 1j, 2 + 1j])  #165 (line in Coconut source)
    assert near(sum([w, w, w]), w * 3)  #166 (line in Coconut source)
    assert add(w, w) == w * 2  #167 (line in Coconut source)
    from prelude import cos  #168 (line in Coconut source)
    from prelude import sin  #168 (line in Coconut source)

    x = vector([1.0, 2.0, 3.0])  #170 (line in Coconut source)
    assert near(sin(x)**2 + cos(x)**2, konst(1.0, 3))  #171 (line in Coconut source)
    assert near(-x + abs(-x), konst(0.0, 3))  #172 (line in Coconut source)



def test_finding():  #175 (line in Coconut source)
    assert find((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ident_(3)) == [(0, 0), (1, 1), (2, 2)]  #176 (line in Coconut source)
    found = zip(find((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), ident_(5)), range(10, 15))  #177 (line in Coconut source)
    assert assoc((6, 6), 7, found) == diagRect(7, vector(range(10, 15)), 6, 6)  #178 (line in Coconut source)
    v = vector(range(-7, 8))  #179 (line in Coconut source)
    assert step(v) * v == cond(v, 0, 0, 0, v)  #180 (line in Coconut source)
    x = ident_(3)  #181 (line in Coconut source)
    assert accum(x, (_coconut.operator.add), [((1, 2), 7), ((2, 2), 3)]) == ((_coconut_op_U3e_U3c)(3, 3))(  #182 (line in Coconut source)
        [1, 0, 0, 0, 1, 7, 0, 0, 4])  #183 (line in Coconut source)
    assert maxElement(A) == A[maxIndex(A)] == 8 and minElement(A) == A[minIndex(A)] == 1  #185 (line in Coconut source)
    assert sortVector(vector([3, 1, 2])) == vector([1, 2, 3])  #186 (line in Coconut source)
    assert sortIndex(vector([30, 10, 20])) == vector([1, 2, 0])  #187 (line in Coconut source)
    assert (sumElements(A), prodElements(vector([1, 2, 3]))) == (36, 6)  #188 (line in Coconut source)



def test_building():  #191 (line in Coconut source)
    assert build((3, 3), lambda i, j: (i + 1)**2 + j) == fromLists(  #192 (line in Coconut source)
        [[1, 2, 3], [4, 5, 6], [9, 10, 11]])  #193 (line in Coconut source)
    assert build(3, (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ()))) == vector([0, 1, 4])  #195 (line in Coconut source)
    assert linspace(5, (-3, 7)) == vector([-3, -0.5, 2, 4.5, 7])  #196 (line in Coconut source)
    assert diagl([1, 2]) == diag(vector([1, 2])) and takeDiag(diagl([1, 2])) == vector(  #197 (line in Coconut source)
        [1, 2])  #198 (line in Coconut source)
    assert asRow(vector([1, 2])) == row([1, 2]) and asColumn(vector([1, 2])) == col(  #200 (line in Coconut source)
        [1, 2])  #201 (line in Coconut source)
    assert scalar(3) + vector([1, 2]) == vector([4, 5])  #203 (line in Coconut source)
    assert (range_(3), idxs([2, 0])) == (vector([0, 1, 2]), vector([2, 0]))  #204 (line in Coconut source)
    m = matrix(3, range(9))  #205 (line in Coconut source)
    assert remap(asColumn(range_(3)), asRow(range_(3)), m) == m  #206 (line in Coconut source)
    assert remap(asRow(idxs([2, 0, 1])), asRow(range_(3)), m) == row([6, 1, 5])  #207 (line in Coconut source)



def test_conversions():  #210 (line in Coconut source)
    assert near(roundVector(vector([1.4, 1.6])), vector([1, 2]))  #211 (line in Coconut source)
    assert fromComplex(toComplex((vector([1, 2]), vector([3, 4])))) == (  #212 (line in Coconut source)
        vector([1, 2]), vector([3, 4]))  #213 (line in Coconut source)
    assert tr(AC) == conj(tr_(AC)) and tr(AC)[2, 1] == -6j  #215 (line in Coconut source)
    assert cmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), AC) == AC * 2 == complex_(AC) + AC  #216 (line in Coconut source)
    assert cmod(3, vector([-1, 4, 7])) == vector([2, 1, 1])  #217 (line in Coconut source)
    assert near(arctan2(vector([1.0,]), vector([1.0,])), vector([math.pi / 4,]))  #218 (line in Coconut source)



def test_show_and_read():  #221 (line in Coconut source)
    for_ = [A, AC, ident_(1), tr_((asRow)(vector([1, 2]).__mul__(1))), vector([1.5, -2])]  #222 (line in Coconut source)
    assert [readMaybe(show(x), type(x)) for x in for_] == [Just(x) for x in for_]  #223 (line in Coconut source)
    assert show(((_coconut_op_U3e_U3c)(2, 2))([1.0, 2, 3, 4.5])) == "(2><2)\n [ 1.0, 2.0\n , 3.0, 4.5 ]"  #224 (line in Coconut source)


# Linear systems:



@pytest.mark.parametrize("seed, n, kind", SQUARES)  #230 (line in Coconut source)
@_coconut_lazy_annotated  #231 (line in Coconut source)
def test_solving(seed: int, n: int, kind: str):  #231 (line in Coconut source)
    a, b = some(seed, n, n, kind), some(seed + 1, n, 2, kind)  #232 (line in Coconut source)
    h = a @ tr(a) + ident_(n)  #233 (line in Coconut source)
    lower = cond(build((n, n), lambda i, j: i - j), 0, 0, a, a) if kind == "real" else a  #234 (line in Coconut source)
    x = linearSolve(a, b)  #235 (line in Coconut source)
    assert (isinstance)(x, Just) and near(a @ x[0], b, 9)  #236 (line in Coconut source)
    assert near(a @ luSolve(luPacked(a), b), b, 9)  #237 (line in Coconut source)
    assert near(a @ inv(a), ident_(n), 9) and near(pinv(a), inv(a), 8)  #238 (line in Coconut source)
    assert near(h @ cholSolve(chol(trustSym(h)), b), b)  #239 (line in Coconut source)
    both = a + tr(a)  #240 (line in Coconut source)
    assert near(both @ ldlSolve(ldlPacked(sym(a) * 2), b), b, 8)  #241 (line in Coconut source)
    assert near(a @ linearSolveLS(a, b), b, 9) and near(a @ linearSolveSVD(a, b), b, 9)  #242 (line in Coconut source)
    assert near(  #243 (line in Coconut source)
        triSolve(Lower(), lower, b),  #244 (line in Coconut source)
        (flipud)(triSolve(Upper(), flipud(fliprl(lower)), flipud(b))), 8)  #245 (line in Coconut source)
    l, u, p, s = lu(a)  #248 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        near(p @ l @ u, a) and abs(det(p) - s) < 1e-9 and is_upper(u) and is_upper(tr(l)))  #250 (line in Coconut source)
    found, (lda, sign) = invlndet(a)  #252 (line in Coconut source)
    assert near(found, inv(a), 9) and abs(sign * math.exp(lda) - det(a)) < 1e-9 * max(  #253 (line in Coconut source)
        1, abs(det(a)))  #254 (line in Coconut source)



@pytest.mark.parametrize("seed, r, c, kind", SIZES)  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
def test_least_squares(seed: int, r: int, c: int, kind: str):  #259 (line in Coconut source)
    a, b = some(seed, r, c, kind), some(seed + 1, r, 2, kind)  #260 (line in Coconut source)
    x = linearSolveLS(a, b)  #261 (line in Coconut source)
    # (the residual is orthogonal to what a can give, and x has nothing that a makes zero)
    assert near(tr(a) @ (a @ x - b), konst(0.0, (c, 2)))  #263 (line in Coconut source)
    assert near(x, linearSolveSVD(a, b), 9) and near(x, pinv(a) @ b, 9)  #264 (line in Coconut source)
    assert near(a @ pinv(a) @ a, a) and near(tr(a @ pinv(a)), a @ pinv(a))  #265 (line in Coconut source)



def test_singular():  #268 (line in Coconut source)
    a = matrix(2, [1, 2, 2, 4])  #269 (line in Coconut source)
    assert linearSolve(a, ident_(2)) == Nothing()  #270 (line in Coconut source)
    assert "singular" in str(raised(lambda: inv(a)))  #271 (line in Coconut source)
    assert "nonsquare" in str(raised(lambda: det(row([1, 2]))))  #272 (line in Coconut source)
    assert (rank(a), det(a), rcond(ident_(3))) == (1, 0, 1)  #273 (line in Coconut source)
    assert near(a @ ((_coconut_op_U3c_U5c_U3e)(a, vector([1, 2]))), vector([1, 2]))  #274 (line in Coconut source)



def test_ldl_pivots():  #277 (line in Coconut source)
    """Zeros on the diagonal need blocks of two rows."""  #278 (line in Coconut source)
    a = fromLists([[0, 1, 2, 0], [1, 0, 3, 1], [2, 3, 0, 5], [0, 1, 5, 0]]) * 1.0  #279 (line in Coconut source)
    b = matrix(1, [1, 2, 3, 4])  #280 (line in Coconut source)
    found = ldlPacked(trustSym(a))  #281 (line in Coconut source)
    assert near(a @ ldlSolve(found, b), b) and any((i < 0 for i in found.swaps))  #282 (line in Coconut source)



def test_determinants():  #285 (line in Coconut source)
    a = complex_(((_coconut_op_U3e_U3c)(3, 3))([1, 2, 3, 4, 5, 7, 2, 8, 4]))  #286 (line in Coconut source)
    assert near(fromList([det(a),]), vector([26,]))  #287 (line in Coconut source)
    assert abs(det(((_coconut_op_U3e_U3c)(3, 3))([1, 2, 3, 4, 5, 7, 2, 8, 1j])) - (38 - 3j)) < 1e-10  #288 (line in Coconut source)



def test_exact():  #291 (line in Coconut source)
    """Haskell's luPacked', luSolve', and modular ops."""  #292 (line in Coconut source)
    hilbert = build((4, 4), lambda i, j: Fraction(1, i + j + 1))  #293 (line in Coconut source)
    assert hilbert @ inv(hilbert) == ident_(4) and 1 / det(hilbert) == 6048000  #294 (line in Coconut source)
    a = ((_coconut_op_U3e_U3c)(3, 3))([Mod(x, 13) for x in [1, 2, 3, 4, 5, 0, 7, 0, 9]])  #295 (line in Coconut source)
    b = col([Mod(x, 13) for x in [1, 2, 3]])  #296 (line in Coconut source)
    assert a @ luSolve(luPacked(a), b) == b == a @ gaussElim(a, b)  #297 (line in Coconut source)
    big = ((_coconut_op_U3e_U3c)(2, 2))([10**20, 1, 1, 10**20])  #298 (line in Coconut source)
    assert (big @ big)[0, 0] == 10**40 + 1  #299 (line in Coconut source)



def test_triangles():  #302 (line in Coconut source)
    a = ((_coconut_op_U3e_U3c)(4, 4))([  #303 (line in Coconut source)
            4.30,  #305 (line in Coconut source)
            0,  #306 (line in Coconut source)
            0,  #307 (line in Coconut source)
            0,  #308 (line in Coconut source)
            -3.96,  #309 (line in Coconut source)
            -4.87,  #310 (line in Coconut source)
            0,  #311 (line in Coconut source)
            0,  #312 (line in Coconut source)
            0.40,  #313 (line in Coconut source)
            0.31,  #314 (line in Coconut source)
            -8.02,  #315 (line in Coconut source)
            0,  #316 (line in Coconut source)
            -0.27,  #317 (line in Coconut source)
            0.07,  #318 (line in Coconut source)
            -5.95,  #319 (line in Coconut source)
            0.12])  #320 (line in Coconut source)
    w = ((_coconut_op_U3e_U3c)(4, 2))([-12.90, -21.50, 16.75, 14.93, -17.55, 6.33, -11.04, 8.09])  #323 (line in Coconut source)
    e = ((_coconut_op_U3e_U3c)(4, 2))([-3.0, -5.0, -1.0, 1.0, 2.0, -1.0, 1.0, 6.0])  #324 (line in Coconut source)
    assert distance(triSolve(Lower(), a, w), e) <= 1e-13  #325 (line in Coconut source)
    lower, d, upper = konst(3.0, 8), konst(1.0, 9), konst(4.0, 8)  #326 (line in Coconut source)
    full = diagl([1.0,] * 9) + build(  #327 (line in Coconut source)
        (9, 9), lambda i, j: 3.0 if i == j + 1 else 4.0 if j == i + 1 else 0.0)  #328 (line in Coconut source)
    b = build((9, 3), lambda i, j: [1, 1 - 2 * (i % 2), i + 1][j] * 1.0)  #330 (line in Coconut source)
    assert distance(full @ triDiagSolve(lower, d, upper, b), b) <= 1e-13  #331 (line in Coconut source)
    z = 1 + 1j  #332 (line in Coconut source)
    assert distance(  #333 (line in Coconut source)
        (full * z) @ triDiagSolve(lower * z, d * z, upper * z, b * z), b * z  #334 (line in Coconut source)
        ) <= 1e-13  #335 (line in Coconut source)



def test_cholesky():  #338 (line in Coconut source)
    assert mbChol(trustSym(matrix(2, [2, 5, 5, 8]))) == Nothing()  #339 (line in Coconut source)
    good = trustSym(((_coconut_op_U3e_U3c)(2, 2))([3, 5, 5, 9 + 0j]))  #340 (line in Coconut source)
    assert mbChol(good) == Just(chol(good))  #341 (line in Coconut source)
    a = ((_coconut_op_U3e_U3c)(3, 3))([2, 1, 0, 1, 3, 1, 0, 1, 4])  #342 (line in Coconut source)
    c = chol(trustSym(a))  #343 (line in Coconut source)
    assert near(tr(c) @ c, a) and is_upper(c)  #344 (line in Coconut source)
    assert "positive definite" in str(raised(lambda: chol(trustSym(a * -1))))  #345 (line in Coconut source)


# Decompositions:



@pytest.mark.parametrize("seed, n, kind", SQUARES)  #351 (line in Coconut source)
@_coconut_lazy_annotated  #352 (line in Coconut source)
def test_eigenvalues(seed: int, n: int, kind: str):  #352 (line in Coconut source)
    a = some(seed, n, n, kind)  #353 (line in Coconut source)
    values, v = eig(a)  #354 (line in Coconut source)
    assert near(a @ v, v @ diag(values))  #355 (line in Coconut source)
    assert near(eigenvalues(a), values) and abs(sum(values) - sum(takeDiag(a))) < 1e-9  #356 (line in Coconut source)
    assert near(vector([norm_2(x) for x in toColumns(v)]), konst(1.0, n))  #357 (line in Coconut source)
    h = sym(a)  #358 (line in Coconut source)
    s, u = eigSH(h)  #359 (line in Coconut source)
    assert near(unSym(h) @ u, u @ diag(s)) and is_unitary(u)  #360 (line in Coconut source)
    assert near(eigenvaluesSH(h), s) and [*s,] == sorted(s, reverse=True)  #361 (line in Coconut source)
    b = trustSym(a @ tr(a) + ident_(n))  #362 (line in Coconut source)
    gs, gv = geigSH(h, b)  #363 (line in Coconut source)
    assert near(unSym(h) @ gv, unSym(b) @ gv @ diag(gs), 9)  #364 (line in Coconut source)
    c = some(seed + 1, n, n, kind)  #365 (line in Coconut source)
    alphas, betas, w = geig(a, c)  #366 (line in Coconut source)
    assert near(a @ w @ diag(betas), c @ w @ diag(alphas), 9)  #367 (line in Coconut source)
    assert near(vjoin(geigenvalues(a, c)), vjoin([alphas, betas]))  #368 (line in Coconut source)



@pytest.mark.parametrize("seed, n, kind", SQUARES)  #371 (line in Coconut source)
@_coconut_lazy_annotated  #372 (line in Coconut source)
def test_schur_and_hessenberg(seed: int, n: int, kind: str):  #372 (line in Coconut source)
    a = some(seed, n, n, kind)  #373 (line in Coconut source)
    p, h = hess(a)  #374 (line in Coconut source)
    assert near(p @ h @ tr(p), a) and is_unitary(p) and is_upper(h, 1)  #375 (line in Coconut source)
    u, s = schur(a)  #376 (line in Coconut source)
    assert near(u @ s @ tr(u), a) and is_unitary(u)  #377 (line in Coconut source)
    assert is_upper(s, 1 if kind == "real" else 0)  #378 (line in Coconut source)



@pytest.mark.parametrize("seed, r, c, kind", SIZES)  #381 (line in Coconut source)
@_coconut_lazy_annotated  #382 (line in Coconut source)
def test_singular_values(seed: int, r: int, c: int, kind: str):  #382 (line in Coconut source)
    a = some(seed, r, c, kind)  #383 (line in Coconut source)
    u, s, v = svd(a)  #384 (line in Coconut source)
    assert near(u @ diagRect(0, s, r, c) @ tr(v), a)  #385 (line in Coconut source)
    assert is_unitary(u) and is_unitary(v) and (size(u), size(v)) == ((r, r), (c, c))  #386 (line in Coconut source)
    k = min(r, c)  #387 (line in Coconut source)
    found = [thinSVD(a), compactSVD(a)]  #388 (line in Coconut source)
    assert all((near(u @ diag(s) @ tr(v), a) for u, s, v in found))  #389 (line in Coconut source)
    assert [size(u) for u, _, _ in found] == [(r, k),] * 2  #390 (line in Coconut source)
    assert near(singularValues(a), s) and [*s,] == sorted(s, reverse=True)  #391 (line in Coconut source)
    s1, v1 = rightSV(a)  #392 (line in Coconut source)
    u1, s2 = leftSV(a)  #393 (line in Coconut source)
    assert near(s1, s) and near(s2, s)  #394 (line in Coconut source)
    assert is_unitary(v1) and is_unitary(u1) and (cols(v1), cols(u1)) == (c, r)  #395 (line in Coconut source)



@pytest.mark.parametrize("seed, r, c, kind", SIZES)  #398 (line in Coconut source)
@_coconut_lazy_annotated  #399 (line in Coconut source)
def test_qr(seed: int, r: int, c: int, kind: str):  #399 (line in Coconut source)
    a = some(seed, r, c, kind)  #400 (line in Coconut source)
    q, x = qr(a)  #401 (line in Coconut source)
    assert near(q @ x, a) and is_unitary(q) and is_upper(x)  #402 (line in Coconut source)
    tq, tx = thinQR(a)  #403 (line in Coconut source)
    assert near(tq @ tx, a) and is_unitary(tq) and cols(tq) == rows(tx) == min(r, c)  #404 (line in Coconut source)
    x1, q1 = rq(a)  #405 (line in Coconut source)
    assert near(x1 @ q1, a) and is_unitary(tr(q1))  #406 (line in Coconut source)
    x2, q2 = thinRQ(a)  #407 (line in Coconut source)
    assert near(x2 @ q2, a) and is_unitary(tr(q2))  #408 (line in Coconut source)
    assert near(qrgr(min(r, c), qrRaw(a)), tq)  #409 (line in Coconut source)
    assert "qrgr" in str(raised(lambda: qrgr(r + 1, qrRaw(a))))  #410 (line in Coconut source)



def test_hard_eigenvalues():  #413 (line in Coconut source)
    """Blocks that can't be made diagonal, zeros, and rotations."""  #414 (line in Coconut source)
    jordan = ((_coconut_op_U3e_U3c)(3, 3))([2, 1, 0, 0, 2, 1, 0, 0, 2])  #415 (line in Coconut source)
    assert near(eigenvalues(jordan), konst(2, 3))  #416 (line in Coconut source)
    turn = matrix(2, [0, -1, 1, 0])  #417 (line in Coconut source)
    assert near(eigenvalues(turn), fromList([1j, -1j]))  #418 (line in Coconut source)
    ring = ((_coconut_op_U3e_U3c)(4, 4))([0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0])  #419 (line in Coconut source)
    values, v = eig(ring)  #420 (line in Coconut source)
    assert near(ring @ v, v @ diag(values)) and near(cmap(abs, values), konst(1, 4))  #421 (line in Coconut source)
    zeros = konst(0.0, (3, 3))  #422 (line in Coconut source)
    assert eigenvalues(zeros) == konst(0, 3) and singularValues(zeros) == konst(0, 3)  #423 (line in Coconut source)
    assert is_unitary(eig(zeros)[1]) and is_unitary(svd(zeros)[0])  #424 (line in Coconut source)
    alphas, betas = geigenvalues(ident_(2), diagl([1, 0]))  #425 (line in Coconut source)
    assert sorted(betas)[0] == 0 and near(  #426 (line in Coconut source)
        vector(sorted(betas)[1:]), vector([abs(alphas[[*betas,].index(max(betas))]),]))  #427 (line in Coconut source)



def test_nullspaces():  #431 (line in Coconut source)
    a = matrix(3, [1, 2, 3, 2, 4, 6])  #432 (line in Coconut source)
    found = nullspace(a)  #433 (line in Coconut source)
    assert (  #434 (line in Coconut source)
        size(found) == (3, 2)  #435 (line in Coconut source)
        and near(a @ found, konst(0.0, (2, 2)))  #436 (line in Coconut source)
        and is_unitary(found))  #437 (line in Coconut source)
    assert size(nullspace(ident_(3))) == (3, 0) and size(orth(a)) == (2, 1)  #439 (line in Coconut source)
    assert norm_2(a @ null1(a)) < 1e-12  #440 (line in Coconut source)
    assert nullspaceSVD(Left(eps), a, rightSV(a)) == found  #441 (line in Coconut source)
    assert size(orthSVD(Left(eps), a, leftSV(a))) == (2, 1)  #442 (line in Coconut source)
    assert norm_2((tr(a) @ a) @ null1sym(mTm(a))) < 1e-10  #443 (line in Coconut source)



def test_ranks():  #446 (line in Coconut source)
    assert [rank(a) for a in [  #447 (line in Coconut source)
        ((_coconut_op_U3e_U3c)(2, 3))([1, 0, 0, 1, 5 * peps, 0]),  #448 (line in Coconut source)
        ((_coconut_op_U3e_U3c)(2, 3))([1, 0, 0, 1, 7 * peps, 0]) * 1.0,  #449 (line in Coconut source)
        konst(0, (2, 2))  #450 (line in Coconut source)
        ]][0::2] == [1, 0]  #451 (line in Coconut source)
    assert ranksv(eps, 3, [2.0, 1.0, 1e-17]) == 2  #452 (line in Coconut source)


# Functions of matrices:



def test_exponentials():  #458 (line in Coconut source)
    nd1 = ((_coconut_op_U3e_U3c)(3, 3))([1 / 2, 1 / 4, 1 / 4, 0, 1 / 2, 1 / 4, 1 / 2, 1 / 4, 1 / 2])  #459 (line in Coconut source)
    assert near(  #460 (line in Coconut source)
        expm(nd1),  #461 (line in Coconut source)
        ((_coconut_op_U3e_U3c)(3, 3))([  #462 (line in Coconut source)
            1.762110887278176,  #463 (line in Coconut source)
            0.478085470590435,  #464 (line in Coconut source)
            0.478085470590435,  #465 (line in Coconut source)
            0.104719410945666,  #466 (line in Coconut source)
            1.709751181805343,  #467 (line in Coconut source)
            0.425725765117601,  #468 (line in Coconut source)
            0.851451530235203,  #469 (line in Coconut source)
            0.530445176063267,  #470 (line in Coconut source)
            1.814470592751009]), 14)  #471 (line in Coconut source)
    e = 2.718281828459045  #475 (line in Coconut source)
    assert near(expm(((_coconut_op_U3e_U3c)(2, 2))([1, 0, 1, 1 + 0j])), ((_coconut_op_U3e_U3c)(2, 2))([e, 0, e, e]), 14)  #476 (line in Coconut source)
    turn = expm(matrix(2, [0, -100, 100, 0]))  #477 (line in Coconut source)
    assert near(  #478 (line in Coconut source)
        turn, matrix(2, [math.cos(100), -math.sin(100), math.sin(100), math.cos(100)]))  #479 (line in Coconut source)
    assert expm(konst(0.0, (2, 2))) == ident_(2)  #481 (line in Coconut source)



def test_roots_and_functions():  #484 (line in Coconut source)
    a = matrix(2, [2, 1, 1, 3])  #485 (line in Coconut source)
    assert near(sqrtm(a) @ sqrtm(a), a)  #486 (line in Coconut source)
    import cmath  #487 (line in Coconut source)

    assert near(matFunc(cmath.exp, a), expm(a))  #489 (line in Coconut source)
    assert near(  #490 (line in Coconut source)
        matFunc(cmath.log, expm(matrix(2, [1, 2, 0, 3]))), matrix(2, [1, 2, 0, 3]))  #491 (line in Coconut source)
    assert "diagonalizable" in str(  #493 (line in Coconut source)
        raised(lambda: matFunc(cmath.exp, matrix(2, [1, 1, 0, 1]))))  #494 (line in Coconut source)



def test_norms():  #498 (line in Coconut source)
    v, x = fromList([1, -2, 3 + 4j]), vector([1, 2, -3])  #499 (line in Coconut source)
    assert (norm_1(v), norm_1(x), norm_Inf(v), norm_Inf(x), norm_0(x)) == (8, 6, 5, 3, 3)  #500 (line in Coconut source)
    assert abs(norm_2(v) - math.sqrt(30)) < 1e-12  #501 (line in Coconut source)
    m, y = ((_coconut_op_U3e_U3c)(2, 2))([1, -2j, 3 + 4j, 7]), ((_coconut_op_U3e_U3c)(2, 2))([1, 2, -3, 5])  #502 (line in Coconut source)
    assert near(  #503 (line in Coconut source)
        vector([norm_2(m), norm_2(y)]), vector([8.86164970498005, 5.96667765076216]))  #504 (line in Coconut source)
    assert (norm_1(m), norm_1(y), norm_Inf(m), norm_Inf(y)) == (9, 7, 12, 8)  #506 (line in Coconut source)
    assert near(  #507 (line in Coconut source)
        vector([norm_Frob(m), norm_Frob(y)]),  #508 (line in Coconut source)
        vector([8.88819441731559, 6.24499799839840]))  #509 (line in Coconut source)
    assert abs(norm_nuclear(diagl([1, -2])) - 3) < 1e-12  #511 (line in Coconut source)
    assert near(normalize(vector([3, 4])), vector([0.6, 0.8]))  #512 (line in Coconut source)
    assert magnit(1, 2j) and not magnit(1, 0.5)  #513 (line in Coconut source)
    assert relativeError(norm_1, ident_(2), ident_(2) * 2) == 0.5  #514 (line in Coconut source)
    assert near(haussholder(2.0, vector([1.0, 0])), diagl([-1, 1]))  #515 (line in Coconut source)



def test_chains():  #518 (line in Coconut source)
    ms = [diagl([1, 2, 3]), konst(3, (3, 5)), ((_coconut_op_U3e_U3c)(5, 10))(range(1, 51)), konst(5, (10, 2))]  #519 (line in Coconut source)
    assert near(reduce((_coconut_matmul), ms), optimiseMult(ms))  #520 (line in Coconut source)



def test_rotations():  #523 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    def rot(a: float) -> Matrix[float]:  #524 (line in Coconut source)
        c, s = math.cos(a), math.sin(a)  #525 (line in Coconut source)
        return _coconut_tail_call_of(((_coconut_op_U3e_U3c)(3, 3)))([c, 0, s, 0, 1, 0, -s, 0, c])  #526 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rot, None, lambda: {"float": lambda: float, "Matrix": lambda: Matrix})  #524 (line in Coconut source)


    assert near(reduce((_coconut_matmul), map(rot, linspace(1000, (0, 1)))), rot(500), 11)  #528 (line in Coconut source)


# Convolution, statistics, and sparse matrices:



def test_convolution():  #534 (line in Coconut source)
    b, c = vector([1, 2, 3]), ((_coconut_op_U3e_U3c)(5, 7))(range(1, 36))  #535 (line in Coconut source)
    assert separable(_coconut_partial(corr, b), c) == corr2(outer(b, b), c)  #536 (line in Coconut source)
    assert separable(_coconut_partial(conv, b), c) == conv2(outer(b, b), c)  #537 (line in Coconut source)
    assert corr(b, vector(range(1, 11))) == vector([14, 20, 26, 32, 38, 44, 50, 56])  #538 (line in Coconut source)
    assert conv(vector([-1, 1]), vector([5, 7, 2])) == vector([-5, -2, 5, 2])  #539 (line in Coconut source)
    assert corrMin(vector([1, 2]), vector([5, 1, 0])) == vector([2, 1])  #540 (line in Coconut source)
    assert "dim kernel" in str(raised(lambda: corr(b, vector([1,]))))  #541 (line in Coconut source)



def test_random():  #544 (line in Coconut source)
    a = ((_coconut_op_U3e_U3c)(3, 3))([1, 2, 3, 2, 4, 0, -2, 2, 1])  #545 (line in Coconut source)
    mean, cov = meanCov(gaussianSample(7, 20000, vector([1, 2, 3]), mTm(a)))  #546 (line in Coconut source)
    assert near(mean, vector([1, 2, 3]), 1) and near(unSym(cov), tr(a) @ a, 1)  #547 (line in Coconut source)
    _, c = meanCov(uniformSample(7, 20000, [(0, 1), (1, 3), (3, 6)]))  #548 (line in Coconut source)
    assert near(unSym(c), diagl([1 / 12, 4 / 12, 9 / 12]), 1)  #549 (line in Coconut source)
    assert randomVector(3, Uniform(), 5) == randomVector(3, Uniform(), 5)  #550 (line in Coconut source)
    assert len(randomVector(3, Gaussian(), 5)) == 5  #551 (line in Coconut source)
    assert size(unIO(rand(2, 3))) == size(unIO(randn(2, 3))) == (2, 3)  #552 (line in Coconut source)



def test_rows():  #555 (line in Coconut source)
    a, b = matrix(2, [1, 2, 3, 4]), matrix(2, [0, 1, 1, 1])  #556 (line in Coconut source)
    assert rowOuters(a, b) == ((_coconut_op_U3e_U3c)(2, 4))([0, 1, 0, 2, 3, 3, 4, 4])  #557 (line in Coconut source)
    assert near(pairwiseD2(a, b), matrix(2, [2, 1, 18, 13]))  #558 (line in Coconut source)



def test_sparse():  #561 (line in Coconut source)
    found = [((0, 999), 1.0), ((1, 1999), 2.0)]  #562 (line in Coconut source)
    a = mkSparse(found)  #563 (line in Coconut source)
    assert a @ konst(1.0, 2000) == vector([1, 2])  #564 (line in Coconut source)
    assert size(toDense(found)) == (2, 2000)  #565 (line in Coconut source)
    assert mkDiagR(2, 3, vector([1, 2])) @ vector([4, 5, 6]) == vector([4, 10])  #566 (line in Coconut source)
    assert gmXv(mkDense(A), vector([1, 1, 1])) == A @ vector([1, 1, 1])  #567 (line in Coconut source)
    assert tr(mkDiagR(2, 3, vector([1, 2]))) @ vector([4, 5]) == vector([4, 10, 0])  #568 (line in Coconut source)
    assert "incorrect sizes" in str(raised(lambda: a @ vector([1,])))  #569 (line in Coconut source)
    spd = [  #570 (line in Coconut source)
        ((i, j), 4.0 if i == j else -1.0)  #571 (line in Coconut source)
        for i in range(30)  #572 (line in Coconut source)
        for j in range(30)  #573 (line in Coconut source)
        if abs(i - j) <= 1]  #574 (line in Coconut source)
    b = vector(range(30)) * 1.0  #576 (line in Coconut source)
    x = cgSolve(True, mkSparse(spd), b)  #577 (line in Coconut source)
    assert norm_2(toDense(spd) @ x - b) < 1e-2 * norm_2(b)  #578 (line in Coconut source)
    steps = cgSolve_(False, 1e-10, 1e-10, 200, mkSparse(spd), b, None)  #579 (line in Coconut source)
    assert norm_2(toDense(spd) @ steps[-1].cgx - b) < 1e-6 * norm_2(b)  #580 (line in Coconut source)
    assert len(cgSolve_(True, 0, 0, 3, mkSparse(spd), b, None)) == 3  #581 (line in Coconut source)


# Display and files:



def test_display(capsys: T.Any):  #587 (line in Coconut source)
    a = build((3, 4), lambda i, j: 1 / (i + j + 1))  #588 (line in Coconut source)
    assert dispf(2, a) == (  #589 (line in Coconut source)
        "3x4\n1.00  0.50  0.33  0.25\n0.50  0.33  0.25  0.20\n0.33  0.25  0.20  0.17\n")  #590 (line in Coconut source)
    assert dispf(2, ident_(2)) == "2x2\n1  0\n0  1\n"  #592 (line in Coconut source)
    assert disps(2, a * 120) == (  #593 (line in Coconut source)
        "3x4  E2\n 1.20  0.60  0.40  0.30\n 0.60  0.40  0.30  0.24\n"  #594 (line in Coconut source)
        + " 0.40  0.30  0.24  0.20\n")  #595 (line in Coconut source)
    assert dispcf(3, ((_coconut_op_U3e_U3c)(2, 2))([1, 2 - 1j, 1j, 0.5])) == "2x2\n1    2-i\ni  0.500\n"  #597 (line in Coconut source)
    assert latexFormat("bmatrix", dispf(2, ident_(2))) == (  #598 (line in Coconut source)
        "\\begin{bmatrix}\n1 & 0\n\\\\\n0 & 1\n\\end{bmatrix}")  #599 (line in Coconut source)
    assert vecdisp(_coconut_partial(dispf, 2), vector([1, 2.5])) == "2 |> 1.00  2.50\n"  #601 (line in Coconut source)
    assert format_(" ", str, ((_coconut_op_U3e_U3c)(2, 2))([1, 2, 3, 40])) == "1  2\n3 40\n"  #602 (line in Coconut source)
    capsys.readouterr()  #603 (line in Coconut source)
    _ = [  #604 (line in Coconut source)
        unIO(io)  #605 (line in Coconut source)
        for io in [  #606 (line in Coconut source)
            disp(1, ident_(1)),  #607 (line in Coconut source)
            dispDots(1, diagl([1, 2.5])),  #608 (line in Coconut source)
            dispBlanks(1, diagl([1, 2])),  #609 (line in Coconut source)
            dispShort(4, 4, 1, ident_(6))]]  #610 (line in Coconut source)
    assert capsys.readouterr().out == (  #613 (line in Coconut source)
        "1x1\n1\n"  #614 (line in Coconut source)
        + "1.    . \n .   2.5\n"  #615 (line in Coconut source)
        + "1   \n   2\n"  #616 (line in Coconut source)
        + "6x6\n1.0  .. 0.0  0.0\n :   ::  :    : \n0.0  .. 1.0  0.0\n0.0  .. 0.0  1.0\n")  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_display)  #587 (line in Coconut source)


def test_files(tmp_path: T.Any):  #621 (line in Coconut source)
    path = str(tmp_path / "m.txt")  #622 (line in Coconut source)
    m = matrix(2, [1, 2.5, -3, 4])  #623 (line in Coconut source)
    unIO(saveMatrix(path, "%g", m))  #624 (line in Coconut source)
    assert unIO(loadMatrix(path)) == m and unIO(loadMatrix_(path)) == Just(m)  #625 (line in Coconut source)
    assert unIO(loadMatrix_(path + "x")) == Nothing()  #626 (line in Coconut source)
    assert fromArray2D(listArray(((0, 0), (1, 1)), [0, 1, 10, 11])) == matrix(  #627 (line in Coconut source)
        2, [0, 1, 10, 11])  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #621 (line in Coconut source)


def test_empty():  #632 (line in Coconut source)
    a = konst(0.0, (0, 3))  #633 (line in Coconut source)
    assert size(tr(a)) == (3, 0) and size(a @ ident_(3)) == (0, 3)  #634 (line in Coconut source)
    assert tr(a) @ a == konst(0.0, (3, 3))  #635 (line in Coconut source)
