#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8ccee23

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/HUnit/DejaFu.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.HUnit.DejaFu: tests of concurrent programs for HUnit (the hunit-dejafu
package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.Test.DejaFu import MemType  #10 (line in Coconut source)
from prelude.Test.DejaFu import Program  #10 (line in Coconut source)
from prelude.Test.DejaFu import ProPredicate  #10 (line in Coconut source)
from prelude.Test.DejaFu import Result  #10 (line in Coconut source)
from prelude.Test.DejaFu import Settings  #10 (line in Coconut source)
from prelude.Test.DejaFu import Way  #10 (line in Coconut source)
from prelude.Test.DejaFu import _AUTO  #10 (line in Coconut source)
from prelude.Test.DejaFu import _run_tests  #10 (line in Coconut source)
from prelude.Test.DejaFu import _show_failures  #10 (line in Coconut source)
from prelude.Test.DejaFu import defaultSettings  #10 (line in Coconut source)
from prelude.Test.DejaFu import fromWayAndMemType  #10 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import FailedProperty  #23 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import _show_failed  #23 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import checkFor  #23 (line in Coconut source)
from prelude.Test.HUnit import Assertion  #24 (line in Coconut source)
from prelude.Test.HUnit import Test  #24 (line in Coconut source)
from prelude.Test.HUnit import TestCase  #24 (line in Coconut source)
from prelude.Test.HUnit import TestLabel  #24 (line in Coconut source)
from prelude.Test.HUnit import TestList  #24 (line in Coconut source)
from prelude.Test.HUnit import assertString  #24 (line in Coconut source)


def _explain(result: Result[T.Any]) -> str:  #34 (line in Coconut source)
    """What's wrong with a test, or nothing if it passed."""  #35 (line in Coconut source)
    return "" if result.passed else "Failed:\n" + _show_failures(result)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explain)  #34 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def testDejafusWithSettings(  #39 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_0],  #40 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[str, ProPredicate[_coconut_typevar_A_0, T.Any]])],  #41 (line in Coconut source)
    program: Program[_coconut_typevar_A_0]  #42 (line in Coconut source)
    ) -> Test:  #43 (line in Coconut source)
    """
    testDejafusWithSettings :: Show b => Settings IO a -> [(String, ProPredicate a b)]
        -> Program pty IO a -> Test
    """  #47 (line in Coconut source)
    found: T.List[Test] = [  #48 (line in Coconut source)
        TestLabel(name, TestCase((bind)(_run_tests(settings, [pred,], program),  #49 (line in Coconut source)
            (lambda results: assertString(_explain(results[0]))))))  #50 (line in Coconut source)
        for name, pred in tests]  #52 (line in Coconut source)
    if len(found) == 1:  #54 (line in Coconut source)
        return found[0]  #54 (line in Coconut source)
    return _coconut_tail_call_of(TestList)(found)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafusWithSettings)  #39 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def testDejafus(  #57 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[str, ProPredicate[_coconut_typevar_A_1, T.Any]])],  #58 (line in Coconut source)
    program: Program[_coconut_typevar_A_1]  #59 (line in Coconut source)
    ) -> Test:  #60 (line in Coconut source)
    """
    testDejafus :: Show b => [(String, ProPredicate a b)] -> Program pty IO a -> Test
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(defaultSettings, tests, program)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafus)  #57 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def testDejafusWay(  #67 (line in Coconut source)
    way: Way,  #68 (line in Coconut source)
    memtype: MemType,  #69 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[str, ProPredicate[_coconut_typevar_A_2, T.Any]])],  #70 (line in Coconut source)
    program: Program[_coconut_typevar_A_2]  #71 (line in Coconut source)
    ) -> Test:  #72 (line in Coconut source)
    """
    testDejafusWay :: Show b => Way -> MemType -> [(String, ProPredicate a b)]
        -> Program pty IO a -> Test
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(fromWayAndMemType(way, memtype), tests, program)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafusWay)  #67 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def testDejafu(name: str, pred: ProPredicate[_coconut_typevar_A_3, T.Any], program: Program[_coconut_typevar_A_3]) -> Test:  #80 (line in Coconut source)
    """
    testDejafu :: Show b => String -> ProPredicate a b -> Program pty IO a -> Test
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(testDejafus)([(name, pred),], program)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafu)  #80 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def testDejafuWay(  #87 (line in Coconut source)
    way: Way,  #88 (line in Coconut source)
    memtype: MemType,  #89 (line in Coconut source)
    name: str,  #90 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_4, T.Any],  #91 (line in Coconut source)
    program: Program[_coconut_typevar_A_4]  #92 (line in Coconut source)
    ) -> Test:  #93 (line in Coconut source)
    """
    testDejafuWay :: Show b => Way -> MemType -> String -> ProPredicate a b -> Program pty IO a -> Test
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWay)(way, memtype, [(name, pred),], program)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafuWay)  #87 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def testDejafuWithSettings(  #100 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_5],  #101 (line in Coconut source)
    name: str,  #102 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_5, T.Any],  #103 (line in Coconut source)
    program: Program[_coconut_typevar_A_5]  #104 (line in Coconut source)
    ) -> Test:  #105 (line in Coconut source)
    """
    testDejafuWithSettings :: Show b => Settings IO a -> String -> ProPredicate a b
        -> Program pty IO a -> Test
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(settings, [(name, pred),], program)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafuWithSettings)  #100 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def testAuto(program: Program[T.Any]) -> Test:  #113 (line in Coconut source)
    """
    testAuto :: (Eq a, Show a) => Program pty IO a -> Test
    -- tests that a program never deadlocks or raises an exception, and always has the same result
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(testDejafus)(_AUTO, program)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAuto)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def testAutoWay(way: Way, memtype: MemType, program: Program[T.Any]) -> Test:  #121 (line in Coconut source)
    """
    testAutoWay :: (Eq a, Show a) => Way -> MemType -> Program pty IO a -> Test
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWay)(way, memtype, _AUTO, program)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAutoWay)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def testAutoWithSettings(settings: Settings[T.Any], program: Program[T.Any]) -> Test:  #128 (line in Coconut source)
    """
    testAutoWithSettings :: (Eq a, Show a) => Settings IO a -> Program pty IO a -> Test
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(settings, _AUTO, program)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAutoWithSettings)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def testPropertyFor(  #135 (line in Coconut source)
    seeds: int,  #136 (line in Coconut source)
    values: int,  #137 (line in Coconut source)
    name: str,  #138 (line in Coconut source)
    prop: T.Any,  #139 (line in Coconut source)
    seed_type: T.Any=None  #140 (line in Coconut source)
    ) -> Test:  #141 (line in Coconut source)
    """
    testPropertyFor :: (Testable p, Listable (X p), Eq (X p), Show (X p), Show (O p)) => Int -> Int
        -> String -> p -> Test
    -- a test of a property from Test.DejaFu.Refinement
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(TestLabel)(  #147 (line in Coconut source)
        name, TestCase((bind)(checkFor(seeds, values, prop, seed_type), _assert_holds)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPropertyFor)  #135 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def testProperty(name: str, prop: T.Any, seed_type: T.Any=None) -> Test:  #152 (line in Coconut source)
    """
    testProperty :: (Testable p, Listable (X p), Eq (X p), Show (X p), Show (O p)) => String -> p -> Test
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(testPropertyFor)(10, 100, name, prop, seed_type)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _assert_holds(failed: Maybe[FailedProperty[T.Any, T.Any]]) -> Assertion:  #159 (line in Coconut source)
    return _coconut_tail_call_of(assertString)(_show_failed(failed.x) if (isinstance)(failed, Just) else "")  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_holds)  #159 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "testAuto",  #164 (line in Coconut source)
    "testDejafu",  #165 (line in Coconut source)
    "testDejafus",  #166 (line in Coconut source)
    "testAutoWay",  #167 (line in Coconut source)
    "testDejafuWay",  #168 (line in Coconut source)
    "testDejafusWay",  #169 (line in Coconut source)
    "testAutoWithSettings",  #170 (line in Coconut source)
    "testDejafuWithSettings",  #171 (line in Coconut source)
    "testDejafusWithSettings",  #172 (line in Coconut source)
    "testProperty",  #173 (line in Coconut source)
    "testPropertyFor"]  #174 (line in Coconut source)
