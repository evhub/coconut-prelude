#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe9a457f7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_express.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.Express, mostly of examples in Haskell's documentation.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.types import EQ  #10 (line in Coconut source)
from prelude.base.types import GT  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import LT  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express")  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude.Data.Express import *  # NOQA (all of it is tested)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #13 (line in Coconut source)
import prelude.Data.Express.Triexpr as Triexpr  #14 (line in Coconut source)

from .helpers import raised  #16 (line in Coconut source)


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], int]  #19 (line in Coconut source)
plus: Expr = value("+", (_coconut.operator.add), _coconut.Annotated['_coconut.typing.Callable[[int, int], int]', _coconut_type_expr_0])  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], int]  #20 (line in Coconut source)
times: Expr = value("*", (_coconut.operator.mul), _coconut.Annotated['_coconut.typing.Callable[[int, int], int]', _coconut_type_expr_1])  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Char], int]  #21 (line in Coconut source)
ord_: Expr = value("ord", ord, _coconut.Annotated['_coconut.typing.Callable[[Char], int]', _coconut_type_expr_2])  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
_coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[str], int]  #22 (line in Coconut source)
length: Expr = value("length", len, _coconut.Annotated['_coconut.typing.Callable[[str], int]', _coconut_type_expr_3])  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
_coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Char, str], str]  #23 (line in Coconut source)
cons: Expr = value(":", (_coconut.operator.add), _coconut.Annotated['_coconut.typing.Callable[[Char, str], str]', _coconut_type_expr_4])  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
_coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #24 (line in Coconut source)
f: Expr = var("f", _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_5])  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
_coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #25 (line in Coconut source)
g: Expr = var("g", _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_6])  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
x, y, z, i, j = (var(name, int) for name in "xyzij")  #26 (line in Coconut source)
i_: Expr = hole(int)  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
c_: Expr = hole(Char)  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
one: Expr = val(1)  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)


def shown(es: _coconut.typing.Iterable[Expr]) -> _coconut.typing.Sequence[str]:  #32 (line in Coconut source)
    return [showExpr(e) for e in es]  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def added(*es: Expr) -> Expr:  #35 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(plus, es)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(added)  #35 (line in Coconut source)


def test_evaluate() -> None:  #38 (line in Coconut source)
    assert evaluate(plus(one, val(2)), int) == Just(3)  #39 (line in Coconut source)
    assert evaluate(plus(one, val(2)), str) == nothing  #40 (line in Coconut source)
    assert evaluate(val(True), bool) == Just(True)  #41 (line in Coconut source)
    assert eval(0, plus(one, one)) == 2  #42 (line in Coconut source)
    assert eval(True, plus(one, one)) is True  #43 (line in Coconut source)
    assert evl(plus(one))(5) == 6  #44 (line in Coconut source)
    assert evl(plus)(5, 6) == 11  #45 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Callable[[int], int], _coconut.typing.Callable[[int], int]], _coconut.typing.Callable[[int], int]]  #46 (line in Coconut source)
    compose = value(  #46 (line in Coconut source)
        ".",  #47 (line in Coconut source)
        lambda p, q: lambda n: p(q(n)), _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Callable[[int], int], _coconut.typing.Callable[[int], int]], _coconut.typing.Callable[[int], int]]', _coconut_type_expr_7])  #48 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #51 (line in Coconut source)
    double = value("double", (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_8])  #51 (line in Coconut source)
    assert evl(compose(double, double, val(5))) == 20  #52 (line in Coconut source)
    assert evl(compose(double, double))(5) == 20  #53 (line in Coconut source)
    assert "cannot evaluate the variable x" in str(raised(lambda: evl(plus(one, x))))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_evaluate)  #38 (line in Coconut source)


def test_types_are_checked() -> None:  #57 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #58 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #58 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #58 (line in Coconut source)
    fs = [  #58 (line in Coconut source)
        value("not", (_coconut.operator.not_), _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_9]),  #59 (line in Coconut source)
        value("&&", (_coconut_bool_and), _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_10]),  #60 (line in Coconut source)
        value("abs", abs, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_11])]  #61 (line in Coconut source)
    xs = [val(False), val(True), val(1), val(2), val("123")]  #63 (line in Coconut source)
    assert [show(e) for e in validApps(fs, val(True))] == [  #64 (line in Coconut source)
        "not True :: Bool", "(True &&) :: Bool -> Bool"]  #65 (line in Coconut source)
    apps = [applied(func, arg) for func in fs for arg in xs]  #67 (line in Coconut source)
    assert [str(e.x) for e in apps if (isinstance)(e, Just)] == [  #68 (line in Coconut source)
        "not False :: Bool",  #69 (line in Coconut source)
        "not True :: Bool",  #70 (line in Coconut source)
        "(False &&) :: Bool -> Bool",  #71 (line in Coconut source)
        "(True &&) :: Bool -> Bool",  #72 (line in Coconut source)
        "abs 1 :: Integer",  #73 (line in Coconut source)
        "abs 2 :: Integer"]  #74 (line in Coconut source)
    assert [e.x for e in (evaluate(e, int) for e in xs) if (isinstance)(e, Just)] == [1, 2]  #76 (line in Coconut source)
    wrong = plus(val(True))  #77 (line in Coconut source)
    assert isIllTyped(wrong) and mtyp(wrong) == nothing  #78 (line in Coconut source)
    assert show(wrong(one)) == (  #79 (line in Coconut source)
        "(True + 1) :: ill-typed # Integer -> Integer -> Integer $ Bool #"  #80 (line in Coconut source)
        ).replace("(True + 1)", "True + 1")  #81 (line in Coconut source)
    assert "type mismatch" in str(raised(lambda: typ(wrong)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_are_checked)  #57 (line in Coconut source)


def test_show() -> None:  #85 (line in Coconut source)
    assert show(x) == "x :: Integer"  #86 (line in Coconut source)
    assert show(i_) == "_ :: Integer"  #87 (line in Coconut source)
    assert show(Just(one)) == "Just (1 :: Integer)"  #88 (line in Coconut source)
    assert show(plus) == "(+) :: Integer -> Integer -> Integer"  #89 (line in Coconut source)
    assert showExpr(plus(x)) == "(x +)"  #90 (line in Coconut source)
    assert showExpr(added(x, y, times(x, y))) == "(x + y) + x * y"  #91 (line in Coconut source)
    assert showExpr(times(plus(x, y), z)) == "(x + y) * z"  #92 (line in Coconut source)
    assert showExpr(added(x, val(-1))) == "x + (-1)"  #93 (line in Coconut source)
    assert showExpr(f(plus(x, one))) == "f (x + 1)"  #94 (line in Coconut source)
    assert showExpr(plus(f(x), g(f(y)))) == "f x + g (f y)"  #95 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], int]  #96 (line in Coconut source)
    div = value("`div`", (_coconut.operator.floordiv), _coconut.Annotated['_coconut.typing.Callable[[int, int], int]', _coconut_type_expr_12])  #96 (line in Coconut source)
    assert showExpr(div) == "div"  #97 (line in Coconut source)
    assert showExpr(div(x, y)) == "x `div` y"  #98 (line in Coconut source)
    assert showExpr(f(val(Fraction(1, 2), T.cast(T.Any, int)))) == "f (1 % 2)"  #99 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], int]  #100 (line in Coconut source)
    infix = var("<>", _coconut.Annotated['_coconut.typing.Callable[[int, int], int]', _coconut_type_expr_13])  #100 (line in Coconut source)
    assert showExpr(infix(x, plus(x, y))) == "x <> (x + y)"  #101 (line in Coconut source)
    assert showOpExpr("+", plus(x, y)) == "(x + y)"  #102 (line in Coconut source)
    assert showOpExpr("==", plus(x, y)) == "x + y"  #103 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, int, int], int]  #104 (line in Coconut source)
    if_ = value("if", lambda p, a, b: a if p else b, _coconut.Annotated['_coconut.typing.Callable[[bool, int, int], int]', _coconut_type_expr_14])  #104 (line in Coconut source)
    assert showExpr(if_(val(True), x, one)) == "if True then x else 1"  #105 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], _coconut.typing.Sequence[int]]  #106 (line in Coconut source)
    to = value("..", lambda a, b: [*range(a, b + 1),], _coconut.Annotated['_coconut.typing.Callable[[int, int], _coconut.typing.Sequence[int]]', _coconut_type_expr_15])  #106 (line in Coconut source)
    assert showExpr(to(one, x)) == "[1..x]"  #107 (line in Coconut source)
    assert showExpr(to(one, plus(x, one))) == "[1 .. x + 1]"  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show)  #85 (line in Coconut source)


def test_showing_lists() -> None:  #111 (line in Coconut source)
    c, d = var("c", Char), var("d", Char)  #112 (line in Coconut source)
    assert showExpr(cons(c, cons(d, val("")))) == 'c:d:""'  #113 (line in Coconut source)
    assert showExpr(expr("abc")) == '"abc"'  #114 (line in Coconut source)
    assert showExpr(cons(c, expr("ab"))) == 'c:"ab"'  #115 (line in Coconut source)
    assert showExpr(length(cons(c, expr("ab")))) == 'length (c:"ab")'  #116 (line in Coconut source)
    assert showExpr(cons(c, var("cs", str))) == "c:cs"  #117 (line in Coconut source)
    assert showExpr(expr([1, 2, 3])) == "[1,2,3]"  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing_lists)  #111 (line in Coconut source)


def test_expr() -> None:  #121 (line in Coconut source)
    assert show(expr([1, 2])) == "[1,2] :: [Integer]"  #122 (line in Coconut source)
    assert [e.head.name for e in unfoldApp(expr([1, 2]))] == [":", "1", ":"]  #123 (line in Coconut source)
    assert show(expr((1, True))) == "(1,True) :: (Integer,Bool)"  #124 (line in Coconut source)
    assert show(expr(Just(5))) == "Just 5 :: Maybe Integer"  #125 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and Maybe[_coconut.typing.Sequence[int]]  #126 (line in Coconut source)
    assert show(expr(Just([1,]), _coconut.Annotated['Maybe[_coconut.typing.Sequence[int]]', _coconut_type_expr_16])) == "Just [1] :: Maybe [Integer]"  #126 (line in Coconut source)
    _coconut_type_expr_17 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #127 (line in Coconut source)
    assert show(expr([], _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_17])) == "[] :: [Integer]"  #127 (line in Coconut source)
    assert show(expr(Fraction(3, 2))) == "3 % 2 :: Rational"  #128 (line in Coconut source)
    values_ = [  #129 (line in Coconut source)
        1,  #130 (line in Coconut source)
        True,  #131 (line in Coconut source)
        "a'\"\n",  #132 (line in Coconut source)
        [1, 2], [],  #133 (line in Coconut source)
        (1, "a"),  #135 (line in Coconut source)
        Just(Just(1)),  #136 (line in Coconut source)
        Fraction(1, 3), ()]  #137 (line in Coconut source)
    assert [evl(expr(v)) for v in values_] == values_  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expr)  #121 (line in Coconut source)


def test_parts() -> None:  #143 (line in Coconut source)
    e = plus(f(x), plus(one, x))  #144 (line in Coconut source)
    assert shown(values(e)) == ["(+)", "f", "x", "(+)", "1", "x"]  #145 (line in Coconut source)
    assert shown(vars(e)) == ["f", "x", "x"]  #146 (line in Coconut source)
    assert shown(nubVars(e)) == ["x", "f"]  #147 (line in Coconut source)
    assert shown(consts(e)) == ["(+)", "(+)", "1"]  #148 (line in Coconut source)
    assert shown(nubConsts(e)) == ["1", "(+)"]  #149 (line in Coconut source)
    assert shown(unfoldApp(e)) == ["(+)", "f x", "1 + x"]  #150 (line in Coconut source)
    assert shown(subexprs(plus(x, one))) == ["x + 1", "(x +)", "(+)", "x", "1"]  #151 (line in Coconut source)
    assert (size(e), depth(e), height(e)) == (6, 3, 4)  #152 (line in Coconut source)
    assert (arity(plus), arity(plus(x)), arity(x)) == (2, 1, 0)  #153 (line in Coconut source)
    assert hasVar(e) and isGround(plus(one, one)) and not isGround(e)  #154 (line in Coconut source)
    assert isFun(plus(x)) and isApp(e) and isValue(x) and isConst(one) and isVar(x)  #155 (line in Coconut source)
    assert unfold(fold([x, val(True)])) == [x, val(True)]  #156 (line in Coconut source)
    assert unfoldPair(foldPair((x, one))) == (x, one)  #157 (line in Coconut source)
    assert unfoldTrio(foldTrio((x, one, y))) == (x, one, y)  #158 (line in Coconut source)
    assert showExpr(foldPair((x, one))) == "(x,1)"  #159 (line in Coconut source)
    assert "not several expressions" in str(raised(lambda: unfoldPair(x)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #143 (line in Coconut source)


def test_compare() -> None:  #163 (line in Coconut source)
    assert sorted([plus(x, y), plus(x, x), one, x, y, plus(one, one), val(0)]) == [  #164 (line in Coconut source)
        x, y, val(0), one, plus(x, y), plus(x, x), plus(one, one)]  #165 (line in Coconut source)
    assert val(False) < val(True) and var("x", int) == x and var("x", bool) != x  #167 (line in Coconut source)
    assert one != val(1, T.cast(T.Any, float))  #168 (line in Coconut source)
    assert len({plus(x, y), plus(x, y)}) == 1  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compare)  #163 (line in Coconut source)


def test_match() -> None:  #172 (line in Coconut source)
    assert match_(plus(one, times(x, y)), plus(x, y)) == Just({x: one, y: times(x, y)})  #173 (line in Coconut source)
    assert match_(plus(one, one), plus(x, x)) == Just({x: one})  #174 (line in Coconut source)
    assert match_(plus(one, y), plus(x, x)) == nothing  #175 (line in Coconut source)
    assert match_(val(True), x) == nothing  #176 (line in Coconut source)
    assert matchWith({x: one}, plus(one, y), plus(x, y)) == Just({x: one, y: y})  #177 (line in Coconut source)
    assert matchWith({x: y}, plus(one, y), plus(x, y)) == nothing  #178 (line in Coconut source)
    assert match_(plus(one, y), f(y)) == Just({f: plus(one), y: y})  #179 (line in Coconut source)
    assert (isInstanceOf)(plus(one, one), x) and not (isInstanceOf)(x, one)  #180 (line in Coconut source)
    assert (encompasses)(x, plus(one, one))  #181 (line in Coconut source)
    assert (hasInstanceOf)(f(plus(one, one)), plus(x, x))  #182 (line in Coconut source)
    assert not (hasInstanceOf)(f(plus(one, y)), plus(x, x))  #183 (line in Coconut source)
    assert (isSubexprOf)(one, f(one)) and not (isSubexprOf)(x, f(one))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_match)  #172 (line in Coconut source)


def test_substitution() -> None:  #187 (line in Coconut source)
    e = plus(plus(x, y), x)  #188 (line in Coconut source)
    assert showExpr(substituteValues(e, {x: one, y: x})) == "(1 + x) + 1"  #189 (line in Coconut source)
    assert showExpr(substituteSubexprs(e, {plus(x, y): z})) == "z + x"  #190 (line in Coconut source)
    assert showExpr(renameVarsBy((_coconut_complex_partial(_coconut.operator.add, {1: "'"}, 2, ())), e)) == "(x' + y') + x'"  #191 (line in Coconut source)
    assert showExpr(mapVars(const(one), e)) == "(1 + 1) + 1"  #192 (line in Coconut source)
    assert showExpr(mapConsts(const(times), e)) == "(x * y) * x"  #193 (line in Coconut source)
    assert showExpr(  #194 (line in Coconut source)
        mapSubexprs(lambda s: f(s) if s == y else None, e)  #195 (line in Coconut source)
        ) == "(x + f y) + x"  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_substitution)  #187 (line in Coconut source)


def test_holes() -> None:  #199 (line in Coconut source)
    e = added(i_, i_, x)  #200 (line in Coconut source)
    assert holes(e) == [i_, i_] and nubHoles(e) == [i_,]  #201 (line in Coconut source)
    assert hasHole(e) and isComplete(x) and isHole(i_) and not isHole(x)  #202 (line in Coconut source)
    assert showExpr(fill(e, [one, y])) == "(1 + y) + x"  #203 (line in Coconut source)
    assert showExpr(fill(e, [one,])) == "(1 + _) + x"  #204 (line in Coconut source)
    assert showExpr(fill(e, [one, val(True)])) == "(1 + _) + x"  #205 (line in Coconut source)
    assert shown([*_coconut_iter_getitem(listVars("x", int), _coconut.slice(None, 5)),]) == ["x", "y", "z", "x'", "y'"]  #206 (line in Coconut source)
    assert shown([*_coconut_iter_getitem(listVarsAsTypeOf("i", x), _coconut.slice(None, 2)),]) == ["i", "j"]  #207 (line in Coconut source)
    assert typ(varAsTypeOf("p", val(True))) == typ(val(True))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_holes)  #199 (line in Coconut source)


def test_canonicalize() -> None:  #211 (line in Coconut source)
    assert [  #212 (line in Coconut source)
        showExpr(canonicalize(e))  #213 (line in Coconut source)
        for e in [  #214 (line in Coconut source)
            plus(x, y),  #215 (line in Coconut source)
            plus(y, x),  #216 (line in Coconut source)
            plus(y, y),  #217 (line in Coconut source)
            plus(j, plus(val(0), f(i))),  #218 (line in Coconut source)
            plus(plus(g(y), f(x)), g(x))]  #219 (line in Coconut source)
        ] == ["x + y", "x + y", "x + x", "x + (0 + f y)", "(f x + g y) + f y"]  #221 (line in Coconut source)
    assert canonicalization(added(y, x, y)) == {y: x, x: y}  #222 (line in Coconut source)
    assert isCanonical(plus(x, y)) and not isCanonical(plus(y, x))  #223 (line in Coconut source)
    assert showExpr(canonicalizeWith(const("ijkl"), plus(x, y))) == "i + j"  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canonicalize)  #211 (line in Coconut source)


@pytest.mark.parametrize(  #227 (line in Coconut source)
    "e, expected", [  #228 (line in Coconut source)
        (i_, ["x",]),  #230 (line in Coconut source)
        (added(i_, i_), ["x + y", "x + x"]), (  #231 (line in Coconut source)
            added(i_, i_, i_),  #233 (line in Coconut source)
            ["(x + y) + z", "(x + y) + x", "(x + y) + y", "(x + x) + y", "(x + x) + x"]),  #234 (line in Coconut source)
        (added(i_, ord_(c_)), ["x + ord c",]),  #236 (line in Coconut source)
        (added(i_, i_, ord_(c_)), ["(x + y) + ord c", "(x + x) + ord c"]), (  #237 (line in Coconut source)
            added(i_, i_, length(cons(c_, cons(c_, val(""))))), [  #239 (line in Coconut source)
                '(x + y) + length (c:d:"")',  #241 (line in Coconut source)
                '(x + y) + length (c:c:"")',  #242 (line in Coconut source)
                '(x + x) + length (c:d:"")',  #243 (line in Coconut source)
                '(x + x) + length (c:c:"")']),  #244 (line in Coconut source)
        (val(0), ["0",]),  #247 (line in Coconut source)
        (added(i_, i, j, i_), ["((x + i) + j) + y", "((x + i) + j) + x"]),  #248 (line in Coconut source)
        (added(i, j), ["i + j",])])  #249 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
def test_canonical_variations(e: Expr, expected: _coconut.typing.Sequence[str]) -> None:  #252 (line in Coconut source)
    assert shown(canonicalVariations(e)) == expected  #253 (line in Coconut source)
    assert showExpr(mostGeneralCanonicalVariation(e)) == expected[0]  #254 (line in Coconut source)
    assert showExpr(mostSpecificCanonicalVariation(e)) == expected[-1]  #255 (line in Coconut source)



def test_names() -> None:  #258 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #259 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[int]]  #259 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[bool]  #259 (line in Coconut source)
    _coconut_type_expr_21 = lambda: not TYPE_CHECKING and Maybe[bool]  #259 (line in Coconut source)
    _coconut_type_expr_22 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int])  #259 (line in Coconut source)
    _coconut_type_expr_23 = lambda: not TYPE_CHECKING and (  #259 (line in Coconut source)
            _coconut.typing.Tuple[int, bool])  #262 (line in Coconut source)
    _coconut_type_expr_24 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int, int])  #259 (line in Coconut source)
    _coconut_type_expr_25 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #259 (line in Coconut source)
    _coconut_type_expr_26 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[()])  #259 (line in Coconut source)
    _coconut_type_expr_27 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #259 (line in Coconut source)
    assert [  #259 (line in Coconut source)
        name(tp)  #260 (line in Coconut source)
        for tp in [  #261 (line in Coconut source)
            int, bool, str, _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_18], _coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[int]]', _coconut_type_expr_19], _coconut.Annotated['_coconut.typing.Optional[bool]', _coconut_type_expr_20], _coconut.Annotated['Maybe[bool]', _coconut_type_expr_21], _coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_22], _coconut.Annotated['(_coconut.tuple[int, bool])', _coconut_type_expr_23], _coconut.Annotated['(_coconut.tuple[int, int, int])', _coconut_type_expr_24], _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_25],  #262 (line in Coconut source)
            Fraction, float, _coconut.Annotated['(_coconut.tuple[()])', _coconut_type_expr_26], _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_27]]  #264 (line in Coconut source)
        ] == [  #266 (line in Coconut source)
        "x", "p", "cs", "xs", "xss", "x", "mp", "xy", "xp", "xyz", "f", "q", "x", "u",  #267 (line in Coconut source)
        "css"]  #268 (line in Coconut source)
    firsts = [  #270 (line in Coconut source)
        [*_coconut_iter_getitem(variableNamesFromTemplate(s), _coconut.slice(None, 4)),]  #271 (line in Coconut source)
        for s in ["x", "xs", "xy", "x1", "mx", "y", "xyz"]]  #272 (line in Coconut source)
    assert firsts == [  #274 (line in Coconut source)
        ["x", "y", "z", "x'"],  #275 (line in Coconut source)
        ["xs", "ys", "zs", "xs'"],  #276 (line in Coconut source)
        ["xy", "zw", "xy'", "zw'"],  #277 (line in Coconut source)
        ["x1", "x2", "x3", "x4"],  #278 (line in Coconut source)
        ["mx", "mx'", "mx''", "mx'''"],  #279 (line in Coconut source)
        ["y", "y1", "y2", "y3"],  #280 (line in Coconut source)
        ["xyz", "uvw", "xyz'", "uvw'"]]  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #258 (line in Coconut source)


def test_instances() -> None:  #285 (line in Coconut source)
    assert evl(mkEquation([], one, one)) is True  #286 (line in Coconut source)
    assert evl(mkComparisonLE([], expr([1, 2]), expr([1, 3]))) is True  #287 (line in Coconut source)
    assert evl(mkComparisonLT([], one, one)) is False  #288 (line in Coconut source)
    assert mkEquation([], plus, plus) == val(False)  #289 (line in Coconut source)
    divides = mkOrdLessEqual(lambda a, b: b % a == 0, int)  #290 (line in Coconut source)
    assert evl(mkComparisonLE(divides, val(2), val(3))) is False  #291 (line in Coconut source)
    assert evl(mkComparisonLT(divides, val(2), val(4))) is True  #292 (line in Coconut source)
    parity = mkEq(lambda a, b: a % 2 == b % 2, int)  #293 (line in Coconut source)
    assert evl(mkEquation(parity, val(2), val(4))) is True  #294 (line in Coconut source)
    backwards = mkOrd(lambda a, b: LT() if a > b else EQ() if a == b else GT(), int)  #295 (line in Coconut source)
    assert evl(mkComparisonLT(backwards, val(2), val(1))) is True  #296 (line in Coconut source)
    assert isOrd([], one) and isEqOrd([], val("a")) and not isEq([], plus)  #297 (line in Coconut source)
    assert isEqT([], typ(val(1j))) and not isOrdT([], typ(val(1j)))  #298 (line in Coconut source)
    assert lookupName([], expr([1,])) == "xs"  #299 (line in Coconut source)
    assert lookupName(mkNameWith("n", int), one) == "n"  #300 (line in Coconut source)
    assert shown([*_coconut_iter_getitem(listVarsWith(reifyName(bool), val(True)), _coconut.slice(None, 2)),]) == ["p", "q"]  #301 (line in Coconut source)
    assert findValidApp([ord_, plus], one) == Just(plus(one))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #285 (line in Coconut source)


def test_triexpr() -> None:  #305 (line in Coconut source)
    rules = Triexpr.fromList([  #306 (line in Coconut source)
            (plus(x, y), "sum"),  #308 (line in Coconut source)
            (plus(x, x), "double"),  #309 (line in Coconut source)
            (plus(one, x), "next"),  #310 (line in Coconut source)
            (f(x), "call"),  #311 (line in Coconut source)
            (times(x, y), "product"),  #312 (line in Coconut source)
            (x, "anything")])  #313 (line in Coconut source)
    assert sorted((name for _, _, name in Triexpr.lookup(plus(one, one), rules))) == [  #316 (line in Coconut source)
        "anything", "call", "double", "next", "sum"]  #317 (line in Coconut source)
    assert [(showExpr(e), name) for e, known, name in Triexpr.lookup(times(x, one), rules)] == [  #319 (line in Coconut source)
        ("x", "anything"), ("f x", "call"), ("x * y", "product")]  #320 (line in Coconut source)
    known = [  #322 (line in Coconut source)
        known for _, known, name in Triexpr.lookup(plus(one, z), rules) if name == "next"]  #323 (line in Coconut source)
    assert known == [{x: z},]  #325 (line in Coconut source)
    lengths = Triexpr.map(len, rules)  #326 (line in Coconut source)
    assert sorted((n for _, n in Triexpr.toList(lengths))) == [3, 4, 4, 6, 7, 8]  #327 (line in Coconut source)
    both = Triexpr.merge(rules, Triexpr.unit(one, "one"))  #328 (line in Coconut source)
    assert [name for _, _, name in Triexpr.lookup(one, both)] == ["anything", "one"]  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_triexpr)  #305 (line in Coconut source)
