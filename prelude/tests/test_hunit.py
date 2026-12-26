#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91c26a3c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_hunit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.HUnit."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import io  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import IO  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import bind  #6 (line in Coconut source)
import prelude.Test.HUnit as H  #7 (line in Coconut source)
from prelude.Test.HUnit import TestCase  #8 (line in Coconut source)
from prelude.Test.HUnit import TestLabel  #8 (line in Coconut source)
from prelude.Test.HUnit import TestList  #8 (line in Coconut source)
from prelude.Test.HUnit import assertBool  #8 (line in Coconut source)
from prelude.Test.HUnit import assertEqual  #8 (line in Coconut source)
from prelude.Test.HUnit import assertFailure  #8 (line in Coconut source)
from prelude.Test.HUnit import assertString  #8 (line in Coconut source)
from prelude.Test.HUnit import label  #8 (line in Coconut source)
from prelude.Test.HUnit import runTestText  #8 (line in Coconut source)
from prelude.Test.HUnit import _coconut_op_U40_U3d_U3f  #8 (line in Coconut source)
from prelude.Test.HUnit import _coconut_op_U40_U3f_U3d  #8 (line in Coconut source)
from prelude.Test.HUnit import _coconut_op_U40_U3f  #8 (line in Coconut source)
from prelude.Test.HUnit import _coconut_op_U7e_U3d_U3f  #8 (line in Coconut source)
from prelude.Test.HUnit import _coconut_op_U7e_U3f_U3d  #8 (line in Coconut source)
from prelude.Test.HUnit import _coconut_op_U7e_U3f  #8 (line in Coconut source)
from prelude.tests.helpers import raised  #20 (line in Coconut source)


def outcome(assertion: IO[T.Any]) -> str:  #23 (line in Coconut source)
    return str(("ok" if (__coconut_none_coalesce_0__ := raised(lambda: unIO(assertion))) is None else __coconut_none_coalesce_0__))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcome)  #23 (line in Coconut source)


def test_assertions() -> None:  #26 (line in Coconut source)
    assert [outcome(a) for a in (assertBool("m", True), assertBool("m", False), assertString(""), assertString("s"), assertFailure("f"))] == [  #27 (line in Coconut source)
        "ok", "m", "ok", "s", "f"]  #28 (line in Coconut source)
    assert outcome((_coconut_op_U40_U3f_U3d)(1, 1)) == outcome((_coconut_op_U40_U3d_U3f)(1, 1)) == outcome((_coconut_op_U40_U3f)(True, "no")) == "ok"  #30 (line in Coconut source)
    assert outcome((_coconut_op_U40_U3f_U3d)(1, 2)) == "expected: 2\n but got: 1" == outcome((_coconut_op_U40_U3d_U3f)(2, 1))  #31 (line in Coconut source)
    assert outcome(assertEqual("sum", [1,], [2,])) == "sum\nexpected: [1]\n but got: [2]"  #32 (line in Coconut source)
    assert (outcome((_coconut_op_U40_U3f)(False, "no")), outcome((_coconut_op_U40_U3f)(IO(lambda: False), "later")), outcome((_coconut_op_U40_U3f)(IO(lambda: True), "later"))) == (  #33 (line in Coconut source)
        "no", "later", "ok")  #34 (line in Coconut source)
    assert ((  #36 (line in Coconut source)
            outcome(H.assert_([True, ""])),  #38 (line in Coconut source)
            outcome(H.assert_([True, "bad"])),  #39 (line in Coconut source)
            outcome(H.assert_(IO(lambda: "worse"))))  #40 (line in Coconut source)
        == ("ok", "bad", "worse"))  #42 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(assertFailure("f"))), AssertionError)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_assertions)  #26 (line in Coconut source)


tests = TestList([  #47 (line in Coconut source)
    label("math", [(_coconut_op_U7e_U3f_U3d)(1 + 1, 2), (_coconut_op_U7e_U3d_U3f)(2, 3)]),  #48 (line in Coconut source)
    TestLabel("a:b", TestCase((bind)(IO(lambda: 1 // 0), H.assert_))), (_coconut_op_U7e_U3f)(True,  #49 (line in Coconut source)
    "fine")])  #50 (line in Coconut source)


def test_running() -> None:  #54 (line in Coconut source)
    assert H.testCaseCount(tests) == 4  #55 (line in Coconut source)
    assert list(map(H.showPath, H.testCasePaths(tests))) == [  #56 (line in Coconut source)
        "0:math:0", "0:math:1", '1:"a:b"', "2"]  #57 (line in Coconut source)
    done, report = unIO(runTestText(H.putTextToShowS, tests))  #59 (line in Coconut source)
    assert done == H.Counts(4, 4, 1, 1)  #60 (line in Coconut source)
    assert report("").split("\n") == [  #61 (line in Coconut source)
        "### Failure in: 0:math:1", "expected: 2", " but got: 3",  #62 (line in Coconut source)
        '### Error in:   1:"a:b"', "ZeroDivisionError: " + str(raised(lambda: 1 // 0)),  #63 (line in Coconut source)
        "Cases: 4  Tried: 4  Errors: 1  Failures: 1", ""]  #64 (line in Coconut source)
    assert (  #66 (line in Coconut source)
        unIO(runTestText(H.putTextToShowS, H.test([])))[1]("")  #67 (line in Coconut source)
        == "Cases: 0  Tried: 0  Errors: 0  Failures: 0\n")  #68 (line in Coconut source)
    assert unIO(runTestText(H.putTextToShowS, H.test(False)))[1]("").startswith(  #70 (line in Coconut source)
        "### Failure:\n")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running)  #54 (line in Coconut source)


def test_progress(capsys: T.Any) -> None:  #75 (line in Coconut source)
    out = io.StringIO()  #76 (line in Coconut source)
    unIO(runTestText(H.putTextToHandle(out, True), (_coconut_op_U7e_U3f_U3d)(1, 1)))  #77 (line in Coconut source)
    assert (  #78 (line in Coconut source)
        out.getvalue()  #79 (line in Coconut source)
        == "\rCases: 1  Tried: 0  Errors: 0  Failures: 0\rCases: 1  Tried: 1  Errors: 0  Failures: 0\n")  #80 (line in Coconut source)
    assert unIO(H.runTestTT(tests)).failures == 1  #82 (line in Coconut source)
    assert capsys.readouterr().err.endswith(  #83 (line in Coconut source)
        "Cases: 4  Tried: 4  Errors: 1  Failures: 1\n")  #84 (line in Coconut source)
    codes: T.List[T.Any] = [  #86 (line in Coconut source)
        raised(lambda: unIO(H.runTestTTAndExit(t))) for t in (tests, (_coconut_op_U7e_U3f)(True, ""))]  #87 (line in Coconut source)
    assert [code.code for code in codes] == [1, 0]  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_progress)  #75 (line in Coconut source)
