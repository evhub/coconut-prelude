#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x674f94ca

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/Speculate/Reason/Order.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.Reason.Order: orders in which a term can be rewritten to a
lesser one again and again, but not forever.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.Data.Express import arity  #6 (line in Coconut source)
from prelude.Data.Express import Expr  #6 (line in Coconut source)
from prelude.Data.Express import exprKey  #6 (line in Coconut source)
from prelude.Data.Express import isConst  #6 (line in Coconut source)
from prelude.Data.Express import unfoldApp  #6 (line in Coconut source)
from prelude.Data.Express import values  #6 (line in Coconut source)
from prelude.Data.Express import vars  #6 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #15 (line in Coconut source)


def _has_all_vars(x: Expr, y: Expr) -> bool:  #18 (line in Coconut source)
    """Whether each variable is in the first as often as in the second, or more."""  #19 (line in Coconut source)
    return all((vars(x).count(v) >= vars(y).count(v) for v in y.nubVars))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_all_vars)  #18 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def sizeOrder(x: Expr, y: Expr) -> bool:  #23 (line in Coconut source)
    """
    (|>|) :: Expr -> Expr -> Bool
    -- greater in size, and with the same variables or more
    """  #27 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        return x.size > y.size and _has_all_vars(x, y)  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_tail_operand_0 = x.size > y.size  #28 (line in Coconut source)
        if not _coconut_tail_operand_0:  #28 (line in Coconut source)
            return _coconut_tail_operand_0  #28 (line in Coconut source)
        return _coconut_tail_call_of(_has_all_vars)(x, y)  #28 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeOrder)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def kboBy(  #31 (line in Coconut source)
    weigh: _coconut.typing.Callable[[Expr], int],  #32 (line in Coconut source)
    greater: _coconut.typing.Callable[[Expr, Expr], bool],  #33 (line in Coconut source)
    x: Expr,  #34 (line in Coconut source)
    y: Expr  #35 (line in Coconut source)
    ) -> bool:  #36 (line in Coconut source)
    """
    kboBy :: (Expr -> Int) -> (Expr -> Expr -> Bool) -> Expr -> Expr -> Bool
    -- the Knuth-Bendix order, from the weight of expressions and an order of
    --  constants
    """  #41 (line in Coconut source)
    _coconut_where_f_0, *_coconut_where_xs_0 = unfoldApp(x)  #52 (line in Coconut source)
    _coconut_where_g_0, *_coconut_where_ys_0 = unfoldApp(y)  #53 (line in Coconut source)


    if TYPE_CHECKING:  #42 (line in Coconut source)
        return _has_all_vars(x, y) and (  #42 (line in Coconut source)
            weigh(x) > weigh(y)  #43 (line in Coconut source)
            or weigh(x) == weigh(y) and (  #44 (line in Coconut source)
                _repeats(x, y)  #45 (line in Coconut source)
                or len(_coconut_where_xs_0) > 0 and len(_coconut_where_ys_0) > 0 and isConst(_coconut_where_f_0) and isConst(_coconut_where_g_0) and greater(_coconut_where_f_0, _coconut_where_g_0) or _coconut_where_f_0 == _coconut_where_g_0 and  #46 (line in Coconut source)
                len(_coconut_where_xs_0) == len(_coconut_where_ys_0) and _first_has_vars(_coconut_where_xs_0, _coconut_where_ys_0)))  #49 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_tail_operand_1 = _has_all_vars(x, y)  #42 (line in Coconut source)
        if not _coconut_tail_operand_1:  #43 (line in Coconut source)
            return _coconut_tail_operand_1  #43 (line in Coconut source)
        _coconut_tail_operand_1 = weigh(x) > weigh(y)  #43 (line in Coconut source)
        if _coconut_tail_operand_1:  #44 (line in Coconut source)
            return _coconut_tail_operand_1  #44 (line in Coconut source)
        _coconut_tail_operand_1 = weigh(x) == weigh(y)  #44 (line in Coconut source)
        if not _coconut_tail_operand_1:  #45 (line in Coconut source)
            return _coconut_tail_operand_1  #45 (line in Coconut source)
        _coconut_tail_operand_1 = _repeats(x, y)  #45 (line in Coconut source)
        if _coconut_tail_operand_1:  #46 (line in Coconut source)
            return _coconut_tail_operand_1  #46 (line in Coconut source)
        if len(_coconut_where_xs_0) > 0 and len(_coconut_where_ys_0) > 0 and isConst(_coconut_where_f_0) and isConst(_coconut_where_g_0):  #46 (line in Coconut source)
            _coconut_tail_operand_1 = greater(_coconut_where_f_0, _coconut_where_g_0)  #46 (line in Coconut source)
            if _coconut_tail_operand_1:  #46 (line in Coconut source)
                return _coconut_tail_operand_1  #46 (line in Coconut source)
        _coconut_tail_operand_1 = _coconut_where_f_0 == _coconut_where_g_0  #49 (line in Coconut source)
        if not _coconut_tail_operand_1:  #49 (line in Coconut source)
            return _coconut_tail_operand_1  #49 (line in Coconut source)
        _coconut_tail_operand_1 = len(_coconut_where_xs_0) == len(_coconut_where_ys_0)  #49 (line in Coconut source)
        if not _coconut_tail_operand_1:  #49 (line in Coconut source)
            return _coconut_tail_operand_1  #49 (line in Coconut source)
        return _coconut_tail_call_of(_first_has_vars)(_coconut_where_xs_0, _coconut_where_ys_0)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kboBy)  #31 (line in Coconut source)


def _first_has_vars(xs: _coconut.typing.Sequence[Expr], ys: _coconut.typing.Sequence[Expr]) -> bool:  #56 (line in Coconut source)
    """Whether the first of these that differs has the other's variables."""  #57 (line in Coconut source)
    return next(  #58 (line in Coconut source)
        (_has_all_vars(x, y) for x, y in zip(xs, ys) if x != y),  #59 (line in Coconut source)
        False)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_has_vars)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _repeats(x: Expr, y: Expr) -> bool:  #64 (line in Coconut source)
    """Whether it's a function applied again and again to a variable: f (f x) > x."""  #65 (line in Coconut source)
    while True:  #64 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            return (y.isVar  #67 (line in Coconut source)
                and x.nargs == 1  #68 (line in Coconut source)
                and x.func.size == 1  #69 (line in Coconut source)
                and (  #70 (line in Coconut source)
                    x.arg == y  #71 (line in Coconut source)
                    or x.arg.nargs == 1  #72 (line in Coconut source)
                    and x.arg.func == x.func  #73 (line in Coconut source)
                    and _repeats(x.arg, y)))  #74 (line in Coconut source)
        else:  #67 (line in Coconut source)
            _coconut_tail_operand_2 = y.isVar  #67 (line in Coconut source)
            if not _coconut_tail_operand_2:  #68 (line in Coconut source)
                return _coconut_tail_operand_2  #68 (line in Coconut source)
            _coconut_tail_operand_2 = x.nargs == 1  #68 (line in Coconut source)
            if not _coconut_tail_operand_2:  #69 (line in Coconut source)
                return _coconut_tail_operand_2  #69 (line in Coconut source)
            _coconut_tail_operand_2 = x.func.size == 1  #69 (line in Coconut source)
            if not _coconut_tail_operand_2:  #71 (line in Coconut source)
                return _coconut_tail_operand_2  #71 (line in Coconut source)
            _coconut_tail_operand_2 = x.arg == y  #71 (line in Coconut source)
            if _coconut_tail_operand_2:  #72 (line in Coconut source)
                return _coconut_tail_operand_2  #72 (line in Coconut source)
            _coconut_tail_operand_2 = x.arg.nargs == 1  #72 (line in Coconut source)
            if not _coconut_tail_operand_2:  #73 (line in Coconut source)
                return _coconut_tail_operand_2  #73 (line in Coconut source)
            _coconut_tail_operand_2 = x.arg.func == x.func  #73 (line in Coconut source)
            if not _coconut_tail_operand_2:  #74 (line in Coconut source)
                return _coconut_tail_operand_2  #74 (line in Coconut source)
            try:  #74 (line in Coconut source)
                _coconut_tre_check_0 = _repeats is _coconut_recursive_func_0  #74 (line in Coconut source)
            except _coconut.NameError:  #74 (line in Coconut source)
                _coconut_tre_check_0 = False  #74 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #74 (line in Coconut source)
                (x, y,) = (x.arg, y,)  #74 (line in Coconut source)
                continue  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                return _coconut_tail_call_of(_repeats)(x.arg, y)  #74 (line in Coconut source)
        return None  #64 (line in Coconut source)


_coconut_recursive_func_0 = _repeats  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeats)  #64 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def kbo(x: Expr, y: Expr) -> bool:  #79 (line in Coconut source)
    """
    (>|) :: Expr -> Expr -> Bool
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(kboBy)(weight, lambda e1, e2: exprKey(e1) > exprKey(e2), x, y)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kbo)  #79 (line in Coconut source)


def weight(e: Expr) -> int:  #86 (line in Coconut source)
    """
    weight :: Expr -> Int
    -- 1 for each variable, and each constant that takes fewer than two
    --  arguments
    """  #91 (line in Coconut source)
    return sum((1 if v.isVar or arity(v) < 2 else 0 for v in values(e)))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weight)  #86 (line in Coconut source)


def weightExcept(zero: Expr, e: Expr) -> int:  #95 (line in Coconut source)
    """
    weightExcept :: Expr -> Expr -> Int
    -- as weight, but this function of one argument has none
    """  #99 (line in Coconut source)
    return sum(  #100 (line in Coconut source)
        (1 if v.isVar or arity(v) == 0 or arity(v) == 1 and v != zero else 0  #101 (line in Coconut source)
        for v in values(e)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weightExcept)  #95 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def gtExcept(  #106 (line in Coconut source)
    greater: _coconut.typing.Callable[[Expr, Expr], bool],  #107 (line in Coconut source)
    greatest: Expr,  #108 (line in Coconut source)
    x: Expr,  #109 (line in Coconut source)
    y: Expr  #110 (line in Coconut source)
    ) -> bool:  #111 (line in Coconut source)
    """
    gtExcept :: (Expr -> Expr -> Bool) -> Expr -> Expr -> Expr -> Bool
    -- an order where this expression is greater than any other
    """  #115 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        return y != greatest and (x == greatest or greater(x, y))  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        _coconut_tail_operand_3 = y != greatest  #116 (line in Coconut source)
        if not _coconut_tail_operand_3:  #116 (line in Coconut source)
            return _coconut_tail_operand_3  #116 (line in Coconut source)
        _coconut_tail_operand_3 = x == greatest  #116 (line in Coconut source)
        if _coconut_tail_operand_3:  #116 (line in Coconut source)
            return _coconut_tail_operand_3  #116 (line in Coconut source)
        return _coconut_tail_call_of(greater)(x, y)  #116 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(gtExcept)  #106 (line in Coconut source)


def dwoBy(greater: _coconut.typing.Callable[[Expr, Expr], bool]) -> (_coconut.typing.Callable[[Expr, Expr], bool]):  #119 (line in Coconut source)
    """
    dwoBy :: (Expr -> Expr -> Bool) -> Expr -> Expr -> Bool
    -- Dershowitz's order, from an order of constants
    """  #123 (line in Coconut source)
    _coconut_where_gt_0: _coconut.typing.Callable[[Expr, Expr], bool] = memoize(2**16)(lambda x, y: _dwo(greater, _coconut_where_gt_0, x, y))  #125 (line in Coconut source)


    return _coconut_where_gt_0  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dwoBy)  #119 (line in Coconut source)


def _dwo(  #128 (line in Coconut source)
    greater: _coconut.typing.Callable[[Expr, Expr], bool],  #129 (line in Coconut source)
    gt: _coconut.typing.Callable[[Expr, Expr], bool],  #130 (line in Coconut source)
    x: Expr,  #131 (line in Coconut source)
    y: Expr  #132 (line in Coconut source)
    ) -> bool:  #133 (line in Coconut source)
    """Whether x is greater than y, where gt says it of smaller ones."""  #134 (line in Coconut source)
    _coconut_where_f_1, *_coconut_where_xs_1 = unfoldApp(x)  #144 (line in Coconut source)
    _coconut_where_g_1, *_coconut_where_ys_1 = unfoldApp(y)  #145 (line in Coconut source)


    #: (|>) :: Expr -> Expr -> Bool
    return (  #135 (line in Coconut source)
        y.isVar and x != y and y in x.nubVars  #136 (line in Coconut source)
        or any((arg == y or gt(arg, y) for arg in _coconut_where_xs_1)) or  #137 (line in Coconut source)
        not _coconut_where_f_1.isVar and not _coconut_where_g_1.isVar and (_coconut_where_f_1 == _coconut_where_g_1 or greater(_coconut_where_f_1, _coconut_where_g_1)) and all(  #138 (line in Coconut source)
            (gt(x, arg) for arg in _coconut_where_ys_1)) and  #139 (line in Coconut source)
            (_coconut_where_f_1 != _coconut_where_g_1 or next((gt(a, b) for a, b in zip(_coconut_where_xs_1, _coconut_where_ys_1) if a != b), False)))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dwo)  #128 (line in Coconut source)


dwo: _coconut.typing.Callable[[Expr, Expr], bool] = dwoBy(lambda x, y: exprKey(x) > exprKey(y))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


def funny(e: Expr) -> bool:  #152 (line in Coconut source)
    """
    funny :: Expr -> Bool
    -- whether it's a function, or has a variable that is
    """  #156 (line in Coconut source)
    return any((v.tp is not None and isFunTy(v.tp) for v in [e, *e.nubVars]))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funny)  #152 (line in Coconut source)


def serious(e: Expr) -> bool:  #160 (line in Coconut source)
    return not funny(e)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serious)  #160 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "dwo",  #164 (line in Coconut source)
    "dwoBy",  #165 (line in Coconut source)
    "funny",  #166 (line in Coconut source)
    "gtExcept",  #167 (line in Coconut source)
    "kbo",  #168 (line in Coconut source)
    "kboBy",  #169 (line in Coconut source)
    "serious",  #170 (line in Coconut source)
    "sizeOrder",  #171 (line in Coconut source)
    "weight",  #172 (line in Coconut source)
    "weightExcept"]  #173 (line in Coconut source)
