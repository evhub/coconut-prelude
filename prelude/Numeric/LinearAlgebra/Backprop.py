#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaff18696

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Numeric/LinearAlgebra/Backprop.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.LinearAlgebra.Backprop: prelude.Numeric.LinearAlgebra's functions for
variables of prelude.Numeric.Backprop, so that whatever is made of them has
gradients (the hmatrix-backprop package, where it's
Numeric.LinearAlgebra.Static.Backprop, since its matrices' types say how big
they are). Its functions have the same names, so import it qualified:

    import prelude.Numeric.LinearAlgebra.Backprop as L
    from prelude.Numeric.Backprop import gradBP
    from prelude.Numeric.LinearAlgebra import matrix, vector

    data Layer(weights: Matrix[float], biases: Vector[float])

    def error(layer) = L.norm_2(
        logistic(layer.weights @ x + layer.biases) - y
    ) ** 2 where:
        x = vector([1, 0])
        y = vector([1])

    gradBP(error, Layer(matrix(2, [0.1, 0.2]), vector([0.3])))  # another Layer

A variable of a vector or matrix has the arithmetic and functions of numbers
by itself, each of which goes element by element, and @ is the product of
matrices and vectors. What isn't a variable is a constant.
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

import prelude.Numeric.LinearAlgebra as _L  #29 (line in Coconut source)
from prelude.base.num import signum  #30 (line in Coconut source)
from prelude.base.types import error  #31 (line in Coconut source)
from prelude.Numeric.AD.Internal import value  #32 (line in Coconut source)
from prelude.Numeric.Backprop import backprop  #33 (line in Coconut source)
from prelude.Numeric.Backprop import backprop2  #33 (line in Coconut source)
from prelude.Numeric.Backprop import BVar  #33 (line in Coconut source)
from prelude.Numeric.Backprop import collectVar  #33 (line in Coconut source)
from prelude.Numeric.Backprop import isoVar  #33 (line in Coconut source)
from prelude.Numeric.Backprop import liftOp1  #33 (line in Coconut source)
from prelude.Numeric.Backprop import liftOp2  #33 (line in Coconut source)
from prelude.Numeric.Backprop import op1  #33 (line in Coconut source)
from prelude.Numeric.Backprop import op2  #33 (line in Coconut source)
from prelude.Numeric.Backprop import sequenceVar  #33 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import Herm  #45 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import Matrix  #45 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import Vector  #45 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    _Var = _coconut.TypeAliasType("_Var", 'BVar[T.Any]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _Var = _coconut_type_alias('_Var', 'BVar[T.Any]', _coconut.globals())  #47 (line in Coconut source)



@_coconut_tco  #50 (line in Coconut source)
def _step(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])])], v: T.Any) -> _Var:  #50 (line in Coconut source)
    """A function of one variable, from one to its result and how to go back."""  #51 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(func), v)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #50 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _step2(  #55 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])])])],  #56 (line in Coconut source)
    v: T.Any,  #57 (line in Coconut source)
    w: T.Any  #58 (line in Coconut source)
    ) -> _Var:  #59 (line in Coconut source)
    return _coconut_tail_call_of(liftOp2)(op2(func), v, w)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step2)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _like(x: T.Any, d: T.Any) -> T.Any:  #63 (line in Coconut source)
    """A vector or matrix as big as another, with one number in it."""  #64 (line in Coconut source)
    return _coconut_tail_call_of(_L.konst)(d, _L.size(x))  #65 (line in Coconut source)


# Putting vectors and matrices together, and taking them apart:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def vector(xs: _coconut.typing.Iterable[T.Any]) -> _Var:  #71 (line in Coconut source)
    """
    vector :: Reifies s W => Vector n (BVar s R) -> BVar s (R n)
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.fromList, list, collectVar(list(xs)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def matrix(c: int, xs: _coconut.typing.Iterable[T.Any]) -> _Var:  #78 (line in Coconut source)
    """
    matrix :: Reifies s W => [BVar s R] -> BVar s (L m n)
    -- with c columns
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_coconut_partial(_L.reshape, c), _L.flatten_, vector(xs))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def vjoin(vs: _coconut.typing.Iterable[T.Any]) -> _Var:  #86 (line in Coconut source)
    """
    vjoin :: Reifies s W => [BVar s (Vector R)] -> BVar s (Vector R)
    -- Haskell's v # w, for any number of them
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_step)(  #91 (line in Coconut source)
        lambda ws: (_L.vjoin(ws), lambda d: list(_L.takesV(list(_coconut.map(len, ws)), d))),  #92 (line in Coconut source)
        collectVar(list(vs)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vjoin)  #86 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def split(n: int, v: T.Any) -> (_coconut.typing.Tuple[_Var, _Var]):  #97 (line in Coconut source)
    """
    split :: Reifies s W => BVar s (R n) -> (BVar s (R p), BVar s (R (n - p)))
    -- the first n elements, and the rest
    """  #101 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_L.vjoin([a, b])) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
    else:  #102 (line in Coconut source)
        @_coconut_tco  #102 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #102 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #102 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #102 (line in Coconut source)
                a = _coconut.unmatched  #104 (line in Coconut source)
                b = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #102 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #102 (line in Coconut source)
            if _coconut_match_kwargs:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            a = _coconut_match_set_name_a  #102 (line in Coconut source)
            b = _coconut_match_set_name_b  #102 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #102 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
            return _coconut_tail_call_of(_L.vjoin)([a, b])  #104 (line in Coconut source)

    return _coconut_tail_call_of(_pair)(isoVar(  #102 (line in Coconut source)
        lambda x: (_L.subVector(0, n, x), _L.subVector(n, len(x) - n, x)),  #103 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_L.vjoin([a, b])) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #104 (line in Coconut source)
        v))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #97 (line in Coconut source)


def headTail(v: T.Any) -> (_coconut.typing.Tuple[_Var, _Var]):  #109 (line in Coconut source)
    """
    headTail :: Reifies s W => BVar s (R n) -> (BVar s R, BVar s (R (n - 1)))
    """  #112 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = split(1, v)  #114 (line in Coconut source)


    return (_coconut_where_first_0[0], _coconut_where_rest_0)  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(headTail)  #109 (line in Coconut source)


def _pair(v: _Var) -> (_coconut.typing.Tuple[_Var, _Var]):  #117 (line in Coconut source)
    return (v[0], v[1])  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #117 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def linspace(n: int, ends: (_coconut.typing.Tuple[T.Any, T.Any])) -> _Var:  #121 (line in Coconut source)
    """
    linspace :: Reifies s W => BVar s R -> BVar s R -> BVar s (R n)
    """  #124 (line in Coconut source)
    def _coconut_where_to_ends_0(d: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #126 (line in Coconut source)
        by_last = sum((i * x for i, x in enumerate(d))) / (n - 1)  #127 (line in Coconut source)
        return (_L.sumElements(d) - by_last, by_last)  #128 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_to_ends_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #126 (line in Coconut source)


    return _coconut_tail_call_of(_step2)(lambda a, b: (_L.linspace(n, (a, b)), _coconut_where_to_ends_0), *ends)  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(linspace)  #121 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def asRow(v: T.Any) -> _Var:  #131 (line in Coconut source)
    """
    row :: Reifies s W => BVar s (R n) -> BVar s (L 1 n)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.asRow, _L.flatten_, v)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRow)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def asColumn(v: T.Any) -> _Var:  #138 (line in Coconut source)
    """
    col :: Reifies s W => BVar s (R n) -> BVar s (L n 1)
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.asColumn, _L.flatten_, v)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asColumn)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def flatten_(m: T.Any) -> _Var:  #145 (line in Coconut source)
    """
    unrow :: Reifies s W => BVar s (L 1 n) -> BVar s (R n)
    uncol :: Reifies s W => BVar s (L n 1) -> BVar s (R n)
    -- all of a matrix's elements, row by row
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.flatten_(x), _coconut_partial(_L.reshape, _L.cols(x))), m)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten_)  #145 (line in Coconut source)


def _rows_of(x: T.Any, d: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #154 (line in Coconut source)
    return (_L.takeRows(_L.rows(x), d), _L.dropRows(_L.rows(x), d))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_of)  #154 (line in Coconut source)


def _columns_of(x: T.Any, d: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #158 (line in Coconut source)
    return (_L.takeColumns(_L.cols(x), d), _L.dropColumns(_L.cols(x), d))  #159 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns_of)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _coconut_op_U7c_U7c_U7c(m: T.Any, n: T.Any) -> _Var:  #166 (line in Coconut source)
    """
    (|||) :: Reifies s W => BVar s (L c r1) -> BVar s (L c r2) -> BVar s (L c (r1 + r2))
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.fromBlocks([[x, y],]), _coconut_partial(_columns_of, x)), m, n)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(m: T.Any, n: T.Any) -> _Var:  #173 (line in Coconut source)
    """
    (===) :: Reifies s W => BVar s (L r1 c) -> BVar s (L r2 c) -> BVar s (L (r1 + r2) c)
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.fromBlocks([[x,], [y,]]), _coconut_partial(_rows_of, x)), m, n)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def splitRows(n: int, m: T.Any) -> (_coconut.typing.Tuple[_Var, _Var]):  #180 (line in Coconut source)
    """
    splitRows :: Reifies s W => BVar s (L m n) -> (BVar s (L p n), BVar s (L (m - p) n))
    -- the first n rows, and the rest
    """  #184 (line in Coconut source)
    if TYPE_CHECKING:  #185 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_L.fromBlocks([[a,], [b,]])) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #187 (line in Coconut source)
    else:  #185 (line in Coconut source)
        @_coconut_tco  #185 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #185 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #185 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #185 (line in Coconut source)
                a = _coconut.unmatched  #187 (line in Coconut source)
                b = _coconut.unmatched  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #185 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #185 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #185 (line in Coconut source)
            if _coconut_match_kwargs:  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            a = _coconut_match_set_name_a  #185 (line in Coconut source)
            b = _coconut_match_set_name_b  #185 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #185 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)
            return _coconut_tail_call_of(_L.fromBlocks)([[a,], [b,]])  #187 (line in Coconut source)

    return _coconut_tail_call_of(_pair)(isoVar(  #185 (line in Coconut source)
        lambda x: (_L.takeRows(n, x), _L.dropRows(n, x)),  #186 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_L.fromBlocks([[a,], [b,]])) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #187 (line in Coconut source)
        m))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRows)  #180 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def splitCols(n: int, m: T.Any) -> (_coconut.typing.Tuple[_Var, _Var]):  #192 (line in Coconut source)
    """
    splitCols :: Reifies s W => BVar s (L m n) -> (BVar s (L m p), BVar s (L m (n - p)))
    """  #195 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_L.fromBlocks([[a, b],])) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #198 (line in Coconut source)
    else:  #196 (line in Coconut source)
        @_coconut_tco  #196 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #196 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #196 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #196 (line in Coconut source)
                a = _coconut.unmatched  #198 (line in Coconut source)
                b = _coconut.unmatched  #198 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #196 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #196 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_2[1]  #196 (line in Coconut source)
            if _coconut_match_kwargs:  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)
            a = _coconut_match_set_name_a  #196 (line in Coconut source)
            b = _coconut_match_set_name_b  #196 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #196 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
            return _coconut_tail_call_of(_L.fromBlocks)([[a, b],])  #198 (line in Coconut source)

    return _coconut_tail_call_of(_pair)(isoVar(  #196 (line in Coconut source)
        lambda x: (_L.takeColumns(n, x), _L.dropColumns(n, x)),  #197 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_L.fromBlocks([[a, b],])) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #198 (line in Coconut source)
        m))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitCols)  #192 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def toRows(m: T.Any) -> T.List[_Var]:  #203 (line in Coconut source)
    """
    toRows :: Reifies s W => BVar s (L m n) -> Vector m (BVar s (R n))
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(sequenceVar)(isoVar(_L.toRows, _L.fromRows, m))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRows)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def toColumns(m: T.Any) -> T.List[_Var]:  #210 (line in Coconut source)
    """
    toColumns :: Reifies s W => BVar s (L m n) -> Vector n (BVar s (R m))
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(sequenceVar)(isoVar(_L.toColumns, _L.fromColumns, m))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColumns)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def fromRows(vs: _coconut.typing.Iterable[T.Any]) -> _Var:  #217 (line in Coconut source)
    """
    fromRows :: Reifies s W => Vector m (BVar s (R n)) -> BVar s (L m n)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.fromRows, _L.toRows, collectVar(list(vs)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRows)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def fromColumns(vs: _coconut.typing.Iterable[T.Any]) -> _Var:  #224 (line in Coconut source)
    """
    fromColumns :: Reifies s W => Vector n (BVar s (R m)) -> BVar s (L m n)
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.fromColumns, _L.toColumns, collectVar(list(vs)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColumns)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def konst(x: T.Any, d: T.Any) -> _Var:  #231 (line in Coconut source)
    """
    konst :: Reifies s W => BVar s t -> BVar s (v t)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda y: (_L.konst(y, d), _L.sumElements), x)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(konst)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def sumElements(v: T.Any) -> _Var:  #238 (line in Coconut source)
    """
    sumElements :: Reifies s W => BVar s (v t) -> BVar s t
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.sumElements(x), _coconut_partial(_like, x)), v)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumElements)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def tr(m: T.Any) -> _Var:  #245 (line in Coconut source)
    """
    tr :: Reifies s W => BVar s m -> BVar s mt
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.tr, _L.tr, m)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tr)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def diag(v: T.Any) -> _Var:  #252 (line in Coconut source)
    """
    diag :: Reifies s W => BVar s (R n) -> BVar s (Sq n)
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(isoVar)(_L.diag, _L.takeDiag, v)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diag)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def diagRect(z: T.Any, v: T.Any, r: int, c: int) -> _Var:  #259 (line in Coconut source)
    """
    diagR :: Reifies s W => BVar s field -> BVar s (vec k) -> BVar s (mat m n)
    -- an r by c matrix with v on the diagonal, and z everywhere else
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(  #264 (line in Coconut source)
        lambda y, x: (_L.diagRect(y, x, r, c), lambda d: (  #265 (line in Coconut source)
            _L.sumElements(d * _L.diagRect(1.0, x * 0, r, c)),  #266 (line in Coconut source)
            _L.subVector(0, len(x), _L.takeDiag(d)))),  #267 (line in Coconut source)
        z,  #269 (line in Coconut source)
        v)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diagRect)  #259 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def takeDiag(m: T.Any) -> _Var:  #274 (line in Coconut source)
    """
    takeDiag :: Reifies s W => BVar s (mat n n) -> BVar s (vec n)
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.takeDiag(x), lambda d: _L.diagRect(0.0, d, *_L.size(x))), m)  #278 (line in Coconut source)


# Products:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDiag)  #274 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def mXm(m: T.Any, n: T.Any) -> _Var:  #284 (line in Coconut source)
    """
    mul :: Reifies s W => BVar s (mat m k) -> BVar s (mat k n) -> BVar s (mat m n)
    -- m @ n
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.mXm(x, y), lambda d: (d @ _L.tr(y), _L.tr(x) @ d)), m, n)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mXm)  #284 (line in Coconut source)


mul = mXm  #292 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def app(m: T.Any, v: T.Any) -> _Var:  #295 (line in Coconut source)
    """
    (#>), app :: Reifies s W => BVar s (mat m n) -> BVar s (vec n) -> BVar s (vec m)
    -- m @ v
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.app(x, y), lambda d: (_L.outer(d, y), _L.tr(x) @ d)), m, v)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #295 (line in Coconut source)


mXv = app  #303 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def vXm(v: T.Any, m: T.Any) -> _Var:  #306 (line in Coconut source)
    """
    vXm :: Reifies s W => BVar s (vec m) -> BVar s (mat m n) -> BVar s (vec n)
    -- v @ m
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.vXm(x, y), lambda d: (y @ d, _L.outer(x, d))), v, m)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vXm)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def dot(v: T.Any, w: T.Any) -> _Var:  #314 (line in Coconut source)
    """
    (<.>), dot :: Reifies s W => BVar s (vec n) -> BVar s (vec n) -> BVar s field
    -- v @ w
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.dot(x, y), lambda d: (y * d, x * d)), v, w)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def product_of(x: T.Any, y: T.Any) -> _Var:  #322 (line in Coconut source)
    """x @ y, where at least one of them is a variable."""  #323 (line in Coconut source)
    return _coconut_tail_call_of(_product(value(x), value(y)))(x, y)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product_of)  #322 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def _product(x: T.Any, y: T.Any) -> _coconut.typing.Callable[[T.Any, T.Any], _Var]:  #327 (line in Coconut source)
        """Which product two values have."""  #327 (line in Coconut source)

        _coconut_case_item_0 = x  #330 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #330 (line in Coconut source)
        _coconut_case_item_1 = y  #330 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #330 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #330 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #330 (line in Coconut source)
            return dot  #330 (line in Coconut source)
        _coconut_case_item_2 = x  #331 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #331 (line in Coconut source)
        _coconut_case_item_3 = y  #331 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_2)  #331 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_3)  #331 (line in Coconut source)
            return app  #331 (line in Coconut source)
        _coconut_case_item_4 = x  #332 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #332 (line in Coconut source)
        _coconut_case_item_5 = y  #332 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #332 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_4)  #332 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_5)  #332 (line in Coconut source)
            return vXm  #332 (line in Coconut source)
        _coconut_case_item_6 = x  #333 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #333 (line in Coconut source)
        _coconut_case_item_7 = y  #333 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #333 (line in Coconut source)
        if _coconut.bool():  #333 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_6)  #333 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_7)  #333 (line in Coconut source)
            return mXm  #333 (line in Coconut source)
        _coconut_case_x_0 = _coconut_case_y_0 = _coconut_sentinel  #334 (line in Coconut source)
        return error(f"there's no product x @ y of {_coconut_case_x_0!r} and {_coconut_case_y_0!r}")  #334 (line in Coconut source)


else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": '_coconut.typing.Callable[[T.Any, T.Any], _Var]'})  #327 (line in Coconut source)
    def _product(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
        """Which product two values have."""  #327 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        if not _coconut_match_check_0:  #330 (line in Coconut source)
            if _coconut_match_args_len == 2:  #330 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], Vector)) and ((isinstance)(_coconut_match_args[1], Vector)):  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_0 = True  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)

                return dot  #330 (line in Coconut source)

        if not _coconut_match_check_0:  #331 (line in Coconut source)
            if _coconut_match_args_len == 2:  #331 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], Matrix)) and ((isinstance)(_coconut_match_args[1], Vector)):  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_0 = True  #331 (line in Coconut source)
            if _coconut_match_check_0:  #331 (line in Coconut source)

                return app  #331 (line in Coconut source)

        if not _coconut_match_check_0:  #332 (line in Coconut source)
            if _coconut_match_args_len == 2:  #332 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], Vector)) and ((isinstance)(_coconut_match_args[1], Matrix)):  #332 (line in Coconut source)
                    if not _coconut_match_kwargs:  #332 (line in Coconut source)
                        _coconut_match_check_0 = True  #332 (line in Coconut source)
            if _coconut_match_check_0:  #332 (line in Coconut source)

                return vXm  #332 (line in Coconut source)

        if not _coconut_match_check_0:  #333 (line in Coconut source)
            if _coconut_match_args_len == 2:  #333 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], Matrix)) and ((isinstance)(_coconut_match_args[1], Matrix)):  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_0 = True  #333 (line in Coconut source)
            if _coconut_match_check_0:  #333 (line in Coconut source)

                return mXm  #333 (line in Coconut source)

        if not _coconut_match_check_0:  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #334 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #334 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #334 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_0 = True  #334 (line in Coconut source)
            if _coconut_match_check_0:  #334 (line in Coconut source)
                x = _coconut_match_set_name_x  #334 (line in Coconut source)
                y = _coconut_match_set_name_y  #334 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"there's no product x @ y of {x!r} and {y!r}")  #334 (line in Coconut source)



        if _coconut_match_check_0 is False:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _product', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




@_coconut_tco  #337 (line in Coconut source)
def cross(v: T.Any, w: T.Any) -> _Var:  #337 (line in Coconut source)
    """
    cross :: Reifies s W => BVar s (vec 3) -> BVar s (vec 3) -> BVar s (vec 3)
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.cross(x, y), lambda d: (_L.cross(y, d), _L.cross(d, x))), v, w)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cross)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def outer(v: T.Any, w: T.Any) -> _Var:  #344 (line in Coconut source)
    """
    outer :: Reifies s W => BVar s (vec n) -> BVar s (vec m) -> BVar s (mat n m)
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_step2)(lambda x, y: (_L.outer(x, y), lambda d: (d @ y, _L.tr(d) @ x)), v, w)  #348 (line in Coconut source)


# Decompositions. What's made from a Herm has a symmetric gradient by it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer)  #344 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def sym(m: T.Any) -> _Var:  #354 (line in Coconut source)
    """
    sym :: Reifies s W => BVar s (Sq n) -> BVar s (Sym n)
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.sym(x), lambda d: _L.unSym(_L.sym(_L.unSym(d)))), m)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def unSym(h: T.Any) -> _Var:  #361 (line in Coconut source)
    """
    unSym :: Reifies s W => BVar s (Sym n) -> BVar s (Sq n)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.unSym(x), _L.sym), h)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unSym)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def mTm(m: T.Any) -> _Var:  #368 (line in Coconut source)
    """
    mTm :: Reifies s W => BVar s (L m n) -> BVar s (Sym n)
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.mTm(x), lambda d: x @ _L.unSym(d) * 2), m)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mTm)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def singularValues(m: T.Any) -> _Var:  #375 (line in Coconut source)
    """
    svd :: Reifies s W => BVar s (L m n) -> BVar s (R n)
    -- the gradient isn't right if there are some that are the same
    """  #379 (line in Coconut source)
    def _coconut_where_singular_0(x: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #381 (line in Coconut source)
        u, s, v = _L.svd(x)  #382 (line in Coconut source)
        return (s, lambda d: u @ _L.diagRect(0.0, d, *_L.size(x)) @ _L.tr(v))  #383 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_singular_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #381 (line in Coconut source)


    return _coconut_tail_call_of(_step)(_coconut_where_singular_0, m)  #380 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(singularValues)  #375 (line in Coconut source)


def svd(m: T.Any) -> (_coconut.typing.Tuple[_Var, _Var, _Var]):  #386 (line in Coconut source)
    """
    svd_ :: Reifies s W => BVar s (L m n) -> (BVar s (L m m), BVar s (R n), BVar s (L n n))
    -- only the singular values have a gradient; it's an error to need one of the others
    """  #390 (line in Coconut source)
    def _coconut_where_back_0(x: T.Any, d: T.Any) -> T.Any:  #392 (line in Coconut source)
        u, _, v = _L.svd(x)  #393 (line in Coconut source)
        du, ds, dv = d  #394 (line in Coconut source)
        if _L.norm_0(du) or _L.norm_0(dv):  #395 (line in Coconut source)
            raise ValueError("svd: there's no gradient by the unitary matrices")  #396 (line in Coconut source)
        return u @ _L.diagRect(0.0, ds, *_L.size(x)) @ _L.tr(v)  #397 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_back_0, None, lambda: {"T": lambda: T})  #392 (line in Coconut source)


    _coconut_where_found_0 = _step(lambda x: (_L.svd(x), _coconut_partial(_coconut_where_back_0, x)), m)  #399 (line in Coconut source)


    return (_coconut_where_found_0[0], _coconut_where_found_0[1], _coconut_where_found_0[2])  #391 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(svd)  #386 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def _by_eigen(  #402 (line in Coconut source)
    values: Vector[float],  #403 (line in Coconut source)
    v: Matrix[float],  #404 (line in Coconut source)
    dv: Matrix[float],  #405 (line in Coconut source)
    dl: Vector[float]  #406 (line in Coconut source)
    ) -> Herm[float]:  #407 (line in Coconut source)
    """The gradient by a matrix, from those by its eigenvectors and its eigenvalues."""  #408 (line in Coconut source)
    _coconut_where_n_0 = len(values)  #410 (line in Coconut source)
    _coconut_where_apart_0 = _L.build((_coconut_where_n_0, _coconut_where_n_0), lambda i, j: (  #411 (line in Coconut source)
        0.0 if values[i] == values[j] else 1 / (values[j] - values[i])))  #412 (line in Coconut source)


    return _coconut_tail_call_of(_L.sym)(v @ (_L.diag(dl) + _coconut_where_apart_0 * (_L.tr(v) @ dv)) @ _L.tr(v))  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_eigen)  #402 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def eigSH(h: T.Any) -> (_coconut.typing.Tuple[_Var, _Var]):  #416 (line in Coconut source)
    """
    eigensystem :: Reifies s W => BVar s (Sym n) -> (BVar s (R n), BVar s (L n n))
    -- the eigenvalues, and the eigenvectors as columns
    """  #420 (line in Coconut source)
    def _coconut_where_eigen_0(x: Herm[float]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #422 (line in Coconut source)
        values, v = _L.eigSH(x)  #423 (line in Coconut source)
        @_coconut_tco  #424 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #424 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)
            if TYPE_CHECKING:  #424 (line in Coconut source)
                _coconut_match_set_name_dl = _coconut.unmatched  #424 (line in Coconut source)
                _coconut_match_set_name_dv = _coconut.unmatched  #424 (line in Coconut source)
                dl = _coconut.unmatched  #424 (line in Coconut source)
                dv = _coconut.unmatched  #424 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #424 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((dl, dv))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #424 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #424 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((dl, dv))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
            _coconut_match_set_name_dl = _coconut_match_temp_5[0]  #424 (line in Coconut source)
            _coconut_match_set_name_dv = _coconut_match_temp_5[1]  #424 (line in Coconut source)
            if _coconut_match_kwargs:  #424 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((dl, dv))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
            dl = _coconut_match_set_name_dl  #424 (line in Coconut source)
            dv = _coconut_match_set_name_dv  #424 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #424 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((dl, dv))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)
            return _coconut_tail_call_of(_by_eigen)(values, v, dv, dl)  #424 (line in Coconut source)

        return ((values, v), (_coconut_lambda_3))  #424 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_eigen_0, None, lambda: {"Herm": lambda: Herm, "float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #422 (line in Coconut source)


    return _coconut_tail_call_of(_pair)(_step(_coconut_where_eigen_0, h))  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigSH)  #416 (line in Coconut source)


eigensystem = eigSH  #427 (line in Coconut source)


def eigenvaluesSH(h: T.Any) -> _Var:  #430 (line in Coconut source)
    """
    eigenvalues :: Reifies s W => BVar s (Sym n) -> BVar s (R n)
    """  #433 (line in Coconut source)
    return eigSH(h)[0]  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigenvaluesSH)  #430 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def chol(h: T.Any) -> _Var:  #437 (line in Coconut source)
    """
    chol :: Reifies s W => BVar s (Sym n) -> BVar s (Sq n)
    """  #440 (line in Coconut source)
    def _coconut_where_cholesky_0(x: Herm[float]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #442 (line in Coconut source)
        c = _L.chol(x)  #443 (line in Coconut source)
        back = _L.inv(c)  #444 (line in Coconut source)
        half = _L.build(  #445 (line in Coconut source)
            _L.size(c), lambda i, j: 1.0 if i > j else 0.5 if i == j else 0.0)  #446 (line in Coconut source)
        return (c, lambda d: _L.sym(back @ (half * (c @ _L.tr(d))) @ _L.tr(back)))  #448 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_cholesky_0, None, lambda: {"Herm": lambda: Herm, "float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #442 (line in Coconut source)


    return _coconut_tail_call_of(_step)(_coconut_where_cholesky_0, h)  #441 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(chol)  #437 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def det(m: T.Any) -> _Var:  #451 (line in Coconut source)
    """
    det :: Reifies s W => BVar s (mat n n) -> BVar s field
    """  #454 (line in Coconut source)
    def _coconut_where_determinant_0(x: Matrix[float]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #456 (line in Coconut source)
        y = _L.det(x)  #457 (line in Coconut source)
        return (y, lambda d: _L.tr(_L.inv(x)) * (d * y))  #458 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_determinant_0, None, lambda: {"Matrix": lambda: Matrix, "float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #456 (line in Coconut source)


    return _coconut_tail_call_of(_step)(_coconut_where_determinant_0, m)  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(det)  #451 (line in Coconut source)


def invlndet(m: T.Any) -> (_coconut.typing.Tuple[_Var, (_coconut.typing.Tuple[_Var, _Var])]):  #461 (line in Coconut source)
    """
    invlndet :: Reifies s W => BVar s (mat n n) -> (BVar s (mat n n), (BVar s field, BVar s field))
    """  #464 (line in Coconut source)
    def _coconut_where_inverse_0(x: Matrix[float]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #466 (line in Coconut source)
        i, (l, s) = _L.invlndet(x)  #467 (line in Coconut source)
        t = _L.tr(i)  #468 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #469 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #469 (line in Coconut source)
            if TYPE_CHECKING:  #469 (line in Coconut source)
                _coconut_match_set_name_di = _coconut.unmatched  #469 (line in Coconut source)
                _coconut_match_set_name_dl = _coconut.unmatched  #469 (line in Coconut source)
                di = _coconut.unmatched  #469 (line in Coconut source)
                dl = _coconut.unmatched  #469 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #469 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #469 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #469 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((di, dl, _))', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #469 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #469 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((di, dl, _))', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)
            _coconut_match_set_name_di = _coconut_match_temp_6[0]  #469 (line in Coconut source)
            _coconut_match_set_name_dl = _coconut_match_temp_6[1]  #469 (line in Coconut source)
            if _coconut_match_kwargs:  #469 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((di, dl, _))', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)
            di = _coconut_match_set_name_di  #469 (line in Coconut source)
            dl = _coconut_match_set_name_dl  #469 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #469 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((di, dl, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #469 (line in Coconut source)
            return t * dl - t @ di @ t  #469 (line in Coconut source)

        return ((i, l, s), (_coconut_lambda_4))  #469 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_inverse_0, None, lambda: {"Matrix": lambda: Matrix, "float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #466 (line in Coconut source)


    _coconut_where_found_1 = _step(_coconut_where_inverse_0, m)  #471 (line in Coconut source)


    return (_coconut_where_found_1[0], (_coconut_where_found_1[1], _coconut_where_found_1[2]))  #465 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(invlndet)  #461 (line in Coconut source)


def lndet(m: T.Any) -> _Var:  #474 (line in Coconut source)
    """
    lndet :: Reifies s W => BVar s (mat n n) -> BVar s field
    -- the logarithm of the determinant's magnitude
    """  #478 (line in Coconut source)
    return invlndet(m)[1][0]  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lndet)  #474 (line in Coconut source)


def inv(m: T.Any) -> _Var:  #482 (line in Coconut source)
    """
    inv :: Reifies s W => BVar s (mat n n) -> BVar s (mat n n)
    """  #485 (line in Coconut source)
    return invlndet(m)[0]  #486 (line in Coconut source)


# Norms and statistics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv)  #482 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def norm_0(v: T.Any) -> _Var:  #492 (line in Coconut source)
    """
    norm_0 :: Reifies s W => BVar s a -> BVar s R
    -- it doesn't change with a small change, so its gradient is zero
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.norm_0(x), const(x * 0)), v)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_0)  #492 (line in Coconut source)


def _where(chosen: bool, d: T.Any, xs: T.Any) -> T.Any:  #500 (line in Coconut source)
    return signum(xs) * d if chosen else xs * 0  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_where)  #500 (line in Coconut source)


if TYPE_CHECKING:  #504 (line in Coconut source)
    def _norm_1(x: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #504 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #506 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #506 (line in Coconut source)
            _coconut_case_x_1 = x  #506 (line in Coconut source)
            _coconut_where_n_1 = _L.norm_1(_coconut_case_x_1)  #509 (line in Coconut source)
            return (_coconut_where_n_1, lambda d: _L.fromColumns([  #506 (line in Coconut source)
                _where(_L.norm_1(col) == _coconut_where_n_1, d, col) for col in _L.toColumns(_coconut_case_x_1)]))  #507 (line in Coconut source)

        return (_L.norm_1(x), lambda d: signum(x) * d)  #510 (line in Coconut source)


else:  #504 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])])'})  #504 (line in Coconut source)
    def _norm_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #504 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #504 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #504 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #504 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #504 (line in Coconut source)
        if not _coconut_match_check_1:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #506 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Matrix):  #506 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #506 (line in Coconut source)
                    if not _coconut_match_kwargs:  #506 (line in Coconut source)
                        _coconut_match_check_1 = True  #506 (line in Coconut source)
            if _coconut_match_check_1:  #506 (line in Coconut source)
                x = _coconut_match_set_name_x  #506 (line in Coconut source)

                _coconut_where_n_1 = _L.norm_1(x)  #509 (line in Coconut source)
                return (_coconut_where_n_1, lambda d: _L.fromColumns([  #506 (line in Coconut source)
                    _where(_L.norm_1(col) == _coconut_where_n_1, d, col) for col in _L.toColumns(x)]))  #507 (line in Coconut source)


        if not _coconut_match_check_1:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #510 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_1 = True  #510 (line in Coconut source)
            if _coconut_match_check_1:  #510 (line in Coconut source)
                x = _coconut_match_set_name_x  #510 (line in Coconut source)

                return (_L.norm_1(x), lambda d: signum(x) * d)  #510 (line in Coconut source)



        if _coconut_match_check_1 is False:  #504 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _norm_1', _coconut_match_args, _coconut_match_kwargs)  #504 (line in Coconut source)




@_coconut_tco  #513 (line in Coconut source)
def norm_1(v: T.Any) -> _Var:  #513 (line in Coconut source)
    """
    norm_1V :: Reifies s W => BVar s (R n) -> BVar s R
    norm_1M :: Reifies s W => BVar s (L n m) -> BVar s R
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(_step)(_norm_1, v)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_1)  #513 (line in Coconut source)


if TYPE_CHECKING:  #521 (line in Coconut source)
    def _norm_2(x: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #521 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #523 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #523 (line in Coconut source)
            _coconut_case_x_2 = x  #523 (line in Coconut source)
            u, s, v = _L.svd(_coconut_case_x_2)  #524 (line in Coconut source)
            return (s[0], lambda d: _L.outer(_L.toColumns(u)[0] * d, _L.toColumns(v)[0]))  #525 (line in Coconut source)
        n = _L.norm_2(x)  #527 (line in Coconut source)
        return (n, lambda d: x * (d / n if n else 0.0))  #528 (line in Coconut source)


else:  #521 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])])'})  #521 (line in Coconut source)
    def _norm_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #521 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #521 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #521 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #521 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #521 (line in Coconut source)
        if not _coconut_match_check_2:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #523 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Matrix):  #523 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #523 (line in Coconut source)
                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                        _coconut_match_check_2 = True  #523 (line in Coconut source)
            if _coconut_match_check_2:  #523 (line in Coconut source)
                x = _coconut_match_set_name_x  #523 (line in Coconut source)

                u, s, v = _L.svd(x)  #524 (line in Coconut source)
                return (s[0], lambda d: _L.outer(_L.toColumns(u)[0] * d, _L.toColumns(v)[0]))  #525 (line in Coconut source)

        if not _coconut_match_check_2:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #526 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_2 = True  #526 (line in Coconut source)
            if _coconut_match_check_2:  #526 (line in Coconut source)
                x = _coconut_match_set_name_x  #526 (line in Coconut source)

                n = _L.norm_2(x)  #527 (line in Coconut source)
                return (n, lambda d: x * (d / n if n else 0.0))  #528 (line in Coconut source)



        if _coconut_match_check_2 is False:  #521 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _norm_2', _coconut_match_args, _coconut_match_kwargs)  #521 (line in Coconut source)




@_coconut_tco  #531 (line in Coconut source)
def norm_2(v: T.Any) -> _Var:  #531 (line in Coconut source)
    """
    norm_2V :: Reifies s W => BVar s (R n) -> BVar s R
    norm_2M :: Reifies s W => BVar s (L n m) -> BVar s R
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(_step)(_norm_2, v)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_2)  #531 (line in Coconut source)


if TYPE_CHECKING:  #539 (line in Coconut source)
    def _norm_Inf(x: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #539 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(Matrix, _coconut.typing.cast(Matrix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #541 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #541 (line in Coconut source)
            _coconut_case_x_3 = x  #541 (line in Coconut source)
            _coconut_where_n_2 = _L.norm_Inf(_coconut_case_x_3)  #544 (line in Coconut source)
            return (_coconut_where_n_2, lambda d: _L.fromRows([  #541 (line in Coconut source)
                _where(_L.norm_1(row) == _coconut_where_n_2, d, row) for row in _L.toRows(_coconut_case_x_3)]))  #542 (line in Coconut source)

        _coconut_where_n_3 = _L.norm_Inf(x)  #546 (line in Coconut source)


        return (_coconut_where_n_3, lambda d: Vector((_where(abs(y) == _coconut_where_n_3, d, y) for y in x)))  #545 (line in Coconut source)

else:  #539 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])])'})  #539 (line in Coconut source)
    def _norm_Inf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #539 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #539 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #539 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #539 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #539 (line in Coconut source)
        if not _coconut_match_check_3:  #541 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #541 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #541 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #541 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Matrix):  #541 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #541 (line in Coconut source)
                    if not _coconut_match_kwargs:  #541 (line in Coconut source)
                        _coconut_match_check_3 = True  #541 (line in Coconut source)
            if _coconut_match_check_3:  #541 (line in Coconut source)
                x = _coconut_match_set_name_x  #541 (line in Coconut source)

                _coconut_where_n_2 = _L.norm_Inf(x)  #544 (line in Coconut source)
                return (_coconut_where_n_2, lambda d: _L.fromRows([  #541 (line in Coconut source)
                    _where(_L.norm_1(row) == _coconut_where_n_2, d, row) for row in _L.toRows(x)]))  #542 (line in Coconut source)


        if not _coconut_match_check_3:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #545 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #545 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #545 (line in Coconut source)
                if not _coconut_match_kwargs:  #545 (line in Coconut source)
                    _coconut_match_check_3 = True  #545 (line in Coconut source)
            if _coconut_match_check_3:  #545 (line in Coconut source)
                x = _coconut_match_set_name_x  #545 (line in Coconut source)

                _coconut_where_n_3 = _L.norm_Inf(x)  #546 (line in Coconut source)


                return (_coconut_where_n_3, lambda d: Vector((_where(abs(y) == _coconut_where_n_3, d, y) for y in x)))  #545 (line in Coconut source)


        if _coconut_match_check_3 is False:  #539 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _norm_Inf', _coconut_match_args, _coconut_match_kwargs)  #539 (line in Coconut source)




@_coconut_tco  #549 (line in Coconut source)
def norm_Inf(v: T.Any) -> _Var:  #549 (line in Coconut source)
    """
    norm_InfV :: Reifies s W => BVar s (R n) -> BVar s R
    norm_InfM :: Reifies s W => BVar s (L n m) -> BVar s R
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(_step)(_norm_Inf, v)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_Inf)  #549 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def mean(v: T.Any) -> _Var:  #557 (line in Coconut source)
    """
    mean :: Reifies s W => BVar s (R n) -> BVar s R
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(_step)(lambda x: (_L.sumElements(x) / len(x), lambda d: _like(x, d / len(x))), v)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #557 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def meanCov(m: T.Any) -> (_coconut.typing.Tuple[_Var, _Var]):  #564 (line in Coconut source)
    """
    meanCov :: Reifies s W => BVar s (L m n) -> (BVar s (R n), BVar s (Sym n))
    -- the mean and the covariance matrix of the rows
    """  #568 (line in Coconut source)
    def _coconut_where_statistics_0(x: Matrix[float]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #570 (line in Coconut source)
        n = _L.rows(x)  #571 (line in Coconut source)
        means, covariance = _L.meanCov(x)  #572 (line in Coconut source)
        away = x - _L.fromRows([means,] * n)  #573 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #574 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #574 (line in Coconut source)
            if TYPE_CHECKING:  #574 (line in Coconut source)
                _coconut_match_set_name_dm = _coconut.unmatched  #574 (line in Coconut source)
                _coconut_match_set_name_dc = _coconut.unmatched  #574 (line in Coconut source)
                dm = _coconut.unmatched  #574 (line in Coconut source)
                dc = _coconut.unmatched  #574 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #574 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #574 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((dm, dc))', _coconut_match_args, _coconut_match_kwargs)  #574 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #574 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #574 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((dm, dc))', _coconut_match_args, _coconut_match_kwargs)  #574 (line in Coconut source)
            _coconut_match_set_name_dm = _coconut_match_temp_13[0]  #574 (line in Coconut source)
            _coconut_match_set_name_dc = _coconut_match_temp_13[1]  #574 (line in Coconut source)
            if _coconut_match_kwargs:  #574 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((dm, dc))', _coconut_match_args, _coconut_match_kwargs)  #574 (line in Coconut source)
            dm = _coconut_match_set_name_dm  #574 (line in Coconut source)
            dc = _coconut_match_set_name_dc  #574 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #574 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((dm, dc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #574 (line in Coconut source)
            return (_L.fromRows([dm / n,] * n) + away @ _L.unSym(dc) * (2 / (n - 1)))  #575 (line in Coconut source)

        return ((means, covariance), (_coconut_lambda_5))  #574 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_statistics_0, None, lambda: {"Matrix": lambda: Matrix, "float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #570 (line in Coconut source)


    return _coconut_tail_call_of(_pair)(_step(_coconut_where_statistics_0, m))  #569 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanCov)  #564 (line in Coconut source)


def meanL(m: T.Any) -> _Var:  #579 (line in Coconut source)
    """
    meanL :: Reifies s W => BVar s (L m n) -> BVar s (R n)
    """  #582 (line in Coconut source)
    return meanCov(m)[0]  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanL)  #579 (line in Coconut source)


def cov(m: T.Any) -> _Var:  #586 (line in Coconut source)
    """
    cov :: Reifies s W => BVar s (L m n) -> BVar s (Sym n)
    """  #589 (line in Coconut source)
    return meanCov(m)[1]  #590 (line in Coconut source)


# Functions of each element:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cov)  #586 (line in Coconut source)


def _mapped(func: _coconut.typing.Callable[[_Var], T.Any], x: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], T.Any])]):  #596 (line in Coconut source)
    _coconut_where_found_2 = fmap(_coconut_partial(backprop, func), x)  #598 (line in Coconut source)


    return (_L.cmap(_coconut.operator.itemgetter((0)), _coconut_where_found_2), lambda d: d * _L.cmap(_coconut.operator.itemgetter((1)), _coconut_where_found_2))  #597 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #596 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def cmap(func: _coconut.typing.Callable[[_Var], T.Any], v: T.Any) -> _Var:  #601 (line in Coconut source)
    """
    vmap', dvmap :: Reifies s W => (forall s'. BVar s' field -> BVar s' field) -> BVar s (vec n) -> BVar s (vec n)
    mmap', dmmap :: Reifies s W => (forall s'. BVar s' field -> BVar s' field) -> BVar s (mat n m) -> BVar s (mat n m)
    -- for a function that uses other variables, see prelude.Numeric.Backprop.Prelude's fmap
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(_step)(_coconut_partial(_mapped, func), v)  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmap)  #601 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def zipVectorWith(func: _coconut.typing.Callable[[_Var, _Var], T.Any], v: T.Any, w: T.Any) -> _Var:  #610 (line in Coconut source)
    """
    zipWithVector' :: Reifies s W => (forall s'. BVar s' field -> BVar s' field -> BVar s' field) -> BVar s (vec n) -> BVar s (vec n) -> BVar s (vec n)
    """  #613 (line in Coconut source)
    def _coconut_where_zipped_0(x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])])]):  #615 (line in Coconut source)
        found = [backprop2(func, a, b) for a, b in zip(x, y)]  #616 (line in Coconut source)
        by_x = Vector((dx for _, (dx, _) in found))  #617 (line in Coconut source)
        by_y = Vector((dy for _, (_, dy) in found))  #618 (line in Coconut source)
        return (Vector((z for z, _ in found)), lambda d: (d * by_x, d * by_y))  #619 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_zipped_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #615 (line in Coconut source)


    return _coconut_tail_call_of(_step2)(_coconut_where_zipped_0, v, w)  #614 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipVectorWith)  #610 (line in Coconut source)


__all__ = [  #622 (line in Coconut source)
    "app",  #623 (line in Coconut source)
    "asColumn",  #624 (line in Coconut source)
    "asRow",  #625 (line in Coconut source)
    "chol",  #626 (line in Coconut source)
    "cmap",  #627 (line in Coconut source)
    "cov",  #628 (line in Coconut source)
    "cross",  #629 (line in Coconut source)
    "det",  #630 (line in Coconut source)
    "diag",  #631 (line in Coconut source)
    "diagRect",  #632 (line in Coconut source)
    "dot",  #633 (line in Coconut source)
    "eigensystem",  #634 (line in Coconut source)
    "eigenvaluesSH",  #635 (line in Coconut source)
    "eigSH",  #636 (line in Coconut source)
    "flatten_",  #637 (line in Coconut source)
    "fromColumns",  #638 (line in Coconut source)
    "fromRows",  #639 (line in Coconut source)
    "headTail",  #640 (line in Coconut source)
    "inv",  #641 (line in Coconut source)
    "invlndet",  #642 (line in Coconut source)
    "konst",  #643 (line in Coconut source)
    "linspace",  #644 (line in Coconut source)
    "lndet",  #645 (line in Coconut source)
    "matrix",  #646 (line in Coconut source)
    "mean",  #647 (line in Coconut source)
    "meanCov",  #648 (line in Coconut source)
    "meanL",  #649 (line in Coconut source)
    "mTm",  #650 (line in Coconut source)
    "mul",  #651 (line in Coconut source)
    "mXm",  #652 (line in Coconut source)
    "mXv",  #653 (line in Coconut source)
    "norm_0",  #654 (line in Coconut source)
    "norm_1",  #655 (line in Coconut source)
    "norm_2",  #656 (line in Coconut source)
    "norm_Inf",  #657 (line in Coconut source)
    "outer",  #658 (line in Coconut source)
    "product_of",  #659 (line in Coconut source)
    "singularValues",  #660 (line in Coconut source)
    "split",  #661 (line in Coconut source)
    "splitCols",  #662 (line in Coconut source)
    "splitRows",  #663 (line in Coconut source)
    "sumElements",  #664 (line in Coconut source)
    "svd",  #665 (line in Coconut source)
    "sym",  #666 (line in Coconut source)
    "takeDiag",  #667 (line in Coconut source)
    "toColumns",  #668 (line in Coconut source)
    "toRows",  #669 (line in Coconut source)
    "tr",  #670 (line in Coconut source)
    "unSym",  #671 (line in Coconut source)
    "vector",  #672 (line in Coconut source)
    "vjoin",  #673 (line in Coconut source)
    "vXm",  #674 (line in Coconut source)
    "zipVectorWith", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U3d_U3d_U3d"]  #675 (line in Coconut source)
