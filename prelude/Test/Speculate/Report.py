#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf5c912d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/Speculate/Report.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.Report: finds the laws, and prints them.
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



from colorsys import hsv_to_rgb  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.classes import fail  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.Control.Monad import mapM_  #11 (line in Coconut source)
from prelude.Control.Monad import when  #11 (line in Coconut source)
from prelude.Data.Express.Utils import boolTy  #12 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #12 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.Speculate.Args")  # NOQA (most of it)  #14 (line in Coconut source)
from prelude.Test.Speculate.Args import *  # NOQA (most of it)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it)  #14 (line in Coconut source)
from prelude.Test.Speculate.CondReason import CondEquation  #15 (line in Coconut source)
from prelude.Test.Speculate.CondReason import finalCondEquations  #15 (line in Coconut source)
from prelude.Test.Speculate.Engine import conditionalTheoryFromThyAndReps  #16 (line in Coconut source)
from prelude.Test.Speculate.Engine import distinctFromSchemas  #16 (line in Coconut source)
from prelude.Test.Speculate.Engine import psortBy  #16 (line in Coconut source)
from prelude.Test.Speculate.Engine import semiTheoryFromThyAndReps  #16 (line in Coconut source)
from prelude.Test.Speculate.Engine import theoryAndRepresentativesFromAtoms  #16 (line in Coconut source)
from prelude.Test.Speculate.Reason import Equation  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import equivalentInstance  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import finalEquations  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import showThy  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import Thy  #23 (line in Coconut source)
from prelude.Test.Speculate.SemiReason import finalSemiEquations  #30 (line in Coconut source)
from prelude.System.IO import IO  #31 (line in Coconut source)
from prelude.System.IO import putStr  #31 (line in Coconut source)
from prelude.System.IO import putStrLn  #31 (line in Coconut source)


@do  #34 (line in Coconut source)
@_coconut_lazy_annotated  #35 (line in Coconut source)
async def report(args: Args) -> IO[Unit]:  #35 (line in Coconut source)
    """
    report :: Args -> IO ()
    -- finds laws about the constants, and prints them
    """  #39 (line in Coconut source)
    tests = Testing(computeInstances(args), args.maxTests)  #40 (line in Coconut source)
    first = atoms(args, tests)  #41 (line in Coconut source)
    await _put_args(args)  #42 (line in Coconut source)
    await when(args.showConstants, _put_lines([str(e) for e in first[0]]))  #43 (line in Coconut source)
    await _put_lines(_missing_instances(args, tests))  #44 (line in Coconut source)
    wrong = instanceErrors(tests, types(args))  #45 (line in Coconut source)
    await _put_lines([("Warning: " if args.force else "Error: ") + s for s in wrong])  #46 (line in Coconut source)
    if wrong and not args.force:  #47 (line in Coconut source)
        await putStrLn("There were instance errors, refusing to run.")  #48 (line in Coconut source)
        await putStrLn("Use `--force` or `Args(force=True)` to ignore instance errors.")  #49 (line in Coconut source)
        await fail("Test.Speculate: exiting")  #50 (line in Coconut source)
    thy, tiers = theoryAndRepresentativesFromAtoms(  #51 (line in Coconut source)
        tests, args.maxSize, first, _coconut_partial(keepExpr, args))  #52 (line in Coconut source)
    es = [e for tier in tiers for e in tier]  #54 (line in Coconut source)
    await when(args.showTheory, putStrLn(showThy(thy)))  #55 (line in Coconut source)
    counted = await _put_laws(args, tests, thy, es)  #56 (line in Coconut source)
    await when(args.showCounts, _put_lines(counted))  #57 (line in Coconut source)
    await _put_classes(args, tests, thy, es)  #58 (line in Coconut source)
    # (not `when`, as the graph takes long, and would be made for nothing)
    return _put_dot(args, tests, thy, es) if args.showDot else pure(())  #60 (line in Coconut source)



@do  #63 (line in Coconut source)
@_coconut_lazy_annotated  #64 (line in Coconut source)
async def _put_laws(args: Args, tests: Testing, thy: Thy, es: _coconut.typing.Sequence[Expr]) -> IO[_coconut.typing.Sequence[str]]:  #64 (line in Coconut source)
    """Prints the laws of each kind, and gives how many there are."""  #65 (line in Coconut source)
    equations = finalEquations(  #66 (line in Coconut source)
        _coconut_partial(shouldShowEquation, args), tests.instances, thy  #67 (line in Coconut source)
        ) if args.showEquations else []  #68 (line in Coconut source)
    await when(args.showEquations, putStrLn(prettyEquations(equations)))  #69 (line in Coconut source)
    inequalities = finalSemiEquations(  #70 (line in Coconut source)
        _coconut_partial(shouldShowEquation, args),  #71 (line in Coconut source)
        tests.instances,  #72 (line in Coconut source)
        _coconut_partial(equivalentInstance, thy),  #73 (line in Coconut source)
        semiTheoryFromThyAndReps(  #74 (line in Coconut source)
            tests,  #75 (line in Coconut source)
            args.maxVars,  #76 (line in Coconut source)
            thy,  #77 (line in Coconut source)
            [e for e in es if e.size <= computeMaxSemiSize(args)])  #78 (line in Coconut source)
        ) if args.showSemiequations else []  #80 (line in Coconut source)
    await when(args.showSemiequations, putStrLn(prettySemiEquations(inequalities)))  #81 (line in Coconut source)
    conditional = finalCondEquations(  #82 (line in Coconut source)
        _coconut_partial(shouldShowConditionalEquation, args, tests),  #83 (line in Coconut source)
        conditionalTheoryFromThyAndReps(  #84 (line in Coconut source)
            tests, args.maxVars, computeMaxCondSize(args), thy, es)  #85 (line in Coconut source)
        ) if reallyShowConditions(args) else []  #87 (line in Coconut source)
    await when(reallyShowConditions(args), putStrLn(prettyCondEquations(conditional)))  #88 (line in Coconut source)
    return pure([  #89 (line in Coconut source)
            f"#-{name} = {len(laws)}"  #91 (line in Coconut source)
            for name, laws, shown in [  #92 (line in Coconut source)
                ("equations     ", equations, args.showEquations),  #93 (line in Coconut source)
                ("semi-equations", inequalities, args.showSemiequations),  #94 (line in Coconut source)
                ("cond-equations", conditional, reallyShowConditions(args))]  #95 (line in Coconut source)
            if shown])  #97 (line in Coconut source)



@_coconut_tco  #102 (line in Coconut source)
def _put_lines(lines: _coconut.typing.Sequence[str]) -> IO[Unit]:  #102 (line in Coconut source)
    """Lines and an empty one, if there are any."""  #103 (line in Coconut source)
    return _coconut_tail_call_of(when)(len(lines) > 0, putStr("".join([line + "\n" for line in [*lines, ""]])))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_lines)  #102 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _put_args(args: Args) -> IO[Unit]:  #107 (line in Coconut source)
    _coconut_where_semi_0 = computeMaxSemiSize(args)  #135 (line in Coconut source)
    _coconut_where_cond_0 = computeMaxCondSize(args)  #136 (line in Coconut source)


    # Checking the instances:


    return _coconut_tail_call_of(when)(  #107 (line in Coconut source)
        args.showArgs,  #108 (line in Coconut source)
        _put_lines([  #109 (line in Coconut source)
                f"{name:<14} = {n:>4}{note}"  #111 (line in Coconut source)
                for name, n, note, shown in [  #112 (line in Coconut source)
                    ("max expr size", args.maxSize, "", True),  #113 (line in Coconut source)
                    ("  |- on ineqs", _coconut_where_semi_0, "", _coconut_where_semi_0 != args.maxSize),  #114 (line in Coconut source)
                    ("  |- on conds", _coconut_where_cond_0, "", _coconut_where_cond_0 != args.maxSize),  #115 (line in Coconut source)
                    ("max expr depth", (((0 if _coconut_x is None else _coconut_x) for _coconut_x in (args.maxDepth,)).__next__() if TYPE_CHECKING else (lambda _coconut_x: (0 if _coconut_x is None else _coconut_x))(args.maxDepth)), "", args.maxDepth is not None),  #116 (line in Coconut source)
                    ("max  #-tests", args.maxTests, "", True), (  #117 (line in Coconut source)
                        "min  #-tests",  #119 (line in Coconut source)
                        args.minTests(args.maxTests),  #120 (line in Coconut source)
                        "  (to consider p ==> q true)",  #121 (line in Coconut source)
                        args.showConditions), (  #122 (line in Coconut source)
                        "max  #-vars",  #125 (line in Coconut source)
                        args.maxVars,  #126 (line in Coconut source)
                        "  (for inequational and conditional laws)",  #127 (line in Coconut source)
                        True)]  #128 (line in Coconut source)
                if shown]))  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_args)  #107 (line in Coconut source)


def _missing_instances(args: Args, tests: Testing) -> _coconut.typing.Sequence[str]:  #142 (line in Coconut source)
    return [f"Warning: no {name} instance for {t}, {what} of this type will not be considered"  #143 (line in Coconut source)
        for name, what, missing in [  #144 (line in Coconut source)
            ("Listable", "variables", lambda t: tests.tiersFor(t) is None),  #145 (line in Coconut source)
            ("Eq", "equations", lambda t: tests.comparison("==", t) is None),  #146 (line in Coconut source)
            ("Ord", "inequations", lambda t: tests.comparison("<=", t) is None)]  #147 (line in Coconut source)
        for t in types(args)  #149 (line in Coconut source)
        if not isFunTy(t) and missing(t)]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing_instances)  #142 (line in Coconut source)


def instanceErrors(tests: Testing, ts: _coconut.typing.Sequence[TypeRep]) -> _coconut.typing.Sequence[str]:  #154 (line in Coconut source)
    """
    instanceErrors :: Instances -> Int -> [TypeRep] -> [String]
    -- what's wrong with how the values of these types are compared
    """  #158 (line in Coconut source)
    return [s for t in ts if tests.tiersFor(t) is not None for s in _errors_of(tests, t)]  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instanceErrors)  #154 (line in Coconut source)


def _errors_of(tests: Testing, t: TypeRep) -> _coconut.typing.Sequence[str]:  #162 (line in Coconut source)
    _coconut_where_eq_0 = tests.comparison("==", t)  #183 (line in Coconut source)
    _coconut_where_le_0 = tests.comparison("<=", t)  #184 (line in Coconut source)
    _coconut_where_ty_0 = f"{t} -> {t} -> Bool"  #185 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0, _coconut_where_z_0 = (Value("_" + name, t, undefinedVar) for name in "xyz")  #186 (line in Coconut source)
    _coconut_where__eq_0 = (val(False) if _coconut_where_eq_0 is None else _coconut_where_eq_0)  #187 (line in Coconut source)
    _coconut_where__le_0 = (val(False) if _coconut_where_le_0 is None else _coconut_where_le_0)  #188 (line in Coconut source)
    _coconut_where_wrong_eq_0 = [] if _coconut_where_eq_0 is None else [  #189 (line in Coconut source)
        what for what, law in [  #190 (line in Coconut source)
            ("not reflexive", _coconut_where__eq_0(_coconut_where_x_0, _coconut_where_x_0)),  #191 (line in Coconut source)
            ("not symmetric", _same(_coconut_where__eq_0(_coconut_where_x_0, _coconut_where_y_0), _coconut_where__eq_0(_coconut_where_y_0, _coconut_where_x_0))),  #192 (line in Coconut source)
            ("not transitive", _implies(_and(_coconut_where__eq_0(_coconut_where_x_0, _coconut_where_y_0), _coconut_where__eq_0(_coconut_where_y_0, _coconut_where_z_0)), _coconut_where__eq_0(_coconut_where_x_0, _coconut_where_z_0)))]  #193 (line in Coconut source)
        if not tests.isTrue(law)]  #195 (line in Coconut source)
    _coconut_where_wrong_ord_0 = [] if _coconut_where_le_0 is None else [  #197 (line in Coconut source)
        what for what, law in [  #198 (line in Coconut source)
            ("not reflexive", _coconut_where__le_0(_coconut_where_x_0, _coconut_where_x_0)), (  #199 (line in Coconut source)
                "not antisymmetric",  #201 (line in Coconut source)
                _implies(_and(_coconut_where__le_0(_coconut_where_x_0, _coconut_where_y_0), _coconut_where__le_0(_coconut_where_y_0, _coconut_where_x_0)), _coconut_where__eq_0(_coconut_where_x_0, _coconut_where_y_0))),  #202 (line in Coconut source)
            ("not transitive", _implies(_and(_coconut_where__le_0(_coconut_where_x_0, _coconut_where_y_0), _coconut_where__le_0(_coconut_where_y_0, _coconut_where_z_0)), _coconut_where__le_0(_coconut_where_x_0, _coconut_where_z_0)))]  #204 (line in Coconut source)
        if not tests.isTrue(law) and (_coconut_where_eq_0 is not None or what != "not antisymmetric")]  #206 (line in Coconut source)


    return ([*([f"(==) :: {_coconut_where_ty_0}  is not an equivalence ({', '.join(_coconut_where_wrong_eq_0)})",] if  #165 (line in Coconut source)
                _coconut_where_wrong_eq_0 else []), *(  #166 (line in Coconut source)
                [f"(<=) :: {_coconut_where_ty_0}  is not an ordering ({', '.join(_coconut_where_wrong_ord_0)})",] if  #169 (line in Coconut source)
                _coconut_where_wrong_ord_0 else []), *([  #170 (line in Coconut source)
                    f"(==) and (<=) :: {_coconut_where_ty_0} are inconsistent: "  #174 (line in Coconut source)
                    + "(x == y) /= (x <= y && y <= x)",] if  #175 (line in Coconut source)
                _coconut_where_eq_0 is not None and _coconut_where_le_0 is not None and not tests.isTrue(  #176 (line in Coconut source)
                    _same(_coconut_where__eq_0(_coconut_where_x_0, _coconut_where_y_0), _and(_coconut_where__le_0(_coconut_where_x_0, _coconut_where_y_0), _coconut_where__le_0(_coconut_where_y_0, _coconut_where_x_0)))) else [])])  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_errors_of)  #162 (line in Coconut source)


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #210 (line in Coconut source)
_same: Expr = value("==", (_coconut.operator.eq), _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_0])  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #211 (line in Coconut source)
_and: Expr = value("&&", (_coconut_bool_and), _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_1])  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #212 (line in Coconut source)
_implies: Expr = value("==>", lambda p, q: not p or q, _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_2])  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


# Tables of laws:


def _table(alignments: str, rows: _coconut.typing.Sequence[_coconut.typing.Sequence[str]]) -> str:  #218 (line in Coconut source)
    """A table whose columns are on the left (l) or right (r) sides of their widths."""  #219 (line in Coconut source)
    _coconut_where_widths_0 = [max(map(len, column)) for column in zip(*rows)]  #227 (line in Coconut source)


    return "".join(  #220 (line in Coconut source)
        [" ".join(  #221 (line in Coconut source)
            [cell.rjust(width) if side == "r" else cell.ljust(width)  #222 (line in Coconut source)
            for cell, side, width in zip(row, alignments, _coconut_where_widths_0)]  #223 (line in Coconut source)
        ).rstrip(" ") + "\n"  #224 (line in Coconut source)
        for row in rows])  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #218 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def prettyEquations(equations: _coconut.typing.Sequence[Equation]) -> str:  #230 (line in Coconut source)
    """
    prettyEquations :: [Equation] -> String
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(_table)(  #234 (line in Coconut source)
        "rll", [[showOpExpr("==", x), "==", showOpExpr("==", y)] for x, y in equations])  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyEquations)  #230 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def prettySemiEquations(inequalities: _coconut.typing.Sequence[Equation]) -> str:  #239 (line in Coconut source)
    """
    prettySemiEquations :: [Equation] -> String
    -- with ==> rather than <= between bools
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_table)(  #244 (line in Coconut source)
        "rll", [  #245 (line in Coconut source)
            [showOpExpr(op, x), op, showOpExpr(op, y)]  #247 (line in Coconut source)
            for x, y, op in (  #248 (line in Coconut source)
                (x, y, "==>" if x.tp == boolTy else "<=") for x, y in inequalities)])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettySemiEquations)  #239 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def prettyCondEquations(equations: _coconut.typing.Sequence[CondEquation]) -> str:  #255 (line in Coconut source)
    """
    prettyCondEquations :: [CondEquation] -> String
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_table)(  #259 (line in Coconut source)
        "rrrll", [  #260 (line in Coconut source)
            [showOpExpr("==>", c), "==>", showOpExpr("==", x), "==", showOpExpr("==", y)]  #262 (line in Coconut source)
            for c, x, y in equations])  #263 (line in Coconut source)


# Classes, and a graph of them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyCondEquations)  #255 (line in Coconut source)


@do  #271 (line in Coconut source)
@_coconut_lazy_annotated  #272 (line in Coconut source)
async def _put_classes(args: Args, tests: Testing, thy: Thy, es: _coconut.typing.Sequence[Expr]) -> IO[Unit]:  #272 (line in Coconut source)
    """How many expressions aren't equal to each other, and which."""  #273 (line in Coconut source)
    schemas = [e for e in es if tests.isEq(e)]  #274 (line in Coconut source)
    found = [  #275 (line in Coconut source)
        (n, schemas if n == 0 else distinctFromSchemas(tests, n, thy, schemas))  #276 (line in Coconut source)
        for n in args.showClassesFor]  #277 (line in Coconut source)
    await mapM_(_put_lines, [[str(e) for e in same] for _, same in found])  #279 (line in Coconut source)
    return mapM_(  #280 (line in Coconut source)
        putStrLn, [  #281 (line in Coconut source)
            f"Number of Eq {('schema' if n == 0 else f'{n}-var')} classes: {len(same)}"  #283 (line in Coconut source)
            for n, same in found])  #284 (line in Coconut source)



@_coconut_tco  #289 (line in Coconut source)
def _put_dot(args: Args, tests: Testing, thy: Thy, es: _coconut.typing.Sequence[Expr]) -> IO[Unit]:  #289 (line in Coconut source)
    """A graph for Graphviz, from each expression to those that are right above it."""  #290 (line in Coconut source)
    _coconut_where_distinct_0 = [  #319 (line in Coconut source)
        e for e in distinctFromSchemas(  #320 (line in Coconut source)
            tests,  #321 (line in Coconut source)
            args.maxVars,  #322 (line in Coconut source)
            thy, [  #323 (line in Coconut source)
                e for e in es  #325 (line in Coconut source)
                if tests.isEq(e) and tests.isOrd(e) and (  #326 (line in Coconut source)
                    not args.onlyTypes  #327 (line in Coconut source)
                    or str(typ(e)).lower() in [s.lower() for s in args.onlyTypes])])]  #328 (line in Coconut source)
    _coconut_where_bools_0 = [e for e in _coconut_where_distinct_0 if e.tp == boolTy]  #333 (line in Coconut source)
    _coconut_where_node_0 = lambda e: (  #334 (line in Coconut source)
        f'"{showExpr(e)}"' if e.tp != boolTy or args.quietDot  #335 (line in Coconut source)
        else f'"{showExpr(e)}\\n{_shown_ratio(tests.trueRatio(e))}"')  #336 (line in Coconut source)
    _coconut_where_color_0 = lambda e: _node_color(  #338 (line in Coconut source)
        len(e.nubVars) / (2 * args.maxVars), float(tests.trueRatio(e)))  #339 (line in Coconut source)


    return _coconut_tail_call_of(putStr)(  #291 (line in Coconut source)
        "\n".join([  #292 (line in Coconut source)
                "digraph G {",  #294 (line in Coconut source)
                "  rankdir = BT", *(  #295 (line in Coconut source)
                    f"  {_coconut_where_node_0(x)} -> {_coconut_where_node_0(y)}"  #297 (line in Coconut source)
                    for x, y in psortBy(  #298 (line in Coconut source)
                        lambda x, y: x != y and tests.lessOrEqual(x, y), _coconut_where_distinct_0)),  #299 (line in Coconut source)
                "", *(  #302 (line in Coconut source)
                    [] if args.quietDot else [*(  #304 (line in Coconut source)
                            f'{_coconut_where_node_0(e)} [style=filled, fillcolor = "{_coconut_where_color_0(e)}"]'  #306 (line in Coconut source)
                            for e in _coconut_where_bools_0),  #307 (line in Coconut source)
                        ""]),  #309 (line in Coconut source)
                *(f"  {_coconut_where_node_0(e)} [shape=box]" for e in _coconut_where_bools_0 if isEquation(e)),  #312 (line in Coconut source)
                "",  #313 (line in Coconut source)
                "}",  #314 (line in Coconut source)
                ""]))  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_dot)  #289 (line in Coconut source)


def _shown_ratio(ratio: _Fraction) -> str:  #343 (line in Coconut source)
    return f"{ratio.numerator}/{ratio.denominator}\\n{100 * ratio.numerator // ratio.denominator}%"  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_ratio)  #343 (line in Coconut source)


def _node_color(variables: float, truth: float) -> str:  #347 (line in Coconut source)
    """Bluer with more variables, and more orange if it's seldom true."""  #348 (line in Coconut source)
    return "#" + "".join(  #349 (line in Coconut source)
        [f"{int(255 * ((blue + orange) / 2 + 1) / 2 + 1e-9):02x}"  #350 (line in Coconut source)
        for blue, orange in zip(  #351 (line in Coconut source)
            hsv_to_rgb(2 / 3, min(variables, 1), 1), hsv_to_rgb(1 / 12, 1 - truth, 1))])  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node_color)  #347 (line in Coconut source)


__all__ = [  #357 (line in Coconut source)
    "instanceErrors",  #358 (line in Coconut source)
    "prettyCondEquations",  #359 (line in Coconut source)
    "prettyEquations",  #360 (line in Coconut source)
    "prettySemiEquations",  #361 (line in Coconut source)
    "report"]  #362 (line in Coconut source)
