#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x99ca4e81

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_shake.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Development.Shake's rules, from the shake package's own tests."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import os  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Monad import when  #13 (line in Coconut source)
from prelude.Development.Shake import Action  #14 (line in Coconut source)
from prelude.Development.Shake import ChangeDigest  #14 (line in Coconut source)
from prelude.Development.Shake import ChangeModtimeAndDigest  #14 (line in Coconut source)
from prelude.Development.Shake import RuleResult  #14 (line in Coconut source)
from prelude.Development.Shake import addHelpSuffix  #14 (line in Coconut source)
from prelude.Development.Shake import addOracle  #14 (line in Coconut source)
from prelude.Development.Shake import addOracleCache  #14 (line in Coconut source)
from prelude.Development.Shake import addOracleHash  #14 (line in Coconut source)
from prelude.Development.Shake import alternatives  #14 (line in Coconut source)
from prelude.Development.Shake import alwaysRerun  #14 (line in Coconut source)
from prelude.Development.Shake import askOracle  #14 (line in Coconut source)
from prelude.Development.Shake import copyFile_  #14 (line in Coconut source)
from prelude.Development.Shake import doesDirectoryExist  #14 (line in Coconut source)
from prelude.Development.Shake import doesFileExist  #14 (line in Coconut source)
from prelude.Development.Shake import getDirectoryContents  #14 (line in Coconut source)
from prelude.Development.Shake import getDirectoryDirs  #14 (line in Coconut source)
from prelude.Development.Shake import getDirectoryFiles  #14 (line in Coconut source)
from prelude.Development.Shake import getEnvWithDefault  #14 (line in Coconut source)
from prelude.Development.Shake import getShakeOptions  #14 (line in Coconut source)
from prelude.Development.Shake import getTargets  #14 (line in Coconut source)
from prelude.Development.Shake import need  #14 (line in Coconut source)
from prelude.Development.Shake import needHasChanged  #14 (line in Coconut source)
from prelude.Development.Shake import needed  #14 (line in Coconut source)
from prelude.Development.Shake import orderOnly  #14 (line in Coconut source)
from prelude.Development.Shake import phony  #14 (line in Coconut source)
from prelude.Development.Shake import phonys  #14 (line in Coconut source)
from prelude.Development.Shake import priority  #14 (line in Coconut source)
from prelude.Development.Shake import produces  #14 (line in Coconut source)
from prelude.Development.Shake import readFileLines  #14 (line in Coconut source)
from prelude.Development.Shake import readFile_  #14 (line in Coconut source)
from prelude.Development.Shake import removeFiles  #14 (line in Coconut source)
from prelude.Development.Shake import removeFilesAfter  #14 (line in Coconut source)
from prelude.Development.Shake import resultHasChanged  #14 (line in Coconut source)
from prelude.Development.Shake import shakeOptions  #14 (line in Coconut source)
from prelude.Development.Shake import trackRead  #14 (line in Coconut source)
from prelude.Development.Shake import trackWrite  #14 (line in Coconut source)
from prelude.Development.Shake import versioned  #14 (line in Coconut source)
from prelude.Development.Shake import want  #14 (line in Coconut source)
from prelude.Development.Shake import withTargetDocs  #14 (line in Coconut source)
from prelude.Development.Shake import withoutTargets  #14 (line in Coconut source)
from prelude.Development.Shake import writeFileChanged  #14 (line in Coconut source)
from prelude.Development.Shake import writeFileLines  #14 (line in Coconut source)
from prelude.Development.Shake import writeFile_  #14 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U25_U3e  #14 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U26_U25_U3e  #14 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U26_U3f_U3e  #14 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U3f_U3e  #14 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U7c_U25_U3e  #14 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U7e_U3e  #14 (line in Coconut source)

from prelude.tests.helpers import raised  #66 (line in Coconut source)
from prelude.tests.shake_helpers import all_of  #67 (line in Coconut source)
from prelude.tests.shake_helpers import append  #67 (line in Coconut source)
from prelude.tests.shake_helpers import attempt  #67 (line in Coconut source)
from prelude.tests.shake_helpers import build  #67 (line in Coconut source)
from prelude.tests.shake_helpers import crash  #67 (line in Coconut source)
from prelude.tests.shake_helpers import do_io  #67 (line in Coconut source)
from prelude.tests.shake_helpers import log  #67 (line in Coconut source)
from prelude.tests.shake_helpers import logged  #67 (line in Coconut source)
from prelude.tests.shake_helpers import read  #67 (line in Coconut source)
from prelude.tests.shake_helpers import write  #67 (line in Coconut source)


@pytest.fixture(autouse=True)  #70 (line in Coconut source)
def _directory(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #71 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #72 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #70 (line in Coconut source)


@do  #78 (line in Coconut source)
async def _joined(out: str) -> Action[Unit]:  #79 (line in Coconut source)
    await need(["A.txt", "B.txt"])  #80 (line in Coconut source)
    a = await readFile_("A.txt")  #81 (line in Coconut source)
    b = await readFile_("B.txt")  #82 (line in Coconut source)
    await log("!")  #83 (line in Coconut source)
    return writeFile_(out, a + b)  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #78 (line in Coconut source)


def test_rebuilds_what_changed() -> None:  #87 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("AB.txt", _joined)  #88 (line in Coconut source)
    write("A.txt", "AAA")  #89 (line in Coconut source)
    write("B.txt", "BBB")  #90 (line in Coconut source)
    build(rules, "AB.txt")  #91 (line in Coconut source)
    assert (read("AB.txt"), logged()) == ("AAABBB", "!")  #92 (line in Coconut source)
    build(rules, "AB.txt")  #93 (line in Coconut source)
    assert logged() == ""  #94 (line in Coconut source)
    append("A.txt", "aaa")  #95 (line in Coconut source)
    build(rules, "AB.txt")  #96 (line in Coconut source)
    assert (read("AB.txt"), logged()) == ("AAAaaaBBB", "!")  #97 (line in Coconut source)
    os.remove("AB.txt")  #98 (line in Coconut source)
    build(rules, "AB.txt")  #99 (line in Coconut source)
    assert (read("AB.txt"), logged()) == ("AAAaaaBBB", "!")  #100 (line in Coconut source)
    append("AB.txt", "x")  #101 (line in Coconut source)
    build(rules, "AB.txt")  #102 (line in Coconut source)
    assert read("AB.txt") == "AAAaaaBBB"  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rebuilds_what_changed)  #87 (line in Coconut source)


def test_chains() -> None:  #106 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #107 (line in Coconut source)
        "twice.txt", (lambda out: (seqM)(need(["once.txt", "once.txt"]), copyFile_("once.txt", out)))), (_coconut_op_U25_U3e)(  #108 (line in Coconut source)
        "once.txt", _coconut_partial(copyFile_, "zero.txt")))  #109 (line in Coconut source)
    write("zero.txt", "xxx")  #111 (line in Coconut source)
    build(rules, "twice.txt")  #112 (line in Coconut source)
    assert read("twice.txt") == "xxx"  #113 (line in Coconut source)
    write("zero.txt", "yyy")  #114 (line in Coconut source)
    build(rules, "once.txt")  #115 (line in Coconut source)
    assert (read("twice.txt"), read("once.txt")) == ("xxx", "yyy")  #116 (line in Coconut source)
    write("zero.txt", "zzz")  #117 (line in Coconut source)
    build(rules, "once.txt", "twice.txt")  #118 (line in Coconut source)
    assert (read("twice.txt"), read("once.txt")) == ("zzz", "zzz")  #119 (line in Coconut source)
    os.remove("twice.txt")  #120 (line in Coconut source)
    build(rules, "twice.txt")  #121 (line in Coconut source)
    assert read("twice.txt") == "zzz"  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chains)  #106 (line in Coconut source)


@do  #125 (line in Coconut source)
async def _needs_listed(out: str) -> Action[Unit]:  #126 (line in Coconut source)
    await need(await readFileLines("ids/source"))  #127 (line in Coconut source)
    return writeFile_(out, "")  #128 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needs_listed)  #125 (line in Coconut source)


def test_dependencies_are_checked_in_order() -> None:  #131 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #132 (line in Coconut source)
        "ids/out", _needs_listed), (_coconut_op_U25_U3e)(  #133 (line in Coconut source)
        "ids/item_*", (lambda out: (seqM)((seqM)(alwaysRerun, log(out[-1])), writeFile_(out, out)))))  #134 (line in Coconut source)
    write("ids/source", "ids/item_a")  #136 (line in Coconut source)
    build(rules, "ids/out")  #137 (line in Coconut source)
    assert logged() == "a"  #138 (line in Coconut source)
    write("ids/source", "ids/item_b")  #139 (line in Coconut source)
    build(rules, "ids/out")  #140 (line in Coconut source)
# (it isn't needed any more once the source has changed)
    assert logged() == "b"  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dependencies_are_checked_in_order)  #131 (line in Coconut source)


def test_phony() -> None:  #145 (line in Coconut source)
    rules = all_of(  #146 (line in Coconut source)
        phony("configure", log("c")),  #147 (line in Coconut source)
        phony("install", (seqM)(need(["configure",]), log("i"))), (_coconut_op_U7e_U3e)(  #148 (line in Coconut source)
        "slash/forward", pure(())),  #149 (line in Coconut source)
        phonys(lambda name: Just(log(name[4:])) if name.startswith("log-") else nothing),  #150 (line in Coconut source)
        phony("first", need(["second", "third"])),  #151 (line in Coconut source)
        phony("second", need(["third",])),  #152 (line in Coconut source)
        phony("third", log("3")))  #153 (line in Coconut source)
    build(rules, "configure")  #155 (line in Coconut source)
    build(rules, "install")  #156 (line in Coconut source)
    build(rules, "install")  #157 (line in Coconut source)
    assert logged() == "ccici"  #158 (line in Coconut source)
    build(rules, "slash/forward", "log-xyz", "first", "third")  #159 (line in Coconut source)
    assert logged() == "xyz3"  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_phony)  #145 (line in Coconut source)


def test_phony_actions_run_in_order_when_dependencies_change() -> None:  #163 (line in Coconut source)
    rules = all_of(phony("child", log("X")), phony("parent", (seqM)(log("Y"), need(["child",]))))  #164 (line in Coconut source)
    build(rules, "parent")  #165 (line in Coconut source)
    build(rules, "parent")  #166 (line in Coconut source)
    assert logged() == "YXYX"  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_phony_actions_run_in_order_when_dependencies_change)  #163 (line in Coconut source)


def test_always_rerun() -> None:  #170 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #171 (line in Coconut source)
        "often", (lambda out: (seqM)((seqM)(alwaysRerun, log("o")), writeFileChanged(out, "same")))), (_coconut_op_U25_U3e)(  #172 (line in Coconut source)
        "seldom", (lambda out: (seqM)((seqM)(need(["often",]), log("s")), writeFile_(out, "")))))  #173 (line in Coconut source)
    build(rules, "seldom")  #175 (line in Coconut source)
    build(rules, "seldom", "often")  #176 (line in Coconut source)
    assert logged() == "oso"  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_always_rerun)  #170 (line in Coconut source)


def test_remove_files_after() -> None:  #180 (line in Coconut source)
    rules = all_of(  #181 (line in Coconut source)
        phony("half", removeFilesAfter("dir", ["//*e.txt",])),  #182 (line in Coconut source)
        phony("clean", removeFilesAfter("dir", ["//*",])))  #183 (line in Coconut source)
    write("dir/ae.txt", "")  #185 (line in Coconut source)
    write("dir/ea.txt", "")  #186 (line in Coconut source)
    build(rules, "half")  #187 (line in Coconut source)
    assert os.listdir("dir") == ["ea.txt",]  #188 (line in Coconut source)
    build(rules, "clean")  #189 (line in Coconut source)
    assert not os.path.exists("dir")  #190 (line in Coconut source)


# Several files at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_remove_files_after)  #180 (line in Coconut source)


@do  #196 (line in Coconut source)
async def _even_and_odd(outs: _coconut.typing.Sequence[str]) -> Action[Unit]:  #197 (line in Coconut source)
    numbers = list(map(int, await readFileLines("numbers.txt")))  #198 (line in Coconut source)
    await writeFileLines(outs[0], [str(n) for n in numbers if n % 2 == 0])  #199 (line in Coconut source)
    return writeFileLines(outs[1], [str(n) for n in numbers if n % 2])  #200 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_even_and_odd)  #196 (line in Coconut source)


def test_several_files() -> None:  #203 (line in Coconut source)
    rules = all_of(  #204 (line in Coconut source)
        want(["even.txt", "odd.txt"]), (_coconut_op_U26_U25_U3e)(  #205 (line in Coconut source)
        ["even.txt", "odd.txt"], (lambda outs: (seqM)(log("!"), _even_and_odd(outs)))), (_coconut_op_U26_U25_U3e)(  #206 (line in Coconut source)
        ["dir1/out.txt", "dir2/out.txt"], (lambda outs: (seqM)(writeFile_(outs[0], "a"), writeFile_(outs[1], "b")))), (_coconut_op_U7c_U25_U3e)(  #207 (line in Coconut source)
        ["or1.txt", "or2.txt", "or*.txt"], (lambda out: writeFile_(out, out))),  #208 (line in Coconut source)
        (_coconut_op_U26_U3f_U3e)((lambda path: Just([os.path.join(os.path.dirname(path), name) for name in ("a.txt", "b.txt")])  #209 (line in Coconut source)
            if os.path.basename(os.path.dirname(path)) == "pred" else nothing), _coconut_lambda_partial(mapM_, lambda out: writeFile_(out, ""))))  #210 (line in Coconut source)
    write("numbers.txt", "1\n2\n4\n5\n2\n3\n1\n")  #212 (line in Coconut source)
    build(rules)  #213 (line in Coconut source)
    assert (read("even.txt"), read("odd.txt"), logged()) == ("2\n4\n2\n", "1\n5\n3\n1\n", "!")  #214 (line in Coconut source)
    build(rules)  #215 (line in Coconut source)
    assert logged() == ""  #216 (line in Coconut source)
    os.remove("odd.txt")  #217 (line in Coconut source)
    build(rules, "even.txt")  #218 (line in Coconut source)
    assert (read("odd.txt"), logged()) == ("1\n5\n3\n1\n", "!")  #219 (line in Coconut source)
    build(rules, "dir1/out.txt", "pred/a.txt", "or2.txt", "or4.txt")  #220 (line in Coconut source)
    assert (read("dir2/out.txt"), read("pred/b.txt"), read("or4.txt")) == ("b", "", "or4.txt")  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_files)  #203 (line in Coconut source)


def test_removing_something_made_with_a_dependency() -> None:  #224 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #225 (line in Coconut source)
        "out", (lambda out: copyFile_("A1", out))), (_coconut_op_U26_U25_U3e)(  #226 (line in Coconut source)
        ["A1", "A2"], _coconut_lambda_partial(mapM_, lambda out: writeFile_(out, out))))  #227 (line in Coconut source)
    build(rules, "out")  #229 (line in Coconut source)
    os.remove("A2")  #230 (line in Coconut source)
    build(rules, "out")  #231 (line in Coconut source)
    assert (read("out"), os.path.exists("A2")) == ("A1", True)  #232 (line in Coconut source)


# Which rule to use:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_removing_something_made_with_a_dependency)  #224 (line in Coconut source)


def test_priorities() -> None:  #238 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #239 (line in Coconut source)
        "overlap.txt", (lambda out: writeFile_(out, "whole name"))), (_coconut_op_U25_U3e)(  #240 (line in Coconut source)
        "overlap.t*", (lambda out: writeFile_(out, "overlap.t*"))), (_coconut_op_U25_U3e)(  #241 (line in Coconut source)
        "overlap.*", (lambda out: writeFile_(out, "overlap.*"))),  #242 (line in Coconut source)
        priority(4, (_coconut_op_U25_U3e)("high.*", (lambda out: writeFile_(out, "4")))),  #243 (line in Coconut source)
        priority(8, (_coconut_op_U25_U3e)("*.high", (lambda out: writeFile_(out, "8")))),  #244 (line in Coconut source)
        alternatives(all_of((_coconut_op_U25_U3e)(  #245 (line in Coconut source)
            "alternative.t*", (lambda out: writeFile_(out, "alternative.t*"))), (_coconut_op_U25_U3e)(  #246 (line in Coconut source)
            "alternative.*", (lambda out: writeFile_(out, "alternative.*"))))), (_coconut_op_U3f_U3e)(  #247 (line in Coconut source)
        (lambda name: name.startswith("predicate")), (lambda out: writeFile_(out, "?"))))  #249 (line in Coconut source)
    names = ["overlap.foo", "overlap.txt", "high.high", "high.x", "alternative.txt", "alternative.foo", "predicate"]  #251 (line in Coconut source)
    build(rules, *names)  #252 (line in Coconut source)
    assert [read(name) for name in names] == [  #253 (line in Coconut source)
        "overlap.*", "whole name", "8", "4", "alternative.t*", "alternative.*", "?"]  #254 (line in Coconut source)
    error = crash(rules, "overlap.txx")  #256 (line in Coconut source)
    assert "key matches multiple rules" in error and "matched:  2" in error  #257 (line in Coconut source)
    assert "overlap.t*" in error and "overlap.*" in error and "test_shake" in error  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_priorities)  #238 (line in Coconut source)


def test_versions() -> None:  #261 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def rules(version: int):  #262 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #262 (line in Coconut source)
            versioned(version, (_coconut_op_U25_U3e)("foo.*", (lambda out: (seqM)(log(str(version)), writeFile_(out, str(version)))))), (_coconut_op_U25_U3e)(  #263 (line in Coconut source)
            "other", (lambda out: (seqM)(log("o"), writeFile_(out, "")))))  #264 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"int": lambda: int})  #262 (line in Coconut source)


    build(rules(1), "foo.txt", "other")  #266 (line in Coconut source)
    build(rules(1), "foo.txt", "other")  #267 (line in Coconut source)
    build(rules(2), "foo.txt", "other")  #268 (line in Coconut source)
    build(rules(2), "foo.txt", "other")  #269 (line in Coconut source)
    assert (logged(), read("foo.txt")) == ("1o2", "2")  #270 (line in Coconut source)
    build(rules(2), "foo.txt", opts=shakeOptions._replace(shakeVersion="new"))  #271 (line in Coconut source)
    build(rules(2), "foo.txt", opts=shakeOptions._replace(shakeVersion="newer", shakeVersionIgnore=True))  #272 (line in Coconut source)
    assert logged() == "2"  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_versions)  #261 (line in Coconut source)


def test_targets() -> None:  #276 (line in Coconut source)
    rules = all_of(  #277 (line in Coconut source)
        phony("a", pure(())),  #278 (line in Coconut source)
        withTargetDocs("What b does", phony("b", pure(()))),  #279 (line in Coconut source)
        withoutTargets(phony("hidden", pure(()))), (_coconut_op_U25_U3e)(  #280 (line in Coconut source)
        "file1", (lambda _: pure(()))), (_coconut_op_U7c_U25_U3e)(  #281 (line in Coconut source)
        ["file2", "file3"], (lambda _: pure(()))), (_coconut_op_U26_U25_U3e)(  #282 (line in Coconut source)
        ["file4", "file5"], (lambda _: pure(()))),  #283 (line in Coconut source)
        addHelpSuffix("Don't Panic"))  #284 (line in Coconut source)
    assert unIO(getTargets(shakeOptions, rules)) == [  #286 (line in Coconut source)
        ("a", nothing),  #287 (line in Coconut source)
        ("b", Just("What b does")),  #288 (line in Coconut source)
        ("file1", nothing),  #289 (line in Coconut source)
        ("file2", nothing),  #290 (line in Coconut source)
        ("file3", nothing),  #291 (line in Coconut source)
        ("file4", nothing),  #292 (line in Coconut source)
        ("file5", nothing)]  #293 (line in Coconut source)
    help_text = "\n".join(build(rules, "--help"))  #295 (line in Coconut source)
    assert "  - b - What b does\n" in help_text and help_text.endswith("Don't Panic")  #296 (line in Coconut source)


# How files are compared:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_targets)  #276 (line in Coconut source)


def test_digests() -> None:  #302 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("Out.txt", (lambda out: (seqM)(copyFile_("In.txt", out), log("!"))))  #303 (line in Coconut source)

    @_coconut_tco  #305 (line in Coconut source)
    def runs(text: str, *flags: str) -> str:  #305 (line in Coconut source)
        write("In.txt", text)  #306 (line in Coconut source)
        build(rules, "Out.txt", *flags)  #307 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #308 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #305 (line in Coconut source)


    assert [  #310 (line in Coconut source)
        runs("X", "--digest-and"),  #311 (line in Coconut source)
        runs("X", "--digest-and"),  #312 (line in Coconut source)
        runs("Y", "--digest-and"),  #313 (line in Coconut source)
        runs("Y", "--digest"),  #314 (line in Coconut source)
        runs("Z", "--digest"),  #315 (line in Coconut source)
        runs("Z", "--digest-and-input"),  #316 (line in Coconut source)
        runs("Q", "--digest-and-input"),  #317 (line in Coconut source)
        runs("Q", "--digest-or"),  #318 (line in Coconut source)
        runs("Q", "--digest-not")  #319 (line in Coconut source)
        ] == ["!", "", "!", "", "!", "", "!", "!", "!"]  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_digests)  #302 (line in Coconut source)


def test_outputs_that_are_the_same_with_digests() -> None:  #323 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #324 (line in Coconut source)
        "middle", (lambda out: (bind)(readFile_("source"), (lambda text: writeFile_(out, text[:1]))))), (_coconut_op_U25_U3e)(  #325 (line in Coconut source)
        "last", (lambda out: (seqM)((seqM)(need(["middle",]), log("!")), writeFile_(out, "")))))  #326 (line in Coconut source)
    opts = shakeOptions._replace(shakeChange=ChangeModtimeAndDigest())  #328 (line in Coconut source)
    write("source", "abc")  #329 (line in Coconut source)
    build(rules, "last", opts=opts)  #330 (line in Coconut source)
    write("source", "axy")  #331 (line in Coconut source)
    build(rules, "last", opts=opts)  #332 (line in Coconut source)
    assert logged() == "!"  #333 (line in Coconut source)
    build(rules, "last", opts=opts._replace(shakeChange=ChangeDigest()))  #334 (line in Coconut source)
    write("source", "bxy")  #335 (line in Coconut source)
    build(rules, "last", opts=opts)  #336 (line in Coconut source)
    assert logged() == "!"  #337 (line in Coconut source)


# Directories and the environment:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_outputs_that_are_the_same_with_digests)  #323 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _listing(kind: str, name: str) -> Action[_coconut.typing.Sequence[str]]:  #343 (line in Coconut source)
    _coconut_case_match_to_0 = kind  #343 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #344 (line in Coconut source)
    if TYPE_CHECKING:  #344 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #344 (line in Coconut source)
    if _coconut_case_match_to_0 == "contents":  #344 (line in Coconut source)
        _coconut_case_match_check_0 = True  #344 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #344 (line in Coconut source)
        return _coconut_tail_call_of(getDirectoryContents)(name)  #344 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #345 (line in Coconut source)
        if _coconut_case_match_to_0 == "dirs":  #345 (line in Coconut source)
            _coconut_case_match_check_0 = True  #345 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #345 (line in Coconut source)
            return _coconut_tail_call_of(getDirectoryDirs)(name)  #345 (line in Coconut source)
    return _coconut_tail_call_of(getDirectoryFiles)(name.split(" ")[0], name.split(" ")[1:])  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listing)  #343 (line in Coconut source)


def test_directories() -> None:  #349 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    def listed(kind: str, name: str) -> str:  #350 (line in Coconut source)
        target = f"out/{kind}{name.replace('*', '+').replace('/', '-')}{len(os.listdir('.'))}"  #351 (line in Coconut source)
        build((_coconut_op_U25_U3e)(  #352 (line in Coconut source)
            target, (lambda out: (bind)(_listing(kind, name), (lambda found: writeFile_(out, " ".join(sorted(found))))))), target)  #353 (line in Coconut source)
        return _coconut_tail_call_of(read)(target)  #355 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed, None, lambda: {"str": lambda: str})  #350 (line in Coconut source)


    assert [listed("files", " *.txt"), listed("dirs", "")] == ["", ".shake out"]  #357 (line in Coconut source)
    consume((write(path, "") for path in ["A.txt", "B.txt", "C.txt/D.txt", "C.txt/E.xtx"]))  #358 (line in Coconut source)
    assert [  #359 (line in Coconut source)
        listed("files", " *.txt"),  #360 (line in Coconut source)
        listed("dirs", ""),  #361 (line in Coconut source)
        listed("files", " //*.txt"),  #362 (line in Coconut source)
        listed("files", "C.txt *.txt"),  #363 (line in Coconut source)
        listed("files", " *.txt //*.xtx"),  #364 (line in Coconut source)
        listed("files", " C.txt/*"),  #365 (line in Coconut source)
        listed("files", " missing/*"),  #366 (line in Coconut source)
        listed("contents", "C.txt")  #367 (line in Coconut source)
        ] == [  #368 (line in Coconut source)
        "A.txt B.txt",  #369 (line in Coconut source)
        ".shake C.txt out",  #370 (line in Coconut source)
        "A.txt B.txt C.txt/D.txt",  #371 (line in Coconut source)
        "D.txt",  #372 (line in Coconut source)
        "A.txt B.txt C.txt/E.xtx",  #373 (line in Coconut source)
        "C.txt/D.txt C.txt/E.xtx",  #374 (line in Coconut source)
        "",  #375 (line in Coconut source)
        "D.txt E.xtx"]  #376 (line in Coconut source)
    assert "No such file or directory" in str(raised(lambda: listed("files", "missing *")))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_directories)  #349 (line in Coconut source)


@do  #381 (line in Coconut source)
async def _exist(out: str) -> Action[Unit]:  #382 (line in Coconut source)
    found = [str(int(x)) for x in [  #383 (line in Coconut source)
        await doesFileExist("A"),  #384 (line in Coconut source)
        await doesFileExist("B"),  #385 (line in Coconut source)
        await doesDirectoryExist("A"),  #386 (line in Coconut source)
        await doesDirectoryExist("B")]]  #387 (line in Coconut source)
    await log("!")  #389 (line in Coconut source)
    return writeFile_(out, "".join(found))  #390 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exist)  #381 (line in Coconut source)


def test_existence_is_checked_again() -> None:  #393 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out", _exist)  #394 (line in Coconut source)

    def runs() -> (_coconut.typing.Tuple[str, str]):  #396 (line in Coconut source)
        build(rules, "out")  #397 (line in Coconut source)
        return (read("out"), logged())  #398 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str})  #396 (line in Coconut source)


    first = runs()  #400 (line in Coconut source)
    write("A", "")  #401 (line in Coconut source)
    second = runs()  #402 (line in Coconut source)
    os.mkdir("B")  #403 (line in Coconut source)
    assert [first, second, runs(), runs()] == [("0000", "!"), ("1000", "!"), ("1001", "!"), ("1001", "")]  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_existence_is_checked_again)  #393 (line in Coconut source)


def test_environment(monkeypatch: T.Any) -> None:  #407 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out", (lambda out: (bind)(getEnvWithDefault("none", "SHAKE_TEST"), (lambda x: (seqM)(log("!"), writeFile_(out, x))))))  #408 (line in Coconut source)
    monkeypatch.delenv("SHAKE_TEST", raising=False)  #409 (line in Coconut source)
    build(rules, "out")  #410 (line in Coconut source)
    assert read("out") == "none"  #411 (line in Coconut source)
    monkeypatch.setenv("SHAKE_TEST", "some")  #412 (line in Coconut source)
    build(rules, "out")  #413 (line in Coconut source)
    build(rules, "out")  #414 (line in Coconut source)
    assert (read("out"), logged()) == ("some", "!!")  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_environment)  #407 (line in Coconut source)


@pytest.mark.parametrize("pattern, removed, kept", [  #418 (line in Coconut source)
    ("//bob", ["test/bob", "more/bob"], ["extra/obo",]),  #419 (line in Coconut source)
    ("*.hs", ["test.hs",], ["extra/more.hs", "new.txt"]),  #420 (line in Coconut source)
    ("baz", ["baz/bob",], ["foo", "bar/bob"]),  #421 (line in Coconut source)
    ("Foo//*", ["Foo/bar", "Foo/Quux/bar"], []),  #422 (line in Coconut source)
    ("//*.txt", ["more/a.txt",], ["more/b",]),  #423 (line in Coconut source)
    ("a//b", ["a/c/b",], [])])  #424 (line in Coconut source)
def test_remove_files(pattern: str, removed: T.List[str], kept: T.List[str]) -> None:  #426 (line in Coconut source)
    consume((write(path, "") for path in removed + kept))  #427 (line in Coconut source)
    unIO(removeFiles(".", [pattern,]))  #428 (line in Coconut source)
    assert [os.path.exists(path) for path in removed + kept] == [False,] * len(removed) + [True,] * len(kept)  #429 (line in Coconut source)


# Oracles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_remove_files)  #418 (line in Coconut source)


class Name(_coconut.collections.namedtuple("Name", ()), RuleResult[str]):  #435 (line in Coconut source)
    __slots__ = ()  #435 (line in Coconut source)
    _coconut_is_data = True  #435 (line in Coconut source)
    __match_args__ = ()  #435 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #435 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #435 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #435 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #435 (line in Coconut source)
    def __eq__(self, other):  #435 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #435 (line in Coconut source)
    def __hash__(self):  #435 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #435 (line in Coconut source)
    if not TYPE_CHECKING:  #435 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #435 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #435 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #435 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #435 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #435 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #435 (line in Coconut source)

class Length(_coconut.typing.NamedTuple("Length", [("path", 'str')]), RuleResult[int]):  #436 (line in Coconut source)
    __slots__ = ()  #436 (line in Coconut source)
    _coconut_is_data = True  #436 (line in Coconut source)
    __match_args__ = ('path',)  #436 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #436 (line in Coconut source)
    def __eq__(self, other):  #436 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #436 (line in Coconut source)
    def __hash__(self):  #436 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #436 (line in Coconut source)
    if not TYPE_CHECKING:  #436 (line in Coconut source)
        path: str  #436 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #436 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #436 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #436 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #436 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #436 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #436 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #436 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #436 (line in Coconut source)
class Contents(_coconut.typing.NamedTuple("Contents", [("path", 'str')]), RuleResult[str]):  #437 (line in Coconut source)
    __slots__ = ()  #437 (line in Coconut source)
    _coconut_is_data = True  #437 (line in Coconut source)
    __match_args__ = ('path',)  #437 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #437 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #437 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #437 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #437 (line in Coconut source)
    def __eq__(self, other):  #437 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #437 (line in Coconut source)
    def __hash__(self):  #437 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #437 (line in Coconut source)
    if not TYPE_CHECKING:  #437 (line in Coconut source)
        path: str  #437 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #437 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #437 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #437 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #437 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #437 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #437 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #437 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #437 (line in Coconut source)


def test_oracles() -> None:  #440 (line in Coconut source)
    @_coconut_tco  #441 (line in Coconut source)
    def rules(name: str):  #441 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #441 (line in Coconut source)
            addOracle(Name, lambda _: pure(name)), (_coconut_op_U25_U3e)(  #442 (line in Coconut source)
            "out", (lambda out: (bind)(askOracle(Name()), (lambda x: (seqM)(log("!"), writeFile_(out, x)))))))  #443 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"str": lambda: str})  #441 (line in Coconut source)


    build(rules("one"), "out")  #445 (line in Coconut source)
    build(rules("one"), "out")  #446 (line in Coconut source)
    build(rules("two"), "out")  #447 (line in Coconut source)
    assert (read("out"), logged()) == ("two", "!!")  #448 (line in Coconut source)
    assert "(or addOracle)" in crash((_coconut_op_U25_U3e)("out", (lambda _: (seqM)(askOracle(Name()), pure(())))), "out")  #449 (line in Coconut source)
    twice = crash(all_of(rules("one"), addOracle(Name, lambda _: pure(""))), "out")  #450 (line in Coconut source)
    assert "defined twice" in twice and twice.count("test_shake.coco") == 2  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oracles)  #440 (line in Coconut source)


def test_oracles_that_are_cached_or_hashed() -> None:  #454 (line in Coconut source)
    @_coconut_tco  #455 (line in Coconut source)
    def rules():  #455 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #455 (line in Coconut source)
            addOracleCache(Length, lambda q: (bind)((seqM)(log("#"), readFile_(q.path)), (lambda text: pure(len(text))))),  #456 (line in Coconut source)
            addOracleHash(Contents, lambda q: (seqM)(log("%"), readFile_(q.path))), (_coconut_op_U25_U3e)(  #457 (line in Coconut source)
            "length", (lambda out: (bind)(askOracle(Length("in")), (lambda n: (seqM)(log("!"), writeFile_(out, str(n))))))), (_coconut_op_U25_U3e)(  #458 (line in Coconut source)
            "contents", (lambda out: (bind)(askOracle(Contents("in")), (lambda text: (seqM)(log("!"), writeFile_(out, text)))))))  #459 (line in Coconut source)


    @_coconut_tco  #462 (line in Coconut source)
    def runs(text: str, target: str) -> str:  #462 (line in Coconut source)
        write("in", text)  #463 (line in Coconut source)
        build(rules(), target)  #464 (line in Coconut source)
        build(rules(), target)  #465 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #466 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #462 (line in Coconut source)


    assert [runs("aaa", "length"), runs("zzz", "length"), runs("zzzz", "length")] == ["#!", "#", "#!"]  #468 (line in Coconut source)
# (the question is asked in every build)
    assert [runs("a", "contents"), runs("a", "contents"), runs("b", "contents")] == ["%!%", "%%", "%!%"]  #470 (line in Coconut source)


# What isn't a dependency:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oracles_that_are_cached_or_hashed)  #454 (line in Coconut source)


def test_order_only() -> None:  #476 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #477 (line in Coconut source)
        "bar", (lambda out: copyFile_("bar.in", out))), (_coconut_op_U25_U3e)(  #478 (line in Coconut source)
        "foo",  #479 (line in Coconut source)
            (lambda out: (seqM)((seqM)((seqM)(orderOnly(["bar",]), log("f")), do_io(lambda: write(out, read("bar")))), need(["bar",])))), (_coconut_op_U25_U3e)(  #480 (line in Coconut source)
        "baz", (lambda out: (seqM)((seqM)(orderOnly(["bar",]), log("z")), writeFile_(out, "")))))  #482 (line in Coconut source)
    write("bar.in", "in")  #484 (line in Coconut source)
    build(rules, "foo", "baz")  #485 (line in Coconut source)
    write("bar.in", "out")  #486 (line in Coconut source)
    build(rules, "foo", "baz")  #487 (line in Coconut source)
    assert (read("foo"), logged()) in [("out", "fzf"), ("out", "zff")]  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order_only)  #476 (line in Coconut source)


@do  #491 (line in Coconut source)
async def _changed(out: str) -> Action[Unit]:  #492 (line in Coconut source)
    changed = await needHasChanged(["An", "Bn"])  #493 (line in Coconut source)
    mine = await resultHasChanged(out)  #494 (line in Coconut source)
    return writeFile_(out, " ".join([*changed, *([out,] if mine else [])]))  #495 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #491 (line in Coconut source)


def test_what_has_changed() -> None:  #498 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("On", _changed)  #499 (line in Coconut source)

    @_coconut_tco  #501 (line in Coconut source)
    def runs() -> str:  #501 (line in Coconut source)
        build(rules, "On")  #502 (line in Coconut source)
        return _coconut_tail_call_of(read)("On")  #503 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #501 (line in Coconut source)


    write("An", "1")  #505 (line in Coconut source)
    write("Bn", "1")  #506 (line in Coconut source)
    first = runs()  #507 (line in Coconut source)
    write("An", "1")  #508 (line in Coconut source)
    second = runs()  #509 (line in Coconut source)
    write("Bn", "1")  #510 (line in Coconut source)
    third = runs()  #511 (line in Coconut source)
    os.remove("On")  #512 (line in Coconut source)
    assert [first, second, third, runs()] == ["An Bn On", "An", "Bn", "On"]  #513 (line in Coconut source)


# Rebuilding or skipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_has_changed)  #498 (line in Coconut source)


def test_rebuild_and_skip() -> None:  #519 (line in Coconut source)
    @_coconut_tco  #520 (line in Coconut source)
    def rules(stamp: str):  #520 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #520 (line in Coconut source)
            want(["a.txt",]), (_coconut_op_U25_U3e)(  #521 (line in Coconut source)
            "a.txt", (lambda out: (bind)(readFile_("b.txt"), (lambda text: writeFile_(out, text + stamp))))), (_coconut_op_U25_U3e)(  #522 (line in Coconut source)
            "b.txt", (lambda out: (bind)(readFile_("c.txt"), (lambda text: writeFile_(out, text + stamp))))))  #523 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"str": lambda: str})  #520 (line in Coconut source)


    def runs(stamp: str, text: str, *flags: str) -> str:  #526 (line in Coconut source)
        if not os.path.exists("c.txt") or read("c.txt") != text:  #527 (line in Coconut source)
            write("c.txt", text)  #528 (line in Coconut source)
        build(rules(stamp), *flags)  #529 (line in Coconut source)
        return read("b.txt") + " " + read("a.txt")  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #526 (line in Coconut source)


    assert [  #532 (line in Coconut source)
        runs("1", "x"),  #533 (line in Coconut source)
        runs("2", "x"),  #534 (line in Coconut source)
        runs("3", "x", "--rebuild=a.*"),  #535 (line in Coconut source)
        runs("4", "x"),  #536 (line in Coconut source)
        runs("5", "x", "--rebuild=b.*"),  #537 (line in Coconut source)
        runs("6", "x", "--rebuild"),  #538 (line in Coconut source)
        runs("7", "x"),  #539 (line in Coconut source)
        runs("8", "y")  #540 (line in Coconut source)
        ] == ["x1 x11", "x1 x11", "x1 x13", "x1 x13", "x5 x55", "x6 x66", "x6 x66", "y8 y88"]  #541 (line in Coconut source)
    assert [  #542 (line in Coconut source)
        runs("2", "z", "--skip=a.*"),  #543 (line in Coconut source)
        runs("3", "z"),  #544 (line in Coconut source)
        runs("4", "w", "--skip=b.*"),  #545 (line in Coconut source)
        runs("5", "w", "--skip=b.*"),  #546 (line in Coconut source)
        runs("6", "w"),  #547 (line in Coconut source)
        runs("7", "a", "--skip=c.*"),  #548 (line in Coconut source)
        runs("8", "a", "--skip=b.*"),  #549 (line in Coconut source)
        runs("9", "a", "--skip=a.*"),  #550 (line in Coconut source)
        runs("0", "a")  #551 (line in Coconut source)
        ] == ["z2 y88", "z2 z23", "z2 z23", "z2 z23", "w6 w66", "w6 w66", "w6 w66", "a9 w66", "a9 a90"]  #552 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rebuild_and_skip)  #519 (line in Coconut source)


def test_errors() -> None:  #558 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #559 (line in Coconut source)
        "norule", (lambda _: need(["norule_isavailable",]))), (_coconut_op_U25_U3e)(  #560 (line in Coconut source)
        "failcreate", (lambda _: pure(()))), (_coconut_op_U26_U25_U3e)(  #561 (line in Coconut source)
        ["failcreates", "failcreates2"], (lambda outs: writeFile_(outs[0], ""))), (_coconut_op_U25_U3e)(  #562 (line in Coconut source)
        "recursive", (lambda _: need(["intermediate",]))), (_coconut_op_U25_U3e)(  #563 (line in Coconut source)
        "intermediate", (lambda _: need(["recursive",]))), (_coconut_op_U25_U3e)(  #564 (line in Coconut source)
        "stack1", (lambda _: need(["stack2",]))), (_coconut_op_U25_U3e)(  #565 (line in Coconut source)
        "stack2", (lambda _: need(["stack3",]))), (_coconut_op_U25_U3e)(  #566 (line in Coconut source)
        "stack3", (lambda _: do_io(lambda: 1 // 0))), (_coconut_op_U25_U3e)(  #567 (line in Coconut source)
        "fresh_dir", (lambda out: do_io(lambda: os.mkdir(out)))), (_coconut_op_U25_U3e)(  #568 (line in Coconut source)
        "need_dir", (lambda _: (seqM)(do_io(lambda: os.makedirs("existing", exist_ok=True)), need(["existing",])))), (_coconut_op_U25_U3e)(  #569 (line in Coconut source)
        "produces1",  #570 (line in Coconut source)
            (lambda out: (seqM)((seqM)(produces([out + ".also",]), writeFile_(out + ".also", "")), writeFile_(out, ""))))  #571 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #572 (line in Coconut source)
        "produces2", (lambda out: (seqM)(produces([out + ".also",]), writeFile_(out, "")))))  #573 (line in Coconut source)
    expected = {  #575 (line in Coconut source)
        "norule": ["norule_isavailable", "no rule available", "Depends on: norule"],  #576 (line in Coconut source)
        "failcreate": ["failcreate", "did not produce"],  #577 (line in Coconut source)
        "failcreates": ["failed to produce 1 file (out of 2)", "failcreates2 - MISSING"],  #578 (line in Coconut source)
        "recursive": ["recursive", "intermediate"],  #579 (line in Coconut source)
        "stack1": ["Depends on: stack1", "Depends on: stack2", "Depends on: stack3", "ZeroDivisionError"],  #580 (line in Coconut source)
        "fresh_dir": ["expected a file, got a directory", "fresh_dir"],  #581 (line in Coconut source)
        "need_dir": ["expected a file, got a directory", "existing"],  #582 (line in Coconut source)
        "produces2": ["produces", "produces2.also"]}  #583 (line in Coconut source)
    assert {  #585 (line in Coconut source)
        target: [part for part in parts if part not in crash(rules, target)] for target, parts in expected.items()  #586 (line in Coconut source)
        } == {target: [] for target in expected}  #587 (line in Coconut source)
    build(rules, "produces1")  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #558 (line in Coconut source)


def test_errors_do_not_persist() -> None:  #591 (line in Coconut source)
    @do  #592 (line in Coconut source)
    async def middle(out: str) -> Action[Unit]:  #593 (line in Coconut source)
        text = await readFile_("source")  #594 (line in Coconut source)
        await when(text == "die", (seqM)(log("E"), do_io(lambda: 1 // 0)))  #595 (line in Coconut source)
        return writeFileChanged(out, text)  #596 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(middle, None, lambda: {"str": lambda: str, "Action": lambda: Action, "Unit": lambda: Unit})  #592 (line in Coconut source)


    rules = all_of((_coconut_op_U25_U3e)("middle", middle), (_coconut_op_U25_U3e)("out",  #598 (line in Coconut source)
        (lambda out: (seqM)((seqM)((seqM)(log("<"), need(["middle",])), log(">")), writeFile_(out, "")))))  #599 (line in Coconut source)

    @_coconut_tco  #602 (line in Coconut source)
    def runs(text: str) -> str:  #602 (line in Coconut source)
        write("source", text)  #603 (line in Coconut source)
        raised(lambda: build(rules, "out"))  #604 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #605 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #602 (line in Coconut source)


    assert [runs("test"), runs("die"), runs("test"), runs("more")] == ["<>", "E<", "", "<>"]  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_do_not_persist)  #591 (line in Coconut source)


def test_keep_going() -> None:  #610 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #611 (line in Coconut source)
        "good", (lambda out: writeFile_(out, ""))), phony("bad", do_io(lambda: 1 // 0)), phony("worse", do_io(lambda: [][0])))  #612 (line in Coconut source)
    crash(rules, "bad", "good")  #614 (line in Coconut source)
    assert not os.path.exists("good")  #615 (line in Coconut source)
    error = crash(rules, "bad", "good", "--keep-going")  #616 (line in Coconut source)
    assert os.path.exists("good") and "ZeroDivisionError" in error  #617 (line in Coconut source)
    messages = "\n".join(attempt(rules, "bad", "worse", "-k")[1])  #618 (line in Coconut source)
    assert "ZeroDivisionError" in messages and "IndexError" in messages  #619 (line in Coconut source)


# Lint:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keep_going)  #610 (line in Coconut source)


def _lint(rules: T.Any, *targets: str) -> str:  #625 (line in Coconut source)
    return str(raised(lambda: build(rules, "--lint", *targets)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #625 (line in Coconut source)


def test_lint() -> None:  #629 (line in Coconut source)
    rules = all_of(  #630 (line in Coconut source)
        addOracle(Name, lambda _: (seqM)(do_io(lambda: (os.mkdir("dir"), os.chdir("dir"))), pure(""))), (_coconut_op_U25_U3e)(  #631 (line in Coconut source)
        "changedir", (lambda out: (seqM)(askOracle(Name()), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #632 (line in Coconut source)
        "existence", (lambda out: (seqM)((seqM)(doesFileExist("exists"), writeFile_("exists", "")), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #633 (line in Coconut source)
        "createonce", (lambda out: writeFile_(out, "X"))), (_coconut_op_U25_U3e)(  #634 (line in Coconut source)
        "createtwice",  #635 (line in Coconut source)
            (lambda out: (seqM)((seqM)(need(["createonce",]), do_io(lambda: write("createonce", "Y"))), writeFile_(out, ""))))  #636 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #637 (line in Coconut source)
        "copy", (lambda out: copyFile_("source", out))), (_coconut_op_U25_U3e)(  #638 (line in Coconut source)
        "gen*", (lambda out: writeFile_(out, out))), (_coconut_op_U25_U3e)(  #639 (line in Coconut source)
        "needed1", (lambda out: (seqM)(needed(["gen1",]), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #640 (line in Coconut source)
        "needed2", (lambda out: (seqM)((seqM)(orderOnly(["gen2",]), needed(["gen2",])), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #641 (line in Coconut source)
        "write1", (lambda out: (seqM)((seqM)(trackWrite([out, "gen3"]), need(["gen3",])), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #642 (line in Coconut source)
        "read1", (lambda out: (seqM)(trackRead(["source",]), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #643 (line in Coconut source)
        "read2", (lambda out: (seqM)((seqM)(trackRead(["source",]), need(["source",])), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #644 (line in Coconut source)
        "read3", (lambda out: (seqM)((seqM)(trackRead(["copy",]), need(["copy",])), writeFile_(out, "")))))  #645 (line in Coconut source)
    write("source", "")  #647 (line in Coconut source)
    where = os.getcwd()  #648 (line in Coconut source)
    assert "current directory has changed" in _lint(rules, "changedir")  #649 (line in Coconut source)
    os.chdir(where)  #650 (line in Coconut source)
    assert [_lint(rules, target) for target in ["createonce", "needed2", "read2"]] == ["None",] * 3  #651 (line in Coconut source)
    expected = {  #652 (line in Coconut source)
        "existence": "changed since being depended upon",  #653 (line in Coconut source)
        "createtwice": "changed since being depended upon",  #654 (line in Coconut source)
        "needed1": "'needed' file required rebuilding",  #655 (line in Coconut source)
        "write1": "not have its creation tracked",  #656 (line in Coconut source)
        "read1": "used but not depended upon",  #657 (line in Coconut source)
        "read3": "depended upon after being used"}  #658 (line in Coconut source)
    assert {target: part in _lint(rules, target) for target, part in expected.items()} == {  #660 (line in Coconut source)
        target: True for target in expected}  #661 (line in Coconut source)
    build(rules, "read1")  #663 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lint)  #629 (line in Coconut source)


def test_options() -> None:  #669 (line in Coconut source)
    rules = phony("threads", (bind)(getShakeOptions, (lambda opts: writeFile_("threads.txt", str(opts.shakeThreads)))))  #670 (line in Coconut source)
    build(rules, "threads", "-j3")  #671 (line in Coconut source)
    assert read("threads.txt") == "3"  #672 (line in Coconut source)
    build(rules, "threads", "-j")  #673 (line in Coconut source)
    assert read("threads.txt") == str(os.cpu_count())  #674 (line in Coconut source)
    error, messages = attempt(rules, "-jx")  #675 (line in Coconut source)
    assert (isinstance)(error, SystemExit) and "requires a number" in messages[0]  #676 (line in Coconut source)
    assert "nothing to do" in "\n".join(build(rules))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #669 (line in Coconut source)


def test_live_files() -> None:  #680 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #681 (line in Coconut source)
        "foo", (lambda out: (seqM)(need(["bar",]), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #682 (line in Coconut source)
        "bar", (lambda out: writeFile_(out, ""))), (_coconut_op_U25_U3e)(  #683 (line in Coconut source)
        "baz", (lambda out: writeFile_(out, ""))))  #684 (line in Coconut source)

    def live(*targets: str) -> T.List[str]:  #687 (line in Coconut source)
        build(rules, "--live=live.txt", *targets)  #688 (line in Coconut source)
        return sorted(read("live.txt").split())  #689 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(live, None, lambda: {"str": lambda: str, "T": lambda: T})  #687 (line in Coconut source)


    assert [live("foo", "baz"), live("foo", "baz"), live("foo"), live("bar")] == [  #691 (line in Coconut source)
        ["bar", "baz", "foo"], ["bar", "baz", "foo"], ["bar", "foo"], ["bar",]]  #692 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_live_files)  #680 (line in Coconut source)
