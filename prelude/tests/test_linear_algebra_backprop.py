#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a0038db

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_linear_algebra_backprop.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Numeric.LinearAlgebra.Backprop: each gradient has to be how much the
result changes when an element of the argument does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import random  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

import prelude.Numeric.Backprop.Prelude as B  #11 (line in Coconut source)
import prelude.Numeric.LinearAlgebra as LA  #12 (line in Coconut source)
import prelude.Numeric.LinearAlgebra.Backprop as L  #13 (line in Coconut source)
from prelude import exp  #14 (line in Coconut source)
from prelude import sin  #14 (line in Coconut source)
from prelude.Numeric.Backprop import backprop  #15 (line in Coconut source)
from prelude.Numeric.Backprop import evalBP  #15 (line in Coconut source)
from prelude.Numeric.Backprop import gradBP  #15 (line in Coconut source)
from prelude.Numeric.Backprop import gradBP2  #15 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import Herm  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import Matrix  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import matrix  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import reshape  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import sumElements  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import Vector  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import vector  #16 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Backprop import _coconut_op_U7c_U7c_U7c  #25 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Backprop import _coconut_op_U3d_U3d_U3d  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)


_numbers = random.Random(5)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def some(n: int) -> Vector[float]:  #32 (line in Coconut source)
    return _coconut_tail_call_of(vector)([_numbers.uniform(-2, 2) for _ in range(n)])  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def some_matrix(r: int, c: int) -> Matrix[float]:  #35 (line in Coconut source)
    return _coconut_tail_call_of(reshape)(c, some(r * c))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some_matrix)  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _flat(x: T.Any) -> T.Any:  #38 (line in Coconut source)
    if (isinstance)(x, Matrix):  #38 (line in Coconut source)
        return _coconut_tail_call_of(LA.flatten_)(x)  #38 (line in Coconut source)
    return x  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _similar(x: T.Any, v: Vector[float]) -> T.Any:  #41 (line in Coconut source)
    if (isinstance)(x, Matrix):  #42 (line in Coconut source)
        return _coconut_tail_call_of(reshape)(LA.cols(x), v)  #42 (line in Coconut source)
    return v  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_similar)  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _nudged(x: T.Any, i: int, by: float) -> T.Any:  #45 (line in Coconut source)
    return _coconut_tail_call_of(_similar)(x, Vector((y + (by if i == j else 0) for j, y in enumerate(_flat(x)))))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nudged)  #45 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def differences(func: _coconut.typing.Callable[[T.Any], float], x: T.Any) -> Vector[float]:  #49 (line in Coconut source)
    """The gradient by each element, from values of the function on either side."""  #50 (line in Coconut source)
    return _coconut_tail_call_of(Vector)(  #51 (line in Coconut source)
        ((func(_nudged(x, i, 1e-5)) - func(_nudged(x, i, -1e-5))) / 2e-5  #52 (line in Coconut source)
        for i in range(len(_flat(x)))))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differences)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def weighted(y: T.Any) -> T.Any:  #57 (line in Coconut source)
    """A number that depends on each element of a variable in its own way."""  #58 (line in Coconut source)
    _coconut_where_value_0 = y.primal  #65 (line in Coconut source)


    if (_coconut.isinstance)(_coconut_where_value_0, (int, float)):  #60 (line in Coconut source)
        return y  #60 (line in Coconut source)
    return _coconut_tail_call_of(L.sumElements)(y * _similar(_coconut_where_value_0, Vector(  #61 (line in Coconut source)
            (1 + i * 0.3 for i in range(len(_flat(_coconut_where_value_0)))))))  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighted)  #57 (line in Coconut source)


def check(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> None:  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def whole(v: T.Any) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(weighted)(func(v))  #69 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(whole, None, lambda: {"T": lambda: T})  #69 (line in Coconut source)


    found = gradBP(whole, x)  #71 (line in Coconut source)
    assert type(found) is type(x)  #72 (line in Coconut source)
    assert LA.size(found) == LA.size(x)  #73 (line in Coconut source)
    assert list(_flat(found)) == pytest.approx(  #74 (line in Coconut source)
        list(differences(_coconut_partial(evalBP, whole), x)), rel=1e-5, abs=1e-5)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #68 (line in Coconut source)


v = some(4)  #79 (line in Coconut source)
w = some(4)  #80 (line in Coconut source)
m = some_matrix(4, 3)  #81 (line in Coconut source)
sq = some_matrix(3, 3)  #82 (line in Coconut source)


OF_VECTORS: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], T.Any])] = [  #85 (line in Coconut source)
    lambda x: x * 2 + w,  #86 (line in Coconut source)
    lambda x: sin(x) * x + exp(x) / 3,  #87 (line in Coconut source)
    lambda x: L.split(1, x)[1],  #88 (line in Coconut source)
    lambda x: L.headTail(x)[0],  #89 (line in Coconut source)
    lambda x: L.headTail(x)[1],  #90 (line in Coconut source)
    lambda x: L.vjoin([x, w, x * x]),  #91 (line in Coconut source)
    L.asRow,  #92 (line in Coconut source)
    L.asColumn,  #93 (line in Coconut source)
    L.diag,  #94 (line in Coconut source)
    lambda x: L.diagRect(x[0], x, 4, 5),  #95 (line in Coconut source)
    lambda x: L.konst(x[1], (2, 3)),  #96 (line in Coconut source)
    lambda x: L.linspace(5, (x[0], x[2])),  #97 (line in Coconut source)
    lambda x: L.vector([x[3], x[0] * x[1]]),  #98 (line in Coconut source)
    lambda x: L.matrix(2, list(x)),  #99 (line in Coconut source)
    lambda x: L.fromRows([x, w, x * x]),  #100 (line in Coconut source)
    lambda x: L.fromColumns([w, x]),  #101 (line in Coconut source)
    L.sumElements,  #102 (line in Coconut source)
    L.mean,  #103 (line in Coconut source)
    L.norm_0,  #104 (line in Coconut source)
    L.norm_1,  #105 (line in Coconut source)
    L.norm_2,  #106 (line in Coconut source)
    L.norm_Inf,  #107 (line in Coconut source)
    _coconut_partial(L.dot, w), lambda x: x @ x,  #108 (line in Coconut source)
    lambda x: x @ m,  #110 (line in Coconut source)
    lambda x: L.tr(m) @ x,  #111 (line in Coconut source)
    lambda x: L.outer(x, w),  #112 (line in Coconut source)
    lambda x: L.outer(w, x),  #113 (line in Coconut source)
    lambda x: L.cross(L.split(3, x)[0], vector([1, 2, 3])),  #114 (line in Coconut source)
    lambda x: L.cross(vector([1, 2, 3]), L.split(3, x)[0]),  #115 (line in Coconut source)
    _coconut_lambda_partial(L.cmap, lambda y: sin(y) * y),  #116 (line in Coconut source)
    _coconut_complex_partial(L.zipVectorWith, {0: lambda a, b: a * b * b, 2: w}, 3, ()),  #117 (line in Coconut source)
    _coconut_lambda_partial(L.zipVectorWith, lambda a, b: a * b * b, w),  #118 (line in Coconut source)
    lambda x: B.fmap(lambda y: y * x[0], x)]  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(OF_VECTORS)))  #123 (line in Coconut source)
@_coconut_tco  #124 (line in Coconut source)
@_coconut_lazy_annotated  #124 (line in Coconut source)
def test_of_vectors(i: int) -> None:  #124 (line in Coconut source)
    return _coconut_tail_call_of(check)(OF_VECTORS[i], v)  #124 (line in Coconut source)



OF_MATRICES: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], T.Any])] = [  #127 (line in Coconut source)
    lambda x: x * 2 + m,  #128 (line in Coconut source)
    lambda x: exp(x) * x,  #129 (line in Coconut source)
    L.tr,  #130 (line in Coconut source)
    L.flatten_,  #131 (line in Coconut source)
    L.takeDiag,  #132 (line in Coconut source)
    L.sumElements, lambda x: (_coconut_op_U7c_U7c_U7c)((_coconut_op_U7c_U7c_U7c)(x,  #133 (line in Coconut source)
    m), x * x), lambda x: (_coconut_op_U3d_U3d_U3d)((_coconut_op_U3d_U3d_U3d)(x,  #134 (line in Coconut source)
    m), x * x),  #135 (line in Coconut source)
    lambda x: L.splitRows(1, x)[0],  #136 (line in Coconut source)
    lambda x: L.splitRows(1, x)[1],  #137 (line in Coconut source)
    lambda x: L.splitCols(1, x)[0],  #138 (line in Coconut source)
    lambda x: L.splitCols(1, x)[1],  #139 (line in Coconut source)
    lambda x: L.toRows(x)[2],  #140 (line in Coconut source)
    lambda x: L.toColumns(x)[1], lambda x: x[1],  #141 (line in Coconut source)
    lambda x: x[1:, [0, 2]],  #143 (line in Coconut source)
    lambda x: x[2, 1] * x[0],  #144 (line in Coconut source)
    lambda x: L.tr(x) @ x,  #145 (line in Coconut source)
    lambda x: x @ sq,  #146 (line in Coconut source)
    lambda x: x @ vector([1, 2, 3]),  #147 (line in Coconut source)
    lambda x: w @ x,  #148 (line in Coconut source)
    _coconut_base_compose(L.mTm, (L.unSym, 0, False)),  #149 (line in Coconut source)
    L.singularValues,  #150 (line in Coconut source)
    _coconut_base_compose(L.tr, (L.singularValues, 0, False)),  #151 (line in Coconut source)
    lambda x: L.svd(x)[1],  #152 (line in Coconut source)
    L.norm_0,  #153 (line in Coconut source)
    L.norm_1,  #154 (line in Coconut source)
    L.norm_2,  #155 (line in Coconut source)
    L.norm_Inf,  #156 (line in Coconut source)
    L.meanL,  #157 (line in Coconut source)
    _coconut_base_compose(L.cov, (L.unSym, 0, False)),  #158 (line in Coconut source)
    _coconut_lambda_partial(L.cmap, lambda y: sin(y) * y)]  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(OF_MATRICES)))  #163 (line in Coconut source)
@_coconut_tco  #164 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
def test_of_matrices(i: int) -> None:  #164 (line in Coconut source)
    return _coconut_tail_call_of(check)(OF_MATRICES[i], m)  #164 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def positive(x: T.Any) -> T.Any:  #167 (line in Coconut source)
    """A Herm that's positive definite."""  #168 (line in Coconut source)
    return _coconut_tail_call_of(L.sym)(L.tr(x) @ x + LA.ident_(3))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positive)  #167 (line in Coconut source)


OF_SQUARES: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], T.Any])] = [  #172 (line in Coconut source)
    L.det,  #173 (line in Coconut source)
    L.lndet,  #174 (line in Coconut source)
    L.inv,  #175 (line in Coconut source)
    lambda x: L.invlndet(x)[1][1],  #176 (line in Coconut source)
    _coconut_base_compose(L.sym, (L.unSym, 0, False)),  #177 (line in Coconut source)
    _coconut_base_compose(positive, (L.eigenvaluesSH, 0, False)),  #178 (line in Coconut source)
    lambda x: L.eigSH(positive(x))[1],  #179 (line in Coconut source)
    _coconut_base_compose(positive, (L.chol, 0, False))]  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(OF_SQUARES)))  #184 (line in Coconut source)
@_coconut_tco  #185 (line in Coconut source)
@_coconut_lazy_annotated  #185 (line in Coconut source)
def test_of_square_matrices(i: int) -> None:  #185 (line in Coconut source)
    return _coconut_tail_call_of(check)(OF_SQUARES[i], sq)  #185 (line in Coconut source)



def test_values() -> None:  #188 (line in Coconut source)
    """The results are those of the functions of plain vectors and matrices."""  #189 (line in Coconut source)
    assert evalBP(L.meanCov, m)[1] == LA.meanCov(m)[1]  #190 (line in Coconut source)
    assert evalBP(L.inv, sq) == LA.inv(sq)  #191 (line in Coconut source)
    assert evalBP(lambda x: (_coconut_op_U7c_U7c_U7c)(x, m), m) == LA.fromBlocks([[m, m],])  #192 (line in Coconut source)
    assert evalBP(L.norm_2, m) == LA.norm_2(m)  #193 (line in Coconut source)
    # a constant on either side of a product
    assert gradBP2(lambda x, y: L.sumElements(x @ y), m, sq) == (  #195 (line in Coconut source)
        LA.konst(1.0, (4, 3)) @ LA.tr(sq),  #196 (line in Coconut source)
        LA.tr(m) @ LA.konst(1.0, (4, 3)))  #197 (line in Coconut source)
    # a symmetric matrix has a symmetric gradient
    assert gradBP(lambda h: L.sumElements(L.unSym(h)), LA.mTm(m)) == Herm(  #200 (line in Coconut source)
        LA.konst(1.0, (3, 3)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #188 (line in Coconut source)


def test_no_gradient() -> None:  #205 (line in Coconut source)
    exc = raised(lambda: gradBP(lambda x: L.sumElements(L.svd(x)[0]), m))  #206 (line in Coconut source)
    assert (_coconut.isinstance)(exc, ValueError)  #207 (line in Coconut source)
    assert raised(lambda: evalBP(lambda x: x @ 2, v)) is not None  #208 (line in Coconut source)


# Learning:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_gradient)  #205 (line in Coconut source)


class Layer(_coconut.NamedTuple("Layer", [("weights", 'Matrix[float]'), ("biases", 'Vector[float]')])):  #214 (line in Coconut source)
    """Part of a neural network."""  #215 (line in Coconut source)


    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('weights', 'biases')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        weights: Matrix[float]  #214 (line in Coconut source)
        biases: Vector[float]  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weights, biases,) = _coconut.data_field_getters(2)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weights', 'biases'))  #214 (line in Coconut source)

def logistic(x: T.Any) -> T.Any:  #218 (line in Coconut source)
    return 1 / (1 + exp(-x))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logistic)  #218 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def run_layer(layer: T.Any, x: T.Any) -> T.Any:  #221 (line in Coconut source)
    return _coconut_tail_call_of(logistic)(layer.weights @ x + layer.biases)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_layer)  #221 (line in Coconut source)


def network(layers: T.Any, x: T.Any) -> T.Any:  #225 (line in Coconut source)
    return reduce(  #225 (line in Coconut source)
        lambda y, l: run_layer(l, y), layers, x)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(network)  #225 (line in Coconut source)


XOR = [  #230 (line in Coconut source)
    (vector([a, b]), vector([float(a != b),])) for a in (0.0, 1.0) for b in (0.0, 1.0)]  #231 (line in Coconut source)


def squared_error(layers: T.Any) -> T.Any:  #235 (line in Coconut source)
    return reduce((_coconut.operator.add), [L.norm_2(network(layers, x) - y)**2 for x, y in XOR])  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squared_error)  #235 (line in Coconut source)


def learned(layers: T.Any, _: int) -> T.Any:  #239 (line in Coconut source)
    return (tuple)((  #242 (line in Coconut source)
        Layer(l.weights - dl.weights * 4, l.biases - dl.biases * 4)  #240 (line in Coconut source)
        for l, dl in zip(layers, gradBP(squared_error, layers))))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(learned)  #239 (line in Coconut source)


def test_a_neural_network_learns_xor() -> None:  #245 (line in Coconut source)
    random_layers = (  #246 (line in Coconut source)
        Layer(matrix(2, [1.2, -0.7, -0.9, 1.1, 0.4, 0.8]), vector([0.1, -0.2, 0.3])),  #247 (line in Coconut source)
        Layer(matrix(3, [0.5, 0.9, -0.6]), vector([0.0,])))  #248 (line in Coconut source)
    before, _ = backprop(squared_error, random_layers)  #250 (line in Coconut source)
    layers: T.Any = reduce(learned, range(300), random_layers)  #251 (line in Coconut source)
    assert before > 0.9, TYPE_CHECKING or _coconut_assert_msg('before > 0.9', 'before', before)  #252 (line in Coconut source)
    assert evalBP(squared_error, layers) < 0.05  #253 (line in Coconut source)
    assert [round(sumElements(evalBP(_coconut_complex_partial(network, {1: x}, 2, ()), layers))) for x, _ in XOR] == [  #254 (line in Coconut source)
        0,  #255 (line in Coconut source)
        1,  #256 (line in Coconut source)
        1,  #257 (line in Coconut source)
        0]  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_neural_network_learns_xor)  #245 (line in Coconut source)
