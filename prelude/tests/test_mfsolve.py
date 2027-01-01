#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5146b5d1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_mfsolve.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Math.MFSolve, most of which are the mfsolve package's own."""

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



import itertools  #3 (line in Coconut source)
import math  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import show  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.Control.Monad.Identity import runIdentity  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.num import cos  #14 (line in Coconut source)
from prelude.base.num import sin  #14 (line in Coconut source)
from prelude.base.num import sqrt  #14 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Control.Monad import sequence_  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Math.MFSolve")  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Math.MFSolve import *  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Math.MFSolve import _coconut_op_U3d_U3d_U3d  #18 (line in Coconut source)
from prelude.Math.MFSolve import _coconut_op_U3d_U26_U3d  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)


a, b, c, d, x, y = map(makeVariable, "abcdxy")  #22 (line in Coconut source)

#: -- what variables are that no equation says anything about
_else = _coconut_frozendict({"a": 0.897, "b": 0.905, "c": -0.585, "d": 0.018, "x": -0.3628, "y": 0.887})  #25 (line in Coconut source)

_systems: T.Mapping[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]] = _coconut_frozendict({"linear": [  #27 (line in Coconut source)
        (3 * a + 2 * b - c, 1),  #29 (line in Coconut source)
        (2 * a - 2 * b + 4, -2),  #30 (line in Coconut source)
        (-a + b / 2 - c, 0)],  #31 (line in Coconut source)
    "sine": [  #33 (line in Coconut source)
        (2 * sin(0.3 * a - 2 * b + math.pi / 8), -1.42),  #34 (line in Coconut source)
        (3 * a + 2 * b, 7)],  #35 (line in Coconut source)
    "same period": [  #37 (line in Coconut source)
        (a, 2 * b),  #38 (line in Coconut source)
        (2 * sin(a + 0.1) + 3 * cos(2 * b + 0.1), -0.524)],  #39 (line in Coconut source)
    "substitution": [  #41 (line in Coconut source)
        (2 * x + 3 * y, -0.524),  #42 (line in Coconut source)
        (a, 2 * b),  #43 (line in Coconut source)
        (x, sin(a + 0.1)),  #44 (line in Coconut source)
        (y, cos(2 * b + 0.1))],  #45 (line in Coconut source)
    "angle and amplitude": [  #47 (line in Coconut source)
        (a * sin(b + c + 0.1), 5),  #48 (line in Coconut source)
        (a * cos(b + c + 0.2), 6),  #49 (line in Coconut source)
        (b + 2 * c, 3)],  #50 (line in Coconut source)
    "nonlinear": [  #52 (line in Coconut source)
        (sqrt(a) * (b + sin(2 * c)), 0.243),  #53 (line in Coconut source)
        (a - b, 1),  #54 (line in Coconut source)
        (a + b, 3)],  #55 (line in Coconut source)
    "nonlinear to trigonometric": [  #57 (line in Coconut source)
        (2 * sin(2 * c * sqrt(b)), a),  #58 (line in Coconut source)
        (a - b, 1),  #59 (line in Coconut source)
        (a + b, 3)],  #60 (line in Coconut source)
    "trigonometric to linear": [  #62 (line in Coconut source)
        (sin(a + b * 2), c),  #63 (line in Coconut source)
        (2 * a + 4 * b, math.pi / 8),  #64 (line in Coconut source)
        (b, 2 * c)],  #65 (line in Coconut source)
    "rotation": [  #67 (line in Coconut source)
        (cos(a) * x - sin(a) * y, 10),  #68 (line in Coconut source)
        (sin(a) * x + cos(a) * y, 13),  #69 (line in Coconut source)
        (x, d * sin(b)),  #70 (line in Coconut source)
        (y, d * cos(b)),  #71 (line in Coconut source)
        (b, math.pi / 3)]})  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def solved(equations: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #77 (line in Coconut source)
    return _coconut_tail_call_of(execSolver)(sequence_([(_coconut_op_U3d_U3d_U3d)(p, q) for p, q in equations]), noDeps)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solved)  #77 (line in Coconut source)


def deps_after(m: T.Any, deps: Dependencies) -> Dependencies:  #81 (line in Coconut source)
    return T.cast(T.Any, execSolver(m, deps)).x  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deps_after)  #81 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def value(e: T.Any, known: T.Mapping[str, float]) -> float:  #85 (line in Coconut source)
    return _coconut_tail_call_of(evalExpr)(known.__getitem__, toSimple(e + makeConstant(0)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #85 (line in Coconut source)


@pytest.mark.parametrize("name", _systems)  #89 (line in Coconut source)
@_coconut_lazy_annotated  #90 (line in Coconut source)
def test_systems(name: str) -> None:  #90 (line in Coconut source)
    """Any order of the equations solves them."""  #91 (line in Coconut source)

    @_coconut_tco  #93 (line in Coconut source)
    def wrong(equations: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #93 (line in Coconut source)
        result = solved(equations)  #94 (line in Coconut source)
        if not (isinstance)(result, Right):  #95 (line in Coconut source)
            return _coconut_tail_call_of(show)(result)  #96 (line in Coconut source)
        deps = result.x  #97 (line in Coconut source)
        if nonlinearEqs(deps) or dependendVars(deps):  #98 (line in Coconut source)
            return _coconut_tail_call_of(show)(deps)  #99 (line in Coconut source)
        known = {**_else, **dict(knownVars(deps))}  #100 (line in Coconut source)
        off = [abs(value(p, known) - value(q, known)) for p, q in equations]  #101 (line in Coconut source)
        if max(off) > 1e-9:  #102 (line in Coconut source)
            return _coconut_tail_call_of(show)(deps)  #102 (line in Coconut source)
        return None  #102 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrong, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #93 (line in Coconut source)


    assert (  #104 (line in Coconut source)
        [wrong(es) for es in itertools.permutations(_systems[name]) if wrong(es)] == [])  #105 (line in Coconut source)



def test_errors() -> None:  #109 (line in Coconut source)
    twice = solved([(a + b, 1), (2 * a + 2 * b, 2)])  #110 (line in Coconut source)
    assert (isinstance)(twice, Left) and (isinstance)(twice.x, RedundantEq)  #111 (line in Coconut source)
    wrong = solved([(a + b, 1), (2 * a + 2 * b, 4)])  #112 (line in Coconut source)
    assert show(wrong.x).startswith("Inconsistent equations, off by -2.0.")  #113 (line in Coconut source)
    assert (isinstance)(solved([(a, 1), (b, 2)]), Right)  #114 (line in Coconut source)
    assert "off by" in str(raised(lambda: unsafeSolve(noDeps, (seqM)(((_coconut_op_U3d_U3d_U3d)(a, 1)), ((_coconut_op_U3d_U3d_U3d)(a, 2))))))  #115 (line in Coconut source)
    assert show(UndefinedVar("a")) == "Variable is undefined: a"  #116 (line in Coconut source)
    assert show(UnknownVar("a", 2)) == "Value of variable not known: a = 2"  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #109 (line in Coconut source)


@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def equations() -> MFSolver[str, T.Any]:  #121 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d)(2 * x + y, 5))  #122 (line in Coconut source)
    before = await getKnownM("x")  #123 (line in Coconut source)
    there = await varDefinedM("x")  #124 (line in Coconut source)
    await ((_coconut_op_U3d_U3d_U3d)(x - y, 1))  #125 (line in Coconut source)
    await ignore((_coconut_op_U3d_U3d_U3d)(x + y, 3))  #126 (line in Coconut source)
    await ((_coconut_op_U3d_U26_U3d)((x, a), (2, 7)))  #127 (line in Coconut source)
    known = await getValue("y")  #128 (line in Coconut source)
    missing = await getKnownM("c")  #129 (line in Coconut source)
    return pure((before, there, known, missing, await getValue("a")))  #130 (line in Coconut source)



def test_solver(capsys: T.Any) -> None:  #133 (line in Coconut source)
    before, there, known, missing, last = unsafeSolve(noDeps, equations())  #134 (line in Coconut source)
    assert before == Left(["y",]) and there and missing == Left([])  #135 (line in Coconut source)
    assert (known, last) == (1, 7)  #136 (line in Coconut source)
    assert evalSolver(getValue("x"), noDeps) == Left(UndefinedVar("x"))  #137 (line in Coconut source)
    unIO(showVars(solved([(a, 2), (sin(b), c * c)])))  #138 (line in Coconut source)
    assert capsys.readouterr().out.splitlines()[0] == "a = 2.0"  #139 (line in Coconut source)
    assert runSolver(dependencies, noDeps) == Right((noDeps, noDeps))  #140 (line in Coconut source)
    assert runIdentity(unsafeSolveT(noDeps, (asActionOf)(pure(3), equations()))) == 3  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_solver)  #133 (line in Coconut source)


def test_eliminate() -> None:  #144 (line in Coconut source)
    deps = solved([(a, b + c), (d, 2 * b)]).x  #145 (line in Coconut source)
    rest, gone = eliminate(deps, "b")  #146 (line in Coconut source)
    known = solved([(d, 4), (c, 1)]).x  #147 (line in Coconut source)
    assert len(gone) == 1  #148 (line in Coconut source)
    assert not any((hasVar("b", makeVariable(v)) for v, _ in dependendVars(rest)))  #149 (line in Coconut source)
    both = [  #150 (line in Coconut source)
        e - makeVariable(v) for v, e in ((v, Expr(e)) for v, e in dependendVars(rest))]  #151 (line in Coconut source)
    values = dict(  #153 (line in Coconut source)
        knownVars(  #154 (line in Coconut source)
            deps_after(sequence_([(_coconut_op_U3d_U3d_U3d)(e, 0) for e in both] + [(_coconut_op_U3d_U3d_U3d)(d, 4), (_coconut_op_U3d_U3d_U3d)(c, 1)]), noDeps)))  #155 (line in Coconut source)
    assert values["a"] == 3 and len(known.linear) == 2  #158 (line in Coconut source)
    sines = solved([(a, sin(b)), (c, sin(b) + 1), (x * y, 3)]).x  #159 (line in Coconut source)
    assert [len(eliminate(sines, v)[1]) for v in "abcx"] == [1, 2, 1, 1]  #160 (line in Coconut source)
    left, gone2 = (  #161 (line in Coconut source)
        deps_after(eliminateM("a"), sines),  #162 (line in Coconut source)
        T.cast(T.Any, runSolver(eliminateM("a"), sines)).x[0])  #163 (line in Coconut source)
    assert len(nonlinearEqs(left)) == 2 and len(gone2) == 1  #165 (line in Coconut source)
    assert not any((hasVar("a", e) for e in nonlinearEqs(left)))  #166 (line in Coconut source)
    assert varDefined("a", deps) and not varDefined("z", deps)  #167 (line in Coconut source)
    assert getKnown("a", solved([(a, 3),]).x) == Right(3)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_eliminate)  #144 (line in Coconut source)


def test_expressions() -> None:  #171 (line in Coconut source)
    assert [show(e) for e in (2 * a + 1, a - 3 * b, sin(a + 1) * 2, a / b, a**b, a * (b + 1))] == [  #172 (line in Coconut source)
        "1 + 2*a",  #173 (line in Coconut source)
        "a - 3*b",  #174 (line in Coconut source)
        "2*sin(1 + a)",  #175 (line in Coconut source)
        "a/b",  #176 (line in Coconut source)
        "a**b",  #177 (line in Coconut source)
        "a*(1 + b)"]  #178 (line in Coconut source)
    assert show(makeVariable(SimpleVar("v")) + 1) == "1 + v"  #180 (line in Coconut source)
    e = a * b + sin(a) + abs(a) - 2  #181 (line in Coconut source)
    values = {"a": -3, "b": 4}  #182 (line in Coconut source)
    assert value(e, values) == pytest.approx(-12 + math.sin(-3) + 3 - 2)  #183 (line in Coconut source)
    assert mapExpr((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), _coconut_partial((_coconut.operator.add), "v"), a + 1) == makeVariable("va") + 2  #184 (line in Coconut source)
    assert mapSimple(ident, const("z"), toSimple(a)) == toSimple(makeVariable("z"))  #185 (line in Coconut source)
    assert fromSimple(toSimple(a + 2 * b + 1)) == a + 2 * b + 1  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions)  #171 (line in Coconut source)
