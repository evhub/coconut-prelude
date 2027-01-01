#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ed13c7e

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Numeric/Backprop/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Backprop: gradients of functions of anything (the backprop package).

Where Numeric.AD's functions are of numbers, these are of a record of matrices,
a list, a pair, or whatever else holds numbers, and the gradient has the same type:

    from prelude.Numeric.Backprop import backprop, gradBP
    data Line(slope: float, start: float)

    def loss(line) = sum((line.slope * x + line.start - y) ** 2 for x, y in [(1, 3), (2, 5)])

    gradBP(loss, Line(0.0, 0.0))                 # Line(-26.0, -16.0)
    backprop(line => line.slope * 2, Line(3.0, 0.0))  # (6.0, Line(2.0, 0.0))

The function gets a BVar. A field of one, or an element of it, is another, and so is what
arithmetic, Haskell's numeric functions (exp, sin, …), and those in
Numeric.Backprop.Prelude make from them. A function that doesn't know about
BVars, such as the product of a matrix and a vector, needs an Op, which says how to go back:

    from prelude.Numeric.Backprop import liftOp2, op2
    dotOp = op2((xs, ys) => (
        sum(map((*), xs, ys)), d => ([d * y for y in ys], [d * x for x in xs])
    ))
    gradBP(xs => liftOp2(dotOp, xs, xs), [1.0, 2.0])  # [2.0, 4.0]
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.types import error  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #30 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #30 (line in Coconut source)
from prelude.Numeric.Backprop.Class import add  #31 (line in Coconut source)
from prelude.Numeric.Backprop.Class import NumBP  #31 (line in Coconut source)
from prelude.Numeric.Backprop.Class import one  #31 (line in Coconut source)
from prelude.Numeric.Backprop.Class import zero  #31 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import auto  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import backpropWithN  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import BVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import coerceVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import collectVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import constVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import joinBV  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import liftOp  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import liftOp1  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import liftOp2  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import liftOp3  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import overVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import previewVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import sequenceVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import setVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import splitBV  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import toListOfVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import viewVar  #32 (line in Coconut source)
from prelude.Numeric.Backprop.Op import evalOp  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import gradOp  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import gradOpWith  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import idOp  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import noGrad  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import noGrad1  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import Op  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op0  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op1  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op2  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op3  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opCoerce  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opConst  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opIso  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opIso2  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opIso3  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opIsoN  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opLens  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opTup  #52 (line in Coconut source)
from prelude.Numeric.Backprop.Op import runOp  #52 (line in Coconut source)


# With any number of arguments, whose variables the function gets as a list:


def backpropN(  #79 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[BVar[T.Any]]], T.Any],  #80 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]) -> (  #81 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #82 (line in Coconut source)
    """
    backpropN ::
        Backprop b => (forall s. Reifies s W => Rec (BVar s) as -> BVar s b) -> Rec Identity as
            -> (b, Rec Identity as)
    -- the result, and its gradients by the arguments
    """  #88 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_gradient_0 = backpropWithN(func, xs)  #90 (line in Coconut source)


    return (_coconut_where_y_0, _coconut_where_gradient_0(one(_coconut_where_y_0)))  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpropN)  #79 (line in Coconut source)


def gradBPN(func: _coconut.typing.Callable[[T.List[BVar[T.Any]]], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #93 (line in Coconut source)
    """
    gradBPN ::
        Backprop b =>
            (forall s. Reifies s W => Rec (BVar s) as -> BVar s b) -> Rec Identity as -> Rec Identity as
    """  #98 (line in Coconut source)
    return backpropN(func, xs)[1]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradBPN)  #93 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def evalBPN(func: _coconut.typing.Callable[[T.List[BVar[T.Any]]], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #102 (line in Coconut source)
    """
    evalBPN :: (forall s. Reifies s W => Rec (BVar s) as -> BVar s b) -> Rec Identity as -> b
    -- only the result, without recording what it's computed from
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of((evalBP0))(  #107 (line in Coconut source)
        (func)(  #111 (line in Coconut source)
        (list)(  #110 (line in Coconut source)
        (map)(constVar, xs))))  #109 (line in Coconut source)


# With one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalBPN)  #102 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)

def backprop(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_0]], T.Any], x: _coconut_typevar_A_0) -> (_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0]):  #119 (line in Coconut source)
    """
    backprop ::
        (Backprop a, Backprop b) => (forall s. Reifies s W => BVar s a -> BVar s b) -> a -> (b, a)
    """  #123 (line in Coconut source)
    _coconut_where_y_1, [_coconut_where_gradient_1] = backpropN(lambda vs: func(*vs), [x,])  #125 (line in Coconut source)


    return (_coconut_where_y_1, _coconut_where_gradient_1)  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backprop)  #119 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #128 (line in Coconut source)

def backpropWith(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_1]], T.Any], x: _coconut_typevar_A_1) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], _coconut_typevar_A_1])]):  #128 (line in Coconut source)
    """
    backpropWith ::
        Backprop a => (forall s. Reifies s W => BVar s a -> BVar s b) -> a -> (b, b -> a)
    -- the gradient is a function of the gradient of something else by the result
    """  #133 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_gradient_2 = backpropWithN(lambda vs: func(*vs), [x,])  #135 (line in Coconut source)


    return (_coconut_where_y_2, lambda d: _coconut_where_gradient_2(d)[0])  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpropWith)  #128 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #138 (line in Coconut source)

def gradBP(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_2]], T.Any], x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #138 (line in Coconut source)
    """
    gradBP :: (Backprop a, Backprop b) => (forall s. Reifies s W => BVar s a -> BVar s b) -> a -> a
    """  #141 (line in Coconut source)
    return backprop(func, x)[1]  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradBP)  #138 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def evalBP(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_3]], T.Any], x: _coconut_typevar_A_3) -> T.Any:  #145 (line in Coconut source)
    """
    evalBP :: (forall s. Reifies s W => BVar s a -> BVar s b) -> a -> b
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(evalBP0)(func(constVar(x)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalBP)  #145 (line in Coconut source)


def evalBP0(v: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    evalBP0 :: (forall s. Reifies s W => BVar s a) -> a
    """  #155 (line in Coconut source)
    return joinBV(v).primal  #156 (line in Coconut source)


# With two:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalBP0)  #152 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #162 (line in Coconut source)

def backprop2(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_4], BVar[_coconut_typevar_B_0]], T.Any], x: _coconut_typevar_A_4, y: _coconut_typevar_B_0) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_0])]):  #162 (line in Coconut source)
    """
    backprop2 ::
        (Backprop a, Backprop b, Backprop c) =>
            (forall s. Reifies s W => BVar s a -> BVar s b -> BVar s c) -> a -> b -> (c, (a, b))
    """  #167 (line in Coconut source)
    _coconut_where_z_0, [_coconut_where_dx_0, _coconut_where_dy_0] = backpropN(lambda vs: func(*vs), [x, y])  #169 (line in Coconut source)


    return (_coconut_where_z_0, (_coconut_where_dx_0, _coconut_where_dy_0))  #168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backprop2)  #162 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #172 (line in Coconut source)

def backpropWith2(  #172 (line in Coconut source)
    func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_5], BVar[_coconut_typevar_B_1]], T.Any],  #173 (line in Coconut source)
    x: _coconut_typevar_A_5,  #174 (line in Coconut source)
    y: _coconut_typevar_B_1) -> (  #175 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, (_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_1])])]):  #176 (line in Coconut source)
    """
    backpropWith2 ::
        (Backprop a, Backprop b) =>
            (forall s. Reifies s W => BVar s a -> BVar s b -> BVar s c) -> a -> b -> (c, c -> (a, b))
    """  #181 (line in Coconut source)
    _coconut_where_z_1, _coconut_where_gradient_3 = backpropWithN(lambda vs: func(*vs), [x, y])  #183 (line in Coconut source)


    return (_coconut_where_z_1, lambda d: T.cast(T.Any, tuple(_coconut_where_gradient_3(d))))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpropWith2)  #172 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #186 (line in Coconut source)

def gradBP2(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_6], BVar[_coconut_typevar_B_2]], T.Any], x: _coconut_typevar_A_6, y: _coconut_typevar_B_2) -> (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_2]):  #186 (line in Coconut source)
    """
    gradBP2 ::
        (Backprop a, Backprop b, Backprop c) =>
            (forall s. Reifies s W => BVar s a -> BVar s b -> BVar s c) -> a -> b -> (a, b)
    """  #191 (line in Coconut source)
    return backprop2(func, x, y)[1]  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradBP2)  #186 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def evalBP2(func: _coconut.typing.Callable[[BVar[_coconut_typevar_A_7], BVar[_coconut_typevar_B_3]], T.Any], x: _coconut_typevar_A_7, y: _coconut_typevar_B_3) -> T.Any:  #195 (line in Coconut source)
    """
    evalBP2 :: (forall s. Reifies s W => BVar s a -> BVar s b -> BVar s c) -> a -> b -> c
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(evalBPN)(lambda vs: func(*vs), [x, y])  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalBP2)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def bpOp(func: _coconut.typing.Callable[[T.List[BVar[T.Any]]], T.Any]) -> Op[T.Any]:  #202 (line in Coconut source)
    """
    bpOp :: (forall s. Reifies s W => Rec (BVar s) as -> BVar s b) -> Op as b
    -- what a function does as one step
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(Op)(_coconut_partial(backpropWithN, func))  #207 (line in Coconut source)


# Types that are others in a different form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bpOp)  #202 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def isoVar(there: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], v: T.Any) -> BVar[T.Any]:  #213 (line in Coconut source)
    """
    isoVar :: (Backprop a, Reifies s W) => (a -> b) -> (b -> a) -> BVar s a -> BVar s b
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(opIso(there, back), v)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isoVar)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def isoVar2(  #220 (line in Coconut source)
    there: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #221 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #222 (line in Coconut source)
    v: T.Any,  #223 (line in Coconut source)
    w: T.Any  #224 (line in Coconut source)
    ) -> BVar[T.Any]:  #225 (line in Coconut source)
    """
    isoVar2 ::
        (Backprop a, Backprop b, Reifies s W) =>
            (a -> b -> c) -> (c -> (a, b)) -> BVar s a -> BVar s b -> BVar s c
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(liftOp2)(opIso2(there, back), v, w)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isoVar2)  #220 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def isoVar3(  #234 (line in Coconut source)
    there: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #235 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any, T.Any])],  #236 (line in Coconut source)
    v: T.Any,  #237 (line in Coconut source)
    w: T.Any,  #238 (line in Coconut source)
    u: T.Any  #239 (line in Coconut source)
    ) -> BVar[T.Any]:  #240 (line in Coconut source)
    """
    isoVar3 ::
        (Backprop a, Backprop b, Backprop c, Reifies s W) =>
            (a -> b -> c -> d) -> (d -> (a, b, c)) -> BVar s a -> BVar s b -> BVar s c -> BVar s d
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(liftOp3)(opIso3(there, back), v, w, u)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isoVar3)  #234 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def isoVarN(  #249 (line in Coconut source)
    there: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any],  #250 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #251 (line in Coconut source)
    vs: _coconut.typing.Iterable[T.Any]  #252 (line in Coconut source)
    ) -> BVar[T.Any]:  #253 (line in Coconut source)
    """
    isoVarN ::
        (Rec Identity as -> b) -> (b -> Rec Identity as) -> Rec (BVar s) as -> BVar s b
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(liftOp)(opIsoN(there, back), vs)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isoVarN)  #249 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def T2(v: T.Any, w: T.Any) -> BVar[T.Any]:  #261 (line in Coconut source)
    """
    pattern T2 :: BVar s a -> BVar s b -> BVar s (a, b)
    -- to take one apart, v, w = pair
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(joinBV)((v, w))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(T2)  #261 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def T3(v: T.Any, w: T.Any, u: T.Any) -> BVar[T.Any]:  #269 (line in Coconut source)
    """
    pattern T3 :: BVar s a -> BVar s b -> BVar s c -> BVar s (a, b, c)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(joinBV)((v, w, u))  #273 (line in Coconut source)


# Operators:




if not TYPE_CHECKING: _coconut_lazy_annotate_def(T3)  #269 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _coconut_op_U5e_U5e_U2e(v: T.Any, l: Lens) -> BVar[T.Any]:  #287 (line in Coconut source)
    """
    (^^.) :: (Backprop b, Backprop a, Reifies s W) => BVar s b -> Lens' b a -> BVar s a
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(viewVar)(l, v)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U2e)  #287 (line in Coconut source)


def _coconut_op_U2e_U7e_U7e(l: Lens, w: T.Any) -> (_coconut.typing.Callable[[T.Any], BVar[T.Any]]):  #294 (line in Coconut source)
    """
    (.~~) :: (Backprop a, Backprop b, Reifies s W) => Lens' b a -> BVar s a -> BVar s b -> BVar s b
    -- v |> (l .~~ w)
    """  #298 (line in Coconut source)
    return _coconut_partial(setVar, l, w)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e_U7e)  #294 (line in Coconut source)


def _coconut_op_U25_U7e_U7e(l: Lens, func: _coconut.typing.Callable[[BVar[T.Any]], T.Any]) -> (_coconut.typing.Callable[[T.Any], BVar[T.Any]]):  #302 (line in Coconut source)
    """
    (%~~) ::
        (Backprop a, Backprop b, Reifies s W) =>
            Lens' b a -> (BVar s a -> BVar s a) -> BVar s b -> BVar s b
    """  #307 (line in Coconut source)
    return _coconut_partial(overVar, l, func)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U7e_U7e)  #302 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _coconut_op_U5e_U5e_U3f(v: T.Any, t: Traversal) -> Maybe[BVar[T.Any]]:  #311 (line in Coconut source)
    """
    (^^?) :: (Backprop b, Backprop a, Reifies s W) => BVar s b -> Traversal' b a -> Maybe (BVar s a)
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(previewVar)(t, v)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U3f)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _coconut_op_U5e_U5e_U2e_U2e(v: T.Any, t: Traversal) -> T.List[BVar[T.Any]]:  #318 (line in Coconut source)
    """
    (^^..) :: (Backprop b, Backprop a, Reifies s W) => BVar s b -> Traversal' b a -> [BVar s a]
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(toListOfVar)(t, v)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U2e_U2e)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _coconut_op_U5e_U5e_U3f_U21(v: T.Any, t: Traversal) -> BVar[T.Any]:  #325 (line in Coconut source)
    """
    (^^?!) :: (Backprop b, Backprop a, Reifies s W) => BVar s b -> Traversal' b a -> BVar s a
    """  #328 (line in Coconut source)
    _coconut_where_found_0 = toListOfVar(t, v)  #330 (line in Coconut source)


    if _coconut_where_found_0:  #329 (line in Coconut source)
        return _coconut_where_found_0[0]  #329 (line in Coconut source)
    return _coconut_tail_call_of(error)("Numeric.Backprop.^^?!: Empty traversal")  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U3f_U21)  #325 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U5e_U2e", "_coconut_op_U2e_U7e_U7e", "_coconut_op_U25_U7e_U7e", "_coconut_op_U5e_U5e_U3f", "_coconut_op_U5e_U5e_U2e_U2e", "_coconut_op_U5e_U5e_U3f_U21",  #333 (line in Coconut source)
    "add",  #340 (line in Coconut source)
    "NumBP",  #341 (line in Coconut source)
    "one",  #342 (line in Coconut source)
    "zero",  #343 (line in Coconut source)
    "auto",  #344 (line in Coconut source)
    "backpropWithN",  #345 (line in Coconut source)
    "BVar",  #346 (line in Coconut source)
    "coerceVar",  #347 (line in Coconut source)
    "collectVar",  #348 (line in Coconut source)
    "constVar",  #349 (line in Coconut source)
    "joinBV",  #350 (line in Coconut source)
    "liftOp",  #351 (line in Coconut source)
    "liftOp1",  #352 (line in Coconut source)
    "liftOp2",  #353 (line in Coconut source)
    "liftOp3",  #354 (line in Coconut source)
    "overVar",  #355 (line in Coconut source)
    "previewVar",  #356 (line in Coconut source)
    "sequenceVar",  #357 (line in Coconut source)
    "setVar",  #358 (line in Coconut source)
    "splitBV",  #359 (line in Coconut source)
    "toListOfVar",  #360 (line in Coconut source)
    "viewVar",  #361 (line in Coconut source)
    "evalOp",  #362 (line in Coconut source)
    "gradOp",  #363 (line in Coconut source)
    "gradOpWith",  #364 (line in Coconut source)
    "idOp",  #365 (line in Coconut source)
    "noGrad",  #366 (line in Coconut source)
    "noGrad1",  #367 (line in Coconut source)
    "Op",  #368 (line in Coconut source)
    "op0",  #369 (line in Coconut source)
    "op1",  #370 (line in Coconut source)
    "op2",  #371 (line in Coconut source)
    "op3",  #372 (line in Coconut source)
    "opCoerce",  #373 (line in Coconut source)
    "opConst",  #374 (line in Coconut source)
    "opIso",  #375 (line in Coconut source)
    "opIso2",  #376 (line in Coconut source)
    "opIso3",  #377 (line in Coconut source)
    "opIsoN",  #378 (line in Coconut source)
    "opLens",  #379 (line in Coconut source)
    "opTup",  #380 (line in Coconut source)
    "runOp",  #381 (line in Coconut source)
    "backpropN",  #382 (line in Coconut source)
    "gradBPN",  #383 (line in Coconut source)
    "evalBPN",  #384 (line in Coconut source)
    "backprop",  #385 (line in Coconut source)
    "backpropWith",  #386 (line in Coconut source)
    "gradBP",  #387 (line in Coconut source)
    "evalBP",  #388 (line in Coconut source)
    "evalBP0",  #389 (line in Coconut source)
    "backprop2",  #390 (line in Coconut source)
    "backpropWith2",  #391 (line in Coconut source)
    "gradBP2",  #392 (line in Coconut source)
    "evalBP2",  #393 (line in Coconut source)
    "bpOp",  #394 (line in Coconut source)
    "isoVar",  #395 (line in Coconut source)
    "isoVar2",  #396 (line in Coconut source)
    "isoVar3",  #397 (line in Coconut source)
    "isoVarN",  #398 (line in Coconut source)
    "T2",  #399 (line in Coconut source)
    "T3"]  #400 (line in Coconut source)
