#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd453c204

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_speculate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Test.Speculate, whose examples are from the speculate package, as are the theories.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Data.Express import Expr  #9 (line in Coconut source)
from prelude.Data.Express import exprKey  #9 (line in Coconut source)
from prelude.Data.Express import val  #9 (line in Coconut source)
from prelude.Data.Express import value  #9 (line in Coconut source)
from prelude.Data.Express import var  #9 (line in Coconut source)
from prelude.Test.Speculate import Args  #10 (line in Coconut source)
from prelude.Test.Speculate import background  #10 (line in Coconut source)
from prelude.Test.Speculate import constant  #10 (line in Coconut source)
from prelude.Test.Speculate import foreground  #10 (line in Coconut source)
from prelude.Test.Speculate import mkEq  #10 (line in Coconut source)
from prelude.Test.Speculate import mkListable  #10 (line in Coconut source)
from prelude.Test.Speculate import mkOrdLessEqual  #10 (line in Coconut source)
from prelude.Test.Speculate import reifyInstances  #10 (line in Coconut source)
from prelude.Test.Speculate import report  #10 (line in Coconut source)
from prelude.Test.Speculate import showConstant  #10 (line in Coconut source)
from prelude.Test.Speculate import speculate  #10 (line in Coconut source)
from prelude.Test.Speculate.Args import foregroundConstants  #23 (line in Coconut source)
from prelude.Test.Speculate.Args import prepareArgs  #23 (line in Coconut source)
from prelude.Test.Speculate.CondReason import narrow  #24 (line in Coconut source)
from prelude.Test.Speculate.Engine import psortBy  #25 (line in Coconut source)
from prelude.Test.Speculate.Engine import representativesFromAtoms  #25 (line in Coconut source)
from prelude.Test.Speculate.Engine import theoryFromAtoms  #25 (line in Coconut source)
from prelude.Test.Speculate.Reason import commutativeOperators  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import complete  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import criticalPairs  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import deduce  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import emptyThy  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import Equation  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import equivalent  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import groundJoinable  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import initialize  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import insert  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import normalize  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import okThy  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import orient  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import simplify  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import theorize  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import theorizeBy  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason import Thy  #30 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import dwo  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import dwoBy  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import gtExcept  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import kbo  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import kboBy  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import sizeOrder  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import weight  #49 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import weightExcept  #49 (line in Coconut source)
from prelude.Test.Speculate.Testing import isAssignment  #59 (line in Coconut source)
from prelude.Test.Speculate.Testing import isEquation  #59 (line in Coconut source)
from prelude.Test.Speculate.Testing import Testing  #59 (line in Coconut source)
from prelude.Test.Speculate.Testing import unification  #59 (line in Coconut source)
from prelude.Test.Speculate.Testing import unify  #59 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import processValue  #66 (line in Coconut source)
from prelude.tests.helpers import raised  #67 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    Int2 = _coconut.TypeAliasType("Int2", '_coconut.typing.Callable[[int, int], int]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    Int2 = _coconut_type_alias('Int2', '_coconut.typing.Callable[[int, int], int]', _coconut.globals())  #70 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    Ints2 = _coconut.TypeAliasType("Ints2", '_coconut.typing.Callable[[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]')  # type: _coconut.typing.TypeAlias  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    Ints2 = _coconut_type_alias('Ints2', '_coconut.typing.Callable[[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]', _coconut.globals())  #71 (line in Coconut source)

if TYPE_CHECKING:  #72 (line in Coconut source)
    Compare = _coconut.TypeAliasType("Compare", '_coconut.typing.Callable[[int, int], bool]')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Compare = _coconut_type_alias('Compare', '_coconut.typing.Callable[[int, int], bool]', _coconut.globals())  #72 (line in Coconut source)


x: Expr = var("x", int)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
y: Expr = var("y", int)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
z: Expr = var("z", int)  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
zero: Expr = val(0)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
one: Expr = val(1)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
plus: Expr = value("+", (_coconut.operator.add), Int2)  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
times: Expr = value("*", (_coconut.operator.mul), Int2)  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #81 (line in Coconut source)
minus: Expr = value("negate", (_coconut_minus), _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_0])  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #82 (line in Coconut source)
succ_: Expr = value("succ", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_1])  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def add(a: Expr, b: Expr) -> Expr:  #85 (line in Coconut source)
    return _coconut_tail_call_of(plus(a))(b)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def mul(a: Expr, b: Expr) -> Expr:  #88 (line in Coconut source)
    return _coconut_tail_call_of(times(a))(b)  #88 (line in Coconut source)


# Reasoning:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mul)  #88 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def ac_thy() -> Thy:  #94 (line in Coconut source)
    return _coconut_tail_call_of(theorize)([  #94 (line in Coconut source)
            (add(x, zero), x),  #96 (line in Coconut source)
            (mul(x, one), x),  #97 (line in Coconut source)
            (mul(x, zero), zero),  #98 (line in Coconut source)
            (add(zero, x), x),  #99 (line in Coconut source)
            (mul(one, x), x),  #100 (line in Coconut source)
            (mul(zero, x), zero),  #101 (line in Coconut source)
            (add(x, y), add(y, x)),  #102 (line in Coconut source)
            (mul(x, y), mul(y, x)),  #103 (line in Coconut source)
            (add(add(x, y), z), add(x, add(y, z))),  #104 (line in Coconut source)
            (mul(mul(x, y), z), mul(x, mul(y, z))),  #105 (line in Coconut source)
            (mul(x, add(y, y)), add(mul(x, y), mul(x, y)))])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ac_thy)  #94 (line in Coconut source)


GROUP: _coconut.typing.Sequence[Equation] = [  #111 (line in Coconut source)
    (add(zero, x), x),  #112 (line in Coconut source)
    (add(minus(x), x), zero),  #113 (line in Coconut source)
    (add(add(x, y), z), add(x, add(y, z)))]  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


def test_completing_a_group() -> None:  #118 (line in Coconut source)
    thy = theorizeBy(dwo, GROUP)  #119 (line in Coconut source)
    assert _coconut.frozenset([*thy.rules]) == _coconut.frozenset([*GROUP,  #120 (line in Coconut source)
        (add(minus(x), add(x, y)), y),  #122 (line in Coconut source)
        (add(x, zero), x),  #123 (line in Coconut source)
        (add(x, add(minus(x), y)), y),  #124 (line in Coconut source)
        (minus(minus(x)), x),  #125 (line in Coconut source)
        (minus(zero), zero),  #126 (line in Coconut source)
        (add(x, minus(x)), zero)])  #127 (line in Coconut source)
    assert thy.equations == []  #129 (line in Coconut source)
    assert okThy(thy)  #130 (line in Coconut source)
    assert normalize(thy, add(minus(minus(x)), add(minus(x), y))) == y  #131 (line in Coconut source)
    assert equivalent(thy, add(x, minus(x)), add(minus(y), y))  #132 (line in Coconut source)
    assert not equivalent(thy, add(x, y), add(y, x))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completing_a_group)  #118 (line in Coconut source)


def test_completing_a_group_with_kbo() -> None:  #136 (line in Coconut source)
    order = _coconut_lambda_partial(kboBy,  #137 (line in Coconut source)
        _coconut_partial(weightExcept, minus), _coconut_lambda_partial(gtExcept, lambda a, b: exprKey(a) > exprKey(b), minus))  #138 (line in Coconut source)
    thy = theorizeBy(order, GROUP)  #140 (line in Coconut source)
    assert _coconut.frozenset([*thy.rules]) == _coconut.frozenset([*GROUP,  #141 (line in Coconut source)
        (add(minus(x), add(x, y)), y),  #143 (line in Coconut source)
        (add(minus(zero), x), x),  #144 (line in Coconut source)
        (add(x, zero), x),  #145 (line in Coconut source)
        (add(x, add(minus(x), y)), y),  #146 (line in Coconut source)
        (minus(minus(x)), x),  #147 (line in Coconut source)
        (add(x, minus(x)), zero)])  #148 (line in Coconut source)
    assert thy.equations == [(minus(zero), zero),]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completing_a_group_with_kbo)  #136 (line in Coconut source)


def test_completing() -> None:  #153 (line in Coconut source)
    assert _coconut.frozenset([*theorize([(mul(mul(x, y), mul(y, z)), y),]).rules]) == _coconut.frozenset([(mul(mul(x, y), mul(y, z)), y),  #154 (line in Coconut source)
        (mul(x, mul(mul(x, y), z)), mul(x, y)),  #156 (line in Coconut source)
        (mul(mul(x, mul(y, z)), z), mul(y, z)),])  #157 (line in Coconut source)
    peano = [(add(x, zero), x), (add(x, succ_(y)), succ_(add(x, y)))]  #159 (line in Coconut source)
    assert _coconut.frozenset([*theorize(peano).rules]) == _coconut.frozenset([*peano])  #160 (line in Coconut source)
    by_size = theorizeBy(sizeOrder, peano)  #161 (line in Coconut source)
    assert by_size.rules == peano[:1] and by_size.equations == [  #162 (line in Coconut source)
        (peano[1][0], peano[1][1]),]  #163 (line in Coconut source)
    distributive = theorize([  #165 (line in Coconut source)
            (mul(x, add(y, z)), add(mul(x, y), mul(x, z))),  #167 (line in Coconut source)
            (mul(add(x, y), z), add(mul(x, z), mul(y, z)))])  #168 (line in Coconut source)
    assert okThy(distributive)  #171 (line in Coconut source)
    assert equivalent(distributive, mul(add(x, x), y), mul(x, add(y, y)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completing)  #153 (line in Coconut source)


def test_critical_pairs() -> None:  #175 (line in Coconut source)
    two = emptyThy.updated(  #176 (line in Coconut source)
        rules=[(add(add(x, y), z), add(x, add(y, z))), (add(minus(x), x), zero)])  #177 (line in Coconut source)
    assert len(criticalPairs(two)) == 2  #179 (line in Coconut source)
    assert all((equivalent(theorize([*two.rules,]), a, b) for a, b in criticalPairs(two)))  #180 (line in Coconut source)
    twice = emptyThy.updated(rules=[(minus(minus(x)), succ_(x)),])  #181 (line in Coconut source)
    assert criticalPairs(twice) == [(minus(succ_(x)), succ_(minus(x))),]  #182 (line in Coconut source)
    assert deduce(twice).equations == [(minus(succ_(x)), succ_(minus(x))),]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_critical_pairs)  #175 (line in Coconut source)


def test_steps_of_completing() -> None:  #186 (line in Coconut source)
    thy = initialize(3, dwo, GROUP)  #187 (line in Coconut source)
    assert okThy(thy) and not thy.rules and len(thy.equations) == 3  #188 (line in Coconut source)
    oriented = orient(thy)  #189 (line in Coconut source)
    assert oriented.equations == [] and len(oriented.rules) == 3  #190 (line in Coconut source)
    assert orient(oriented) == oriented and simplify(oriented) == oriented  #191 (line in Coconut source)
    done = complete(thy)  #192 (line in Coconut source)
    assert complete(done) == done  #193 (line in Coconut source)
    assert insert((minus(minus(y)), y), done) == done  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_steps_of_completing)  #186 (line in Coconut source)


def test_ground_joinable() -> None:  #197 (line in Coconut source)
    thy = ac_thy()  #198 (line in Coconut source)
    joinable = [  #199 (line in Coconut source)
        (x, x),  #200 (line in Coconut source)
        (add(x, y), add(y, x)),  #201 (line in Coconut source)
        (add(x, add(y, one)), add(add(y, one), x)),  #202 (line in Coconut source)
        (mul(add(x, y), zero), mul(zero, add(y, x))),  #203 (line in Coconut source)
        (mul(zero, x), mul(zero, y))]  #204 (line in Coconut source)
    assert all((groundJoinable(thy, a, b) for a, b in joinable))  #206 (line in Coconut source)
    assert not groundJoinable(thy, x, y)  #207 (line in Coconut source)
    assert commutativeOperators(thy) == [times, plus]  #208 (line in Coconut source)
    assert show(thy).startswith("rules:\n")  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ground_joinable)  #197 (line in Coconut source)


def test_orders() -> None:  #212 (line in Coconut source)
    assert not dwo(zero, x) and not dwo(x, zero)  #213 (line in Coconut source)
    assert dwo(minus(x), zero) and dwo(add(minus(x), x), zero)  #214 (line in Coconut source)
    assert [  #215 (line in Coconut source)
        weight(e) for e in [x, zero, add(x, zero), mul(x, add(y, z)), minus(x)]  #216 (line in Coconut source)
        ] == [1, 1, 2, 3, 2]  #217 (line in Coconut source)
    assert weightExcept(minus, minus(minus(x))) == 1  #218 (line in Coconut source)
    assert sizeOrder(add(x, y), x) and not sizeOrder(add(x, x), y)  #219 (line in Coconut source)
    assert kbo(add(x, y), x) and not kbo(x, add(x, y))  #220 (line in Coconut source)
    assert dwoBy(lambda a, b: a == succ_ and b == plus)(succ_(x), x)  #221 (line in Coconut source)


# Testing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_orders)  #212 (line in Coconut source)


def test_unifying() -> None:  #227 (line in Coconut source)
    assert unify(add(x, zero), add(one, y)) == Just(add(one, zero))  #228 (line in Coconut source)
    assert unify(add(x, x), add(one, zero)) == nothing  #229 (line in Coconut source)
    assert unify(x, minus(x)) == nothing  #230 (line in Coconut source)
    assert unification(add(x, y), add(y, zero)) == {x: zero, y: zero}  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unifying)  #227 (line in Coconut source)


def test_testing() -> None:  #234 (line in Coconut source)
    tests = Testing([], 200)  #235 (line in Coconut source)
    assert tests.equal(add(x, y), add(y, x))  #236 (line in Coconut source)
    assert not tests.equal(add(x, y), x)  #237 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #238 (line in Coconut source)
    absolute = value("abs", abs, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_2])  #238 (line in Coconut source)
    assert tests.lessOrEqual(x, absolute(x)) and not tests.lessOrEqual(absolute(x), x)  #239 (line in Coconut source)
    assert tests.less(x, succ_(x)) and not tests.less(x, absolute(x))  #240 (line in Coconut source)
    le = value("<=", (_coconut.operator.le), Compare)  #241 (line in Coconut source)
    assert tests.condEqual(le(zero)(x), absolute(x), x)  #242 (line in Coconut source)
    assert not tests.condEqual(le(x)(y), absolute(x), x)  #243 (line in Coconut source)
    assert not tests.condEqualM(150, le(zero)(x), absolute(x), x)  #244 (line in Coconut source)
    assert tests.trueRatio(le(x)(x)) == 1  #245 (line in Coconut source)
    eq = value("==", (_coconut.operator.eq), Compare)  #246 (line in Coconut source)
    assert isEquation(eq(x)(y)) and not isEquation(le(x)(y))  #247 (line in Coconut source)
    assert isAssignment(eq(x)(y)) and not isAssignment(eq(add(x, y))(add(y, x)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_testing)  #234 (line in Coconut source)


def test_errors_arent_equal_to_anything() -> None:  #251 (line in Coconut source)
    tests = Testing([], 100)  #252 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #253 (line in Coconut source)
    inverse = value("recip", (_coconut_left_section(_coconut.operator.floordiv, 1)), _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_3])  #253 (line in Coconut source)
    assert not tests.equal(inverse(x), inverse(x))  #254 (line in Coconut source)
    assert tests.equal(inverse(one), one)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_arent_equal_to_anything)  #251 (line in Coconut source)


def test_narrowing() -> None:  #258 (line in Coconut source)
    graph = {  #259 (line in Coconut source)
        val(n): [val(m) for m in range(2, 13) if m % n == 0 and m != n]  #260 (line in Coconut source)
        for n in range(2, 13)}  #261 (line in Coconut source)
    assert narrow(lambda e: e in [val(n) for n in (2, 4, 6, 12)], graph) == [val(12),]  #263 (line in Coconut source)
    assert narrow(lambda e: e in [val(5), val(7)], graph) == [val(5), val(7)]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_narrowing)  #258 (line in Coconut source)


def test_psort() -> None:  #267 (line in Coconut source)
    divides = lambda a, b: a != b and b % a == 0  #268 (line in Coconut source)
    assert psortBy(divides, [1, 2, 3, 4, 6, 12]) == [  #269 (line in Coconut source)
        (1, 2),  #270 (line in Coconut source)
        (1, 3),  #271 (line in Coconut source)
        (2, 4),  #272 (line in Coconut source)
        (2, 6),  #273 (line in Coconut source)
        (3, 6),  #274 (line in Coconut source)
        (4, 12),  #275 (line in Coconut source)
        (6, 12)]  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_psort)  #267 (line in Coconut source)


def test_theory_from_atoms() -> None:  #280 (line in Coconut source)
    tests = Testing([], 200)  #281 (line in Coconut source)
    atoms = [[value("_", None, int), zero, plus],]  #282 (line in Coconut source)
    thy = theoryFromAtoms(tests, 5, atoms)  #283 (line in Coconut source)
    assert normalize(thy, add(x, zero)) == x  #284 (line in Coconut source)
    assert equivalent(thy, add(add(x, y), z), add(z, add(y, x)))  #285 (line in Coconut source)
    assert [  #286 (line in Coconut source)
        [str(e) for e in tier] for tier in representativesFromAtoms(tests, 3, atoms)  #287 (line in Coconut source)
        ][2] == ["_ + _ :: Integer",]  #288 (line in Coconut source)


# Whole reports, which are Haskell's:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_theory_from_atoms)  #280 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def laws(args: Args, capsys: T.Any) -> str:  #294 (line in Coconut source)
    """What a report says after its settings and constants."""  #295 (line in Coconut source)
    unIO(report(args))  #296 (line in Coconut source)
    return _coconut_tail_call_of(capsys.readouterr().out.split("\n\n", 2)[2].strip)("\n")  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laws)  #294 (line in Coconut source)


def test_report_about_subtraction(capsys: T.Any) -> None:  #300 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #301 (line in Coconut source)
    args = Args(  #301 (line in Coconut source)
        constants=[  #302 (line in Coconut source)
            showConstant(0),  #303 (line in Coconut source)
            showConstant(1),  #304 (line in Coconut source)
            constant("id", ident, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_4]),  #305 (line in Coconut source)
            constant("+", (_coconut.operator.add), Int2),  #306 (line in Coconut source)
            minus,  #307 (line in Coconut source)
            constant("-", _coconut_partial((_coconut_minus), ), Int2)])  #308 (line in Coconut source)
    assert laws(args, capsys) == """\
             id x == x
negate (negate x) == x
            x + 0 == x
     x + negate x == 0
            x + y == y + x
            x - y == x + negate y
   negate (x + y) == negate x + negate y
      (x + y) + z == x + (y + z)

    x <= x + 1
x - 1 <= x"""  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report_about_subtraction)  #300 (line in Coconut source)


def is_subsequence(xs: _coconut.typing.Sequence[int], ys: _coconut.typing.Sequence[int]) -> bool:  #325 (line in Coconut source)
    _coconut_where_rest_0 = iter(ys)  #326 (line in Coconut source)


    return all((n in _coconut_where_rest_0 for n in xs))  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_subsequence)  #325 (line in Coconut source)


_coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #329 (line in Coconut source)
_coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]  #329 (line in Coconut source)
LISTS: _coconut.typing.Sequence[Expr] = [  #329 (line in Coconut source)
    showConstant([], _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_5]),  #330 (line in Coconut source)
    constant(":", lambda x, xs: [x, *xs], _coconut.Annotated['_coconut.typing.Callable[[int, _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]', _coconut_type_expr_6]),  #331 (line in Coconut source)
    constant("++", (_coconut.operator.add), Ints2)]  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)


def test_report_about_length(capsys: T.Any) -> None:  #336 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #337 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #337 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[int]], int]  #337 (line in Coconut source)
    args = Args(  #337 (line in Coconut source)
        instances=[mkOrdLessEqual(is_subsequence, _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_7]),],  #338 (line in Coconut source)
        constants=[  #339 (line in Coconut source)
            background,  #340 (line in Coconut source)
            *LISTS,  #341 (line in Coconut source)
            constant("unused", ident, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_8]),  #342 (line in Coconut source)
            showConstant(0),  #343 (line in Coconut source)
            foreground,  #344 (line in Coconut source)
            constant("length", len, _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[int]], int]', _coconut_type_expr_9])],  #345 (line in Coconut source)
        exclude=["unused",])  #347 (line in Coconut source)
    assert [e.head.name for e in foregroundConstants(args)] == ["length",]  #349 (line in Coconut source)
    assert laws(args, capsys) == """\
    length (x:xs) == length (y:xs)
length (xs ++ ys) == length (ys ++ xs)

         0 <= length xs
 length xs <= length (x:xs)
 length xs <= length (xs ++ ys)
length [x] <= length (x:xs)"""  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report_about_length)  #336 (line in Coconut source)


if TYPE_CHECKING:  #360 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #360 (line in Coconut source)

if TYPE_CHECKING:  #361 (line in Coconut source)
    Triple = _coconut.TypeAliasType("Triple", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #361 (line in Coconut source)
else:  #361 (line in Coconut source)
    Triple = _coconut_type_alias('Triple', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #361 (line in Coconut source)



def test_report_about_tuples(capsys: T.Any) -> None:  #364 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[(_coconut.typing.Tuple[()])], (_coconut.typing.Tuple[()])]  #365 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #365 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Pair], Pair]  #365 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Triple], Triple]  #365 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], Pair]  #365 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int, int], Triple]  #365 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Pair], int]  #365 (line in Coconut source)
    _coconut_type_expr_17 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Pair], int]  #365 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Pair], Pair]  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((c, a, b)) for [a, b, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #380 (line in Coconut source)
    else:  #365 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #365 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #365 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #365 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #365 (line in Coconut source)
                a = _coconut.unmatched  #365 (line in Coconut source)
                b = _coconut.unmatched  #365 (line in Coconut source)
                c = _coconut.unmatched  #365 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #365 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #365 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #365 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[2]  #365 (line in Coconut source)
            if _coconut_match_kwargs:  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
            a = _coconut_match_set_name_a  #365 (line in Coconut source)
            b = _coconut_match_set_name_b  #365 (line in Coconut source)
            c = _coconut_match_set_name_c  #365 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #365 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
            return (c, a, b)  #380 (line in Coconut source)

    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Triple], Triple]  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((b, c, a)) for [a, b, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #381 (line in Coconut source)
    else:  #365 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #365 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #365 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #365 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #365 (line in Coconut source)
                a = _coconut.unmatched  #365 (line in Coconut source)
                b = _coconut.unmatched  #365 (line in Coconut source)
                c = _coconut.unmatched  #365 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #365 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #365 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #365 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_1[2]  #365 (line in Coconut source)
            if _coconut_match_kwargs:  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
            a = _coconut_match_set_name_a  #365 (line in Coconut source)
            b = _coconut_match_set_name_b  #365 (line in Coconut source)
            c = _coconut_match_set_name_c  #365 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #365 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
            return (b, c, a)  #381 (line in Coconut source)

    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Triple], Triple]  #365 (line in Coconut source)
    args = Args(  #365 (line in Coconut source)
        maxSemiSize=0,  #366 (line in Coconut source)
        maxVars=3,  #367 (line in Coconut source)
        instances=[reifyInstances(Triple),],  #368 (line in Coconut source)
        constants=[  #369 (line in Coconut source)
            showConstant(()),  #370 (line in Coconut source)
            constant("id", ident, _coconut.Annotated['_coconut.typing.Callable[[(_coconut.tuple[()])], (_coconut.tuple[()])]', _coconut_type_expr_10]),  #371 (line in Coconut source)
            constant("id", ident, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_11]),  #372 (line in Coconut source)
            constant("id", ident, _coconut.Annotated['_coconut.typing.Callable[[Pair], Pair]', _coconut_type_expr_12]),  #373 (line in Coconut source)
            constant("id", ident, _coconut.Annotated['_coconut.typing.Callable[[Triple], Triple]', _coconut_type_expr_13]),  #374 (line in Coconut source)
            constant(",", lambda a, b: (a, b), _coconut.Annotated['_coconut.typing.Callable[[int, int], Pair]', _coconut_type_expr_14]),  #375 (line in Coconut source)
            constant(",,", lambda a, b, c: (a, b, c), _coconut.Annotated['_coconut.typing.Callable[[int, int, int], Triple]', _coconut_type_expr_15]),  #376 (line in Coconut source)
            constant("fst", _coconut.operator.itemgetter((0)), _coconut.Annotated['_coconut.typing.Callable[[Pair], int]', _coconut_type_expr_16]),  #377 (line in Coconut source)
            constant("snd", _coconut.operator.itemgetter((1)), _coconut.Annotated['_coconut.typing.Callable[[Pair], int]', _coconut_type_expr_17]),  #378 (line in Coconut source)
            constant("swap", _coconut.operator.itemgetter((_coconut.slice(None, None, -1))), _coconut.Annotated['_coconut.typing.Callable[[Pair], Pair]', _coconut_type_expr_18]),  #379 (line in Coconut source)
            constant("right", (((lambda _coconut_lambda_arg_0: ([((c, a, b)) for [a, b, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _coconut.Annotated['_coconut.typing.Callable[[Triple], Triple]', _coconut_type_expr_19]),  #380 (line in Coconut source)
            constant("left", (((lambda _coconut_lambda_arg_0: ([((b, c, a)) for [a, b, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _coconut.Annotated['_coconut.typing.Callable[[Triple], Triple]', _coconut_type_expr_20])])  #381 (line in Coconut source)
    assert laws(args, capsys) == """\
                     id x == x
                fst (x,y) == x
                snd (x,y) == y
                    id xy == xy
          (fst xy,snd xy) == xy
                  swap xy == (snd xy,fst xy)
                   id xyz == xyz
right (right (right xyz)) == xyz
                 left xyz == right (right xyz)
            right (x,y,z) == (z,x,y)"""  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report_about_tuples)  #364 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def small(**settings: T.Any) -> Args:  #397 (line in Coconut source)
    """A few constants, with at most three of them in an expression."""  #398 (line in Coconut source)
    _coconut_type_expr_21 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #399 (line in Coconut source)
    return _coconut_tail_call_of(Args(  #399 (line in Coconut source)
        maxSize=4,  #400 (line in Coconut source)
        maxTests=100,  #401 (line in Coconut source)
        constants=[  #402 (line in Coconut source)
            constant("abs", abs, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_21]),  #403 (line in Coconut source)
            constant("+", (_coconut.operator.add), Int2),  #404 (line in Coconut source)
            background,  #405 (line in Coconut source)
            showConstant(0),  #406 (line in Coconut source)
            constant("<=", (_coconut.operator.le), Compare)]  #407 (line in Coconut source)
        )._replace)(**settings)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(small)  #397 (line in Coconut source)


def test_settings_and_conditions(capsys: T.Any) -> None:  #412 (line in Coconut source)
    unIO(report(small(maxCondSize=3, showCounts=True)))  #413 (line in Coconut source)
    assert capsys.readouterr().out == """\
max expr size  =    4
  |- on ineqs  =    3
  |- on conds  =    3
max  #-tests   =  100
min  #-tests   =    5  (to consider p ==> q true)
max  #-vars    =    2  (for inequational and conditional laws)

_ :: Bool
_ :: Integer
abs :: Integer -> Integer
(+) :: Integer -> Integer -> Integer
0 :: Integer
(<=) :: Integer -> Integer -> Bool
True :: Bool
False :: Bool
(==) :: Bool -> Bool -> Bool
(==) :: Integer -> Integer -> Bool

(x <= abs x) == True
(0 <= abs x) == True
(abs x <= x) == (0 <= x)
(x == abs x) == (0 <= x)
    (x == 0) == (abs x <= 0)
       x + 0 == x
 abs (abs x) == abs x
       x + y == y + x

x <= abs x
0 <= abs x

x <= 0 ==> x + abs x == 0

#-equations      = 8
#-semi-equations = 2
#-cond-equations = 1

"""  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_settings_and_conditions)  #412 (line in Coconut source)


def test_command_line(capsys: T.Any, monkeypatch: T.Any) -> None:  #454 (line in Coconut source)
    monkeypatch.setattr(  #455 (line in Coconut source)
        "sys.argv",  #456 (line in Coconut source)
        ["laws", "-s3", "-AOSC", "--tests=50", "--min-tests=10%", "--exclude", "0"])  #457 (line in Coconut source)
    unIO(speculate(small()))  #459 (line in Coconut source)
    assert capsys.readouterr().out == """\
abs (abs x) == abs x
      x + y == y + x

"""  #464 (line in Coconut source)
    changed = processValue(  #465 (line in Coconut source)
        prepareArgs(small()), ["-s3", "-m10%", "-r1", "-r0", "-v", "1", "-a"])  #466 (line in Coconut source)
    assert changed.maxSize == 3 and changed.minTests(50) == 5  #468 (line in Coconut source)
    assert changed.showClassesFor == [0, 1] and changed.maxVars == 1  #469 (line in Coconut source)
    assert background not in changed.constants, TYPE_CHECKING or _coconut_assert_msg('background not in changed.constants', 'background', background, 'changed.constants', changed.constants)  #470 (line in Coconut source)
    monkeypatch.setattr("sys.argv", ["laws", "--help"])  #471 (line in Coconut source)
    unIO(speculate(small()))  #472 (line in Coconut source)
    assert "--max-constants" in capsys.readouterr().out  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_line)  #454 (line in Coconut source)


def test_graph(capsys: T.Any) -> None:  #476 (line in Coconut source)
    _coconut_type_expr_22 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #477 (line in Coconut source)
    unIO(  #477 (line in Coconut source)
        report(  #478 (line in Coconut source)
            small(  #479 (line in Coconut source)
                maxSize=3,  #480 (line in Coconut source)
                constants=[constant("&&", (_coconut_bool_and), _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_22]),],  #481 (line in Coconut source)
                showDot=True,  #482 (line in Coconut source)
                showArgs=False,  #483 (line in Coconut source)
                showConstants=False,  #484 (line in Coconut source)
                showEquations=False,  #485 (line in Coconut source)
                showSemiequations=False,  #486 (line in Coconut source)
                showConditions=False)))  #487 (line in Coconut source)
    assert capsys.readouterr().out == """\
digraph G {
  rankdir = BT
  "p\\n1/2\\n50%" -> "True\\n1/1\\n100%"
  "q\\n1/2\\n50%" -> "True\\n1/1\\n100%"
  "False\\n0/1\\n0%" -> "p && q\\n1/4\\n25%"
  "p && q\\n1/4\\n25%" -> "p\\n1/2\\n50%"
  "p && q\\n1/4\\n25%" -> "q\\n1/2\\n50%"

"p\\n1/2\\n50%" [style=filled, fillcolor = "#efdfdf"]
"q\\n1/2\\n50%" [style=filled, fillcolor = "#efdfdf"]
"True\\n1/1\\n100%" [style=filled, fillcolor = "#ffffff"]
"False\\n0/1\\n0%" [style=filled, fillcolor = "#ffdfbf"]
"p && q\\n1/4\\n25%" [style=filled, fillcolor = "#dfc7cf"]


}
"""  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_graph)  #476 (line in Coconut source)


def test_classes(capsys: T.Any) -> None:  #511 (line in Coconut source)
    only = dict(  #512 (line in Coconut source)
        showArgs=False,  #513 (line in Coconut source)
        showConstants=False,  #514 (line in Coconut source)
        showEquations=False,  #515 (line in Coconut source)
        showSemiequations=False,  #516 (line in Coconut source)
        showConditions=False)  #517 (line in Coconut source)
    unIO(report(small(maxSize=3, showClassesFor=[0, 1], **only)))  #519 (line in Coconut source)
    assert capsys.readouterr().out == """\
_ :: Bool
_ :: Integer
0 :: Integer
abs _ :: Integer
_ + _ :: Integer
_ <= _ :: Bool
_ <= 0 :: Bool
0 <= _ :: Bool
0 <= 0 :: Bool

p :: Bool
x <= x :: Bool
x <= 0 :: Bool
0 <= x :: Bool
x :: Integer
0 :: Integer
abs x :: Integer
x + x :: Integer

Number of Eq schema classes: 9
Number of Eq 1-var classes: 8
"""  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_classes)  #511 (line in Coconut source)


def test_wrong_instances(capsys: T.Any) -> None:  #545 (line in Coconut source)
    args = small(instances=[mkOrdLessEqual(lambda a, b: a + 1 <= b, int),], showArgs=False)  #546 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(report(args))), Exception)  #547 (line in Coconut source)
    out = capsys.readouterr().out  #548 (line in Coconut source)
    assert "Error: (<=) :: Integer -> Integer -> Bool  is not an ordering (not reflexive" in out, TYPE_CHECKING or _coconut_assert_msg('"Error: (<=) :: Integer -> Integer -> Bool  is not an ordering (not reflexive" in out', 'out', out)  #549 (line in Coconut source)
    assert "refusing to run" in out, TYPE_CHECKING or _coconut_assert_msg('"refusing to run" in out', 'out', out)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_instances)  #545 (line in Coconut source)


def test_other_values_and_comparisons(capsys: T.Any) -> None:  #556 (line in Coconut source)
    close = [  #557 (line in Coconut source)
        *mkEq(lambda a, b: a % 5 == b % 5, int),  #558 (line in Coconut source)
        *mkOrdLessEqual(lambda a, b: a % 5 <= b % 5, int)]  #559 (line in Coconut source)
    args = Args(  #561 (line in Coconut source)
        maxSize=3,  #562 (line in Coconut source)
        maxTests=60,  #563 (line in Coconut source)
        instances=[close, mkListable([[n,] for n in range(20)], int)],  #564 (line in Coconut source)
        constants=[constant("+", (_coconut.operator.add), Int2), showConstant(5), showConstant(0)],  #565 (line in Coconut source)
        showSemiequations=False,  #566 (line in Coconut source)
        showConstantLaws=True)  #567 (line in Coconut source)
    assert laws(args, capsys) == """\
    0 == 5
x + 5 == x
x + y == y + x"""  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_values_and_comparisons)  #556 (line in Coconut source)


def test_types_of_constants() -> None:  #575 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: constant("f", lambda x: x)), Exception)  #576 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_of_constants)  #575 (line in Coconut source)
