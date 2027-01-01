#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe558dabb

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_shake.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Development.Shake's rules, from the shake package's own tests."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import os  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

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


@pytest.fixture(autouse=True)  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
def _directory(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #82 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #83 (line in Coconut source)


# Files:



@do  #89 (line in Coconut source)
@_coconut_lazy_annotated  #90 (line in Coconut source)
async def _joined(out: str) -> Action[Unit]:  #90 (line in Coconut source)
    await need(["A.txt", "B.txt"])  #91 (line in Coconut source)
    a = await readFile_("A.txt")  #92 (line in Coconut source)
    b = await readFile_("B.txt")  #93 (line in Coconut source)
    await log("!")  #94 (line in Coconut source)
    return writeFile_(out, a + b)  #95 (line in Coconut source)



def test_rebuilds_what_changed() -> None:  #98 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("AB.txt", _joined)  #99 (line in Coconut source)
    write("A.txt", "AAA")  #100 (line in Coconut source)
    write("B.txt", "BBB")  #101 (line in Coconut source)
    build(rules, "AB.txt")  #102 (line in Coconut source)
    assert (read("AB.txt"), logged()) == ("AAABBB", "!")  #103 (line in Coconut source)
    build(rules, "AB.txt")  #104 (line in Coconut source)
    assert logged() == ""  #105 (line in Coconut source)
    append("A.txt", "aaa")  #106 (line in Coconut source)
    build(rules, "AB.txt")  #107 (line in Coconut source)
    assert (read("AB.txt"), logged()) == ("AAAaaaBBB", "!")  #108 (line in Coconut source)
    os.remove("AB.txt")  #109 (line in Coconut source)
    build(rules, "AB.txt")  #110 (line in Coconut source)
    assert (read("AB.txt"), logged()) == ("AAAaaaBBB", "!")  #111 (line in Coconut source)
    append("AB.txt", "x")  #112 (line in Coconut source)
    build(rules, "AB.txt")  #113 (line in Coconut source)
    assert read("AB.txt") == "AAAaaaBBB"  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rebuilds_what_changed)  #98 (line in Coconut source)


def test_chains() -> None:  #117 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #118 (line in Coconut source)
        "twice.txt",  #119 (line in Coconut source)
            (lambda out: (seqM)(need(["once.txt", "once.txt"]), copyFile_("once.txt", out))))  #120 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #121 (line in Coconut source)
        "once.txt", _coconut_partial(copyFile_, "zero.txt")))  #122 (line in Coconut source)
    write("zero.txt", "xxx")  #124 (line in Coconut source)
    build(rules, "twice.txt")  #125 (line in Coconut source)
    assert read("twice.txt") == "xxx"  #126 (line in Coconut source)
    write("zero.txt", "yyy")  #127 (line in Coconut source)
    build(rules, "once.txt")  #128 (line in Coconut source)
    assert (read("twice.txt"), read("once.txt")) == ("xxx", "yyy")  #129 (line in Coconut source)
    write("zero.txt", "zzz")  #130 (line in Coconut source)
    build(rules, "once.txt", "twice.txt")  #131 (line in Coconut source)
    assert (read("twice.txt"), read("once.txt")) == ("zzz", "zzz")  #132 (line in Coconut source)
    os.remove("twice.txt")  #133 (line in Coconut source)
    build(rules, "twice.txt")  #134 (line in Coconut source)
    assert read("twice.txt") == "zzz"  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chains)  #117 (line in Coconut source)


@do  #138 (line in Coconut source)
@_coconut_lazy_annotated  #139 (line in Coconut source)
async def _needs_listed(out: str) -> Action[Unit]:  #139 (line in Coconut source)
    await need(await readFileLines("ids/source"))  #140 (line in Coconut source)
    return writeFile_(out, "")  #141 (line in Coconut source)



def test_dependencies_are_checked_in_order() -> None:  #144 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #145 (line in Coconut source)
        "ids/out", _needs_listed), (_coconut_op_U25_U3e)(  #146 (line in Coconut source)
        "ids/item_*",  #147 (line in Coconut source)
            (lambda out: (seqM)((seqM)(alwaysRerun, log(out[-1])), writeFile_(out, out)))))  #148 (line in Coconut source)
    write("ids/source", "ids/item_a")  #151 (line in Coconut source)
    build(rules, "ids/out")  #152 (line in Coconut source)
    assert logged() == "a"  #153 (line in Coconut source)
    write("ids/source", "ids/item_b")  #154 (line in Coconut source)
    build(rules, "ids/out")  #155 (line in Coconut source)
    # (it isn't needed any more once the source has changed)
    assert logged() == "b"  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dependencies_are_checked_in_order)  #144 (line in Coconut source)


def test_phony() -> None:  #160 (line in Coconut source)
    rules = all_of(  #161 (line in Coconut source)
        phony("configure", log("c")),  #162 (line in Coconut source)
        phony("install", (seqM)(need(["configure",]), log("i"))), (_coconut_op_U7e_U3e)(  #163 (line in Coconut source)
        "slash/forward", pure(())),  #164 (line in Coconut source)
        phonys(lambda name: Just(log(name[4:])) if name.startswith("log-") else nothing),  #165 (line in Coconut source)
        phony("first", need(["second", "third"])),  #166 (line in Coconut source)
        phony("second", need(["third",])),  #167 (line in Coconut source)
        phony("third", log("3")))  #168 (line in Coconut source)
    build(rules, "configure")  #170 (line in Coconut source)
    build(rules, "install")  #171 (line in Coconut source)
    build(rules, "install")  #172 (line in Coconut source)
    assert logged() == "ccici"  #173 (line in Coconut source)
    build(rules, "slash/forward", "log-xyz", "first", "third")  #174 (line in Coconut source)
    assert logged() == "xyz3"  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_phony)  #160 (line in Coconut source)


def test_phony_actions_run_in_order_when_dependencies_change() -> None:  #178 (line in Coconut source)
    rules = all_of(  #179 (line in Coconut source)
        phony("child", log("X")), phony("parent", (seqM)(log("Y"), need(["child",]))))  #180 (line in Coconut source)
    build(rules, "parent")  #182 (line in Coconut source)
    build(rules, "parent")  #183 (line in Coconut source)
    assert logged() == "YXYX"  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_phony_actions_run_in_order_when_dependencies_change)  #178 (line in Coconut source)


def test_always_rerun() -> None:  #187 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #188 (line in Coconut source)
        "often",  #189 (line in Coconut source)
            (lambda out: (seqM)((seqM)(alwaysRerun, log("o")), writeFileChanged(out, "same"))))  #190 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #191 (line in Coconut source)
        "seldom", (lambda out: (seqM)((seqM)(need(["often",]), log("s")), writeFile_(out, "")))))  #192 (line in Coconut source)
    build(rules, "seldom")  #194 (line in Coconut source)
    build(rules, "seldom", "often")  #195 (line in Coconut source)
    assert logged() == "oso"  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_always_rerun)  #187 (line in Coconut source)


def test_remove_files_after() -> None:  #199 (line in Coconut source)
    rules = all_of(  #200 (line in Coconut source)
        phony("half", removeFilesAfter("dir", ["//*e.txt",])),  #201 (line in Coconut source)
        phony("clean", removeFilesAfter("dir", ["//*",])))  #202 (line in Coconut source)
    write("dir/ae.txt", "")  #204 (line in Coconut source)
    write("dir/ea.txt", "")  #205 (line in Coconut source)
    build(rules, "half")  #206 (line in Coconut source)
    assert os.listdir("dir") == ["ea.txt",]  #207 (line in Coconut source)
    build(rules, "clean")  #208 (line in Coconut source)
    assert not os.path.exists("dir")  #209 (line in Coconut source)


# Several files at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_remove_files_after)  #199 (line in Coconut source)


@do  #215 (line in Coconut source)
@_coconut_lazy_annotated  #216 (line in Coconut source)
async def _even_and_odd(outs: _coconut.typing.Sequence[str]) -> Action[Unit]:  #216 (line in Coconut source)
    numbers = list(_coconut.map(int, await readFileLines("numbers.txt")))  #217 (line in Coconut source)
    await writeFileLines(outs[0], [str(n) for n in numbers if n % 2 == 0])  #218 (line in Coconut source)
    return writeFileLines(outs[1], [str(n) for n in numbers if n % 2])  #219 (line in Coconut source)



def test_several_files() -> None:  #222 (line in Coconut source)
    rules = all_of(  #223 (line in Coconut source)
        want(["even.txt", "odd.txt"]), (_coconut_op_U26_U25_U3e)(  #224 (line in Coconut source)
        ["even.txt", "odd.txt"], (lambda outs: (seqM)(log("!"), _even_and_odd(outs)))), (_coconut_op_U26_U25_U3e)(  #225 (line in Coconut source)
        ["dir1/out.txt", "dir2/out.txt"],  #226 (line in Coconut source)
            (lambda outs: (seqM)(writeFile_(outs[0], "a"), writeFile_(outs[1], "b"))))  #227 (line in Coconut source)
        , (_coconut_op_U7c_U25_U3e)(  #228 (line in Coconut source)
        ["or1.txt", "or2.txt", "or*.txt"], (lambda out: writeFile_(out, out))),  #229 (line in Coconut source)
        (_coconut_op_U26_U3f_U3e)((lambda path: Just([os.path.join(os.path.dirname(path), name) for name in ("a.txt", "b.txt")])  #230 (line in Coconut source)
            if os.path.basename(os.path.dirname(path)) == "pred" else nothing), _coconut_lambda_partial(mapM_, lambda out: writeFile_(out, ""))))  #231 (line in Coconut source)
    write("numbers.txt", "1\n2\n4\n5\n2\n3\n1\n")  #233 (line in Coconut source)
    build(rules)  #234 (line in Coconut source)
    assert (read("even.txt"), read("odd.txt"), logged()) == (  #235 (line in Coconut source)
        "2\n4\n2\n", "1\n5\n3\n1\n", "!")  #236 (line in Coconut source)
    build(rules)  #238 (line in Coconut source)
    assert logged() == ""  #239 (line in Coconut source)
    os.remove("odd.txt")  #240 (line in Coconut source)
    build(rules, "even.txt")  #241 (line in Coconut source)
    assert (read("odd.txt"), logged()) == ("1\n5\n3\n1\n", "!")  #242 (line in Coconut source)
    build(rules, "dir1/out.txt", "pred/a.txt", "or2.txt", "or4.txt")  #243 (line in Coconut source)
    assert (read("dir2/out.txt"), read("pred/b.txt"), read("or4.txt")) == (  #244 (line in Coconut source)
        "b", "", "or4.txt")  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_files)  #222 (line in Coconut source)


def test_removing_something_made_with_a_dependency() -> None:  #249 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #250 (line in Coconut source)
        "out", (lambda out: copyFile_("A1", out))), (_coconut_op_U26_U25_U3e)(  #251 (line in Coconut source)
        ["A1", "A2"], _coconut_lambda_partial(mapM_, lambda out: writeFile_(out, out))))  #252 (line in Coconut source)
    build(rules, "out")  #254 (line in Coconut source)
    os.remove("A2")  #255 (line in Coconut source)
    build(rules, "out")  #256 (line in Coconut source)
    assert (read("out"), os.path.exists("A2")) == ("A1", True)  #257 (line in Coconut source)


# Which rule to use:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_removing_something_made_with_a_dependency)  #249 (line in Coconut source)


def test_priorities() -> None:  #263 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #264 (line in Coconut source)
        "overlap.txt", (lambda out: writeFile_(out, "whole name"))), (_coconut_op_U25_U3e)(  #265 (line in Coconut source)
        "overlap.t*", (lambda out: writeFile_(out, "overlap.t*"))), (_coconut_op_U25_U3e)(  #266 (line in Coconut source)
        "overlap.*", (lambda out: writeFile_(out, "overlap.*"))),  #267 (line in Coconut source)
        priority(4, (_coconut_op_U25_U3e)("high.*", (lambda out: writeFile_(out, "4")))),  #268 (line in Coconut source)
        priority(8, (_coconut_op_U25_U3e)("*.high", (lambda out: writeFile_(out, "8")))),  #269 (line in Coconut source)
        alternatives(all_of((_coconut_op_U25_U3e)(  #270 (line in Coconut source)
            "alternative.t*", (lambda out: writeFile_(out, "alternative.t*"))), (_coconut_op_U25_U3e)(  #271 (line in Coconut source)
            "alternative.*", (lambda out: writeFile_(out, "alternative.*"))))), (_coconut_op_U3f_U3e)(  #272 (line in Coconut source)
        (lambda name: name.startswith("predicate")), (lambda out: writeFile_(out, "?"))))  #274 (line in Coconut source)
    names = [  #276 (line in Coconut source)
        "overlap.foo",  #277 (line in Coconut source)
        "overlap.txt",  #278 (line in Coconut source)
        "high.high",  #279 (line in Coconut source)
        "high.x",  #280 (line in Coconut source)
        "alternative.txt",  #281 (line in Coconut source)
        "alternative.foo",  #282 (line in Coconut source)
        "predicate"]  #283 (line in Coconut source)
    build(rules, *names)  #285 (line in Coconut source)
    assert [read(name) for name in names] == [  #286 (line in Coconut source)
        "overlap.*", "whole name", "8", "4", "alternative.t*", "alternative.*", "?"]  #287 (line in Coconut source)
    error = crash(rules, "overlap.txx")  #289 (line in Coconut source)
    assert "key matches multiple rules" in error and "matched:  2" in error  #290 (line in Coconut source)
    assert "overlap.t*" in error and "overlap.*" in error and "test_shake" in error  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_priorities)  #263 (line in Coconut source)


def test_versions() -> None:  #294 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    def rules(version: int):  #295 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #295 (line in Coconut source)
            versioned(  #296 (line in Coconut source)
                version, (_coconut_op_U25_U3e)(  #297 (line in Coconut source)
                "foo.*", (lambda out: (seqM)(log(str(version)), writeFile_(out, str(version)))))), (_coconut_op_U25_U3e)(  #298 (line in Coconut source)
            "other", (lambda out: (seqM)(log("o"), writeFile_(out, "")))))  #300 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"int": lambda: int})  #295 (line in Coconut source)


    build(rules(1), "foo.txt", "other")  #303 (line in Coconut source)
    build(rules(1), "foo.txt", "other")  #304 (line in Coconut source)
    build(rules(2), "foo.txt", "other")  #305 (line in Coconut source)
    build(rules(2), "foo.txt", "other")  #306 (line in Coconut source)
    assert (logged(), read("foo.txt")) == ("1o2", "2")  #307 (line in Coconut source)
    build(rules(2), "foo.txt", opts=shakeOptions._replace(shakeVersion="new"))  #308 (line in Coconut source)
    build(  #309 (line in Coconut source)
        rules(2),  #310 (line in Coconut source)
        "foo.txt",  #311 (line in Coconut source)
        opts=shakeOptions._replace(shakeVersion="newer", shakeVersionIgnore=True))  #312 (line in Coconut source)
    assert logged() == "2"  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_versions)  #294 (line in Coconut source)


def test_targets() -> None:  #317 (line in Coconut source)
    rules = all_of(  #318 (line in Coconut source)
        phony("a", pure(())),  #319 (line in Coconut source)
        withTargetDocs("What b does", phony("b", pure(()))),  #320 (line in Coconut source)
        withoutTargets(phony("hidden", pure(()))), (_coconut_op_U25_U3e)(  #321 (line in Coconut source)
        "file1", (lambda _: pure(()))), (_coconut_op_U7c_U25_U3e)(  #322 (line in Coconut source)
        ["file2", "file3"], (lambda _: pure(()))), (_coconut_op_U26_U25_U3e)(  #323 (line in Coconut source)
        ["file4", "file5"], (lambda _: pure(()))),  #324 (line in Coconut source)
        addHelpSuffix("Don't Panic"))  #325 (line in Coconut source)
    assert unIO(getTargets(shakeOptions, rules)) == [  #327 (line in Coconut source)
        ("a", nothing),  #328 (line in Coconut source)
        ("b", Just("What b does")),  #329 (line in Coconut source)
        ("file1", nothing),  #330 (line in Coconut source)
        ("file2", nothing),  #331 (line in Coconut source)
        ("file3", nothing),  #332 (line in Coconut source)
        ("file4", nothing),  #333 (line in Coconut source)
        ("file5", nothing)]  #334 (line in Coconut source)
    help_text = "\n".join(build(rules, "--help"))  #336 (line in Coconut source)
    assert "  - b - What b does\n" in help_text and help_text.endswith("Don't Panic")  #337 (line in Coconut source)


# How files are compared:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_targets)  #317 (line in Coconut source)


def test_digests() -> None:  #343 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("Out.txt", (lambda out: (seqM)(copyFile_("In.txt", out), log("!"))))  #344 (line in Coconut source)

    @_coconut_tco  #346 (line in Coconut source)
    def runs(text: str, *flags: str) -> str:  #346 (line in Coconut source)
        write("In.txt", text)  #347 (line in Coconut source)
        build(rules, "Out.txt", *flags)  #348 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #349 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #346 (line in Coconut source)


    assert [  #351 (line in Coconut source)
        runs("X", "--digest-and"),  #352 (line in Coconut source)
        runs("X", "--digest-and"),  #353 (line in Coconut source)
        runs("Y", "--digest-and"),  #354 (line in Coconut source)
        runs("Y", "--digest"),  #355 (line in Coconut source)
        runs("Z", "--digest"),  #356 (line in Coconut source)
        runs("Z", "--digest-and-input"),  #357 (line in Coconut source)
        runs("Q", "--digest-and-input"),  #358 (line in Coconut source)
        runs("Q", "--digest-or"),  #359 (line in Coconut source)
        runs("Q", "--digest-not")  #360 (line in Coconut source)
        ] == ["!", "", "!", "", "!", "", "!", "!", "!"]  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_digests)  #343 (line in Coconut source)


def test_outputs_that_are_the_same_with_digests() -> None:  #364 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #365 (line in Coconut source)
        "middle",  #366 (line in Coconut source)
            (lambda out: (bind)(readFile_("source"), (lambda text: writeFile_(out, text[:1])))))  #367 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #368 (line in Coconut source)
        "last", (lambda out: (seqM)((seqM)(need(["middle",]), log("!")), writeFile_(out, "")))))  #369 (line in Coconut source)
    opts = shakeOptions._replace(shakeChange=ChangeModtimeAndDigest())  #371 (line in Coconut source)
    write("source", "abc")  #372 (line in Coconut source)
    build(rules, "last", opts=opts)  #373 (line in Coconut source)
    write("source", "axy")  #374 (line in Coconut source)
    build(rules, "last", opts=opts)  #375 (line in Coconut source)
    assert logged() == "!"  #376 (line in Coconut source)
    build(rules, "last", opts=opts._replace(shakeChange=ChangeDigest()))  #377 (line in Coconut source)
    write("source", "bxy")  #378 (line in Coconut source)
    build(rules, "last", opts=opts)  #379 (line in Coconut source)
    assert logged() == "!"  #380 (line in Coconut source)


# Directories and the environment:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_outputs_that_are_the_same_with_digests)  #364 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _listing(kind: str, name: str) -> Action[_coconut.typing.Sequence[str]]:  #386 (line in Coconut source)
    _coconut_case_match_to_0 = kind  #386 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #387 (line in Coconut source)
    if TYPE_CHECKING:  #387 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #387 (line in Coconut source)
    if _coconut_case_match_to_0 == "contents":  #387 (line in Coconut source)
        _coconut_case_match_check_0 = True  #387 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #387 (line in Coconut source)
        return _coconut_tail_call_of(getDirectoryContents)(name)  #387 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #388 (line in Coconut source)
        if _coconut_case_match_to_0 == "dirs":  #388 (line in Coconut source)
            _coconut_case_match_check_0 = True  #388 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #388 (line in Coconut source)
            return _coconut_tail_call_of(getDirectoryDirs)(name)  #388 (line in Coconut source)
    return _coconut_tail_call_of(getDirectoryFiles)(name.split(" ")[0], name.split(" ")[1:])  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listing)  #386 (line in Coconut source)


def test_directories() -> None:  #392 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def listed(kind: str, name: str) -> str:  #393 (line in Coconut source)
        target = (  #394 (line in Coconut source)
            f"out/{kind}{name.replace('*', '+').replace('/', '-')}{len(os.listdir('.'))}")  #395 (line in Coconut source)
        build((_coconut_op_U25_U3e)(  #397 (line in Coconut source)
            target,  #398 (line in Coconut source)
                (lambda out: (bind)(_listing(kind, name),  #399 (line in Coconut source)
                    (lambda found: writeFile_(out, " ".join(sorted(found))))))),  #400 (line in Coconut source)
            target)  #403 (line in Coconut source)
        return _coconut_tail_call_of(read)(target)  #405 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed, None, lambda: {"str": lambda: str})  #393 (line in Coconut source)


    assert [listed("files", " *.txt"), listed("dirs", "")] == ["", ".shake out"]  #407 (line in Coconut source)
    consume((write(path, "") for path in ["A.txt", "B.txt", "C.txt/D.txt", "C.txt/E.xtx"]))  #408 (line in Coconut source)
    assert [  #409 (line in Coconut source)
        listed("files", " *.txt"),  #410 (line in Coconut source)
        listed("dirs", ""),  #411 (line in Coconut source)
        listed("files", " //*.txt"),  #412 (line in Coconut source)
        listed("files", "C.txt *.txt"),  #413 (line in Coconut source)
        listed("files", " *.txt //*.xtx"),  #414 (line in Coconut source)
        listed("files", " C.txt/*"),  #415 (line in Coconut source)
        listed("files", " missing/*"),  #416 (line in Coconut source)
        listed("contents", "C.txt")  #417 (line in Coconut source)
        ] == [  #418 (line in Coconut source)
        "A.txt B.txt",  #419 (line in Coconut source)
        ".shake C.txt out",  #420 (line in Coconut source)
        "A.txt B.txt C.txt/D.txt",  #421 (line in Coconut source)
        "D.txt",  #422 (line in Coconut source)
        "A.txt B.txt C.txt/E.xtx",  #423 (line in Coconut source)
        "C.txt/D.txt C.txt/E.xtx",  #424 (line in Coconut source)
        "",  #425 (line in Coconut source)
        "D.txt E.xtx"]  #426 (line in Coconut source)
    assert raised(lambda: listed("files", "missing *")) is not None  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_directories)  #392 (line in Coconut source)


@do  #431 (line in Coconut source)
@_coconut_lazy_annotated  #432 (line in Coconut source)
async def _exist(out: str) -> Action[Unit]:  #432 (line in Coconut source)
    found = [str(int(x)) for x in [  #433 (line in Coconut source)
        await doesFileExist("A"),  #434 (line in Coconut source)
        await doesFileExist("B"),  #435 (line in Coconut source)
        await doesDirectoryExist("A"),  #436 (line in Coconut source)
        await doesDirectoryExist("B")]]  #437 (line in Coconut source)
    await log("!")  #439 (line in Coconut source)
    return writeFile_(out, "".join(found))  #440 (line in Coconut source)



def test_existence_is_checked_again() -> None:  #443 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out", _exist)  #444 (line in Coconut source)

    def runs() -> (_coconut.typing.Tuple[str, str]):  #446 (line in Coconut source)
        build(rules, "out")  #447 (line in Coconut source)
        return (read("out"), logged())  #448 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str})  #446 (line in Coconut source)


    first = runs()  #450 (line in Coconut source)
    write("A", "")  #451 (line in Coconut source)
    second = runs()  #452 (line in Coconut source)
    os.mkdir("B")  #453 (line in Coconut source)
    assert [first, second, runs(), runs()] == [  #454 (line in Coconut source)
        ("0000", "!"), ("1000", "!"), ("1001", "!"), ("1001", "")]  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_existence_is_checked_again)  #443 (line in Coconut source)


def test_environment(monkeypatch: T.Any) -> None:  #459 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out",  #460 (line in Coconut source)
        (lambda out: (bind)(getEnvWithDefault("none", "SHAKE_TEST"),  #461 (line in Coconut source)
            (lambda x: (seqM)(log("!"), writeFile_(out, x))))))  #462 (line in Coconut source)
    monkeypatch.delenv("SHAKE_TEST", raising=False)  #465 (line in Coconut source)
    build(rules, "out")  #466 (line in Coconut source)
    assert read("out") == "none"  #467 (line in Coconut source)
    monkeypatch.setenv("SHAKE_TEST", "some")  #468 (line in Coconut source)
    build(rules, "out")  #469 (line in Coconut source)
    build(rules, "out")  #470 (line in Coconut source)
    assert (read("out"), logged()) == ("some", "!!")  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_environment)  #459 (line in Coconut source)


@pytest.mark.parametrize("pattern, removed, kept", [  #474 (line in Coconut source)
    ("//bob", ["test/bob", "more/bob"], ["extra/obo",]),  #475 (line in Coconut source)
    ("*.hs", ["test.hs",], ["extra/more.hs", "new.txt"]),  #476 (line in Coconut source)
    ("baz", ["baz/bob",], ["foo", "bar/bob"]),  #477 (line in Coconut source)
    ("Foo//*", ["Foo/bar", "Foo/Quux/bar"], []),  #478 (line in Coconut source)
    ("//*.txt", ["more/a.txt",], ["more/b",]),  #479 (line in Coconut source)
    ("a//b", ["a/c/b",], [])])  #480 (line in Coconut source)
@_coconut_lazy_annotated  #482 (line in Coconut source)
def test_remove_files(pattern: str, removed: T.List[str], kept: T.List[str]) -> None:  #482 (line in Coconut source)
    consume((write(path, "") for path in removed + kept))  #483 (line in Coconut source)
    unIO(removeFiles(".", [pattern,]))  #484 (line in Coconut source)
    assert (  #485 (line in Coconut source)
        [os.path.exists(path) for path in removed + kept]  #486 (line in Coconut source)
        == [False,] * len(removed) + [True,] * len(kept))  #487 (line in Coconut source)


# Oracles:



class Name(_coconut.collections.namedtuple("Name", ()), RuleResult[str]):  #494 (line in Coconut source)
    __slots__ = ()  #494 (line in Coconut source)
    _coconut_is_data = True  #494 (line in Coconut source)
    __match_args__ = ()  #494 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #494 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #494 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #494 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #494 (line in Coconut source)
    def __eq__(self, other):  #494 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #494 (line in Coconut source)
    def __hash__(self):  #494 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #494 (line in Coconut source)
    if not TYPE_CHECKING:  #494 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #494 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #494 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #494 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #494 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #494 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #494 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #494 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #494 (line in Coconut source)
        __iter_getitem__ = None  #494 (line in Coconut source)

class Length(_coconut.NamedTuple("Length", [("path", 'str')]), RuleResult[int]):  #495 (line in Coconut source)
    __slots__ = ()  #495 (line in Coconut source)
    _coconut_is_data = True  #495 (line in Coconut source)
    __match_args__ = ('path',)  #495 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #495 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #495 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #495 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #495 (line in Coconut source)
    def __eq__(self, other):  #495 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #495 (line in Coconut source)
    def __hash__(self):  #495 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #495 (line in Coconut source)
    if not TYPE_CHECKING:  #495 (line in Coconut source)
        path: str  #495 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #495 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #495 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #495 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #495 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #495 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #495 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #495 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #495 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #495 (line in Coconut source)
        __iter_getitem__ = None  #495 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #495 (line in Coconut source)
class Contents(_coconut.NamedTuple("Contents", [("path", 'str')]), RuleResult[str]):  #496 (line in Coconut source)
    __slots__ = ()  #496 (line in Coconut source)
    _coconut_is_data = True  #496 (line in Coconut source)
    __match_args__ = ('path',)  #496 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #496 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #496 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #496 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #496 (line in Coconut source)
    def __eq__(self, other):  #496 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #496 (line in Coconut source)
    def __hash__(self):  #496 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #496 (line in Coconut source)
    if not TYPE_CHECKING:  #496 (line in Coconut source)
        path: str  #496 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #496 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #496 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #496 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #496 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #496 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #496 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #496 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #496 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #496 (line in Coconut source)
        __iter_getitem__ = None  #496 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #496 (line in Coconut source)


def test_oracles() -> None:  #499 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def rules(name: str):  #500 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #500 (line in Coconut source)
            addOracle(Name, lambda _: pure(name)), (_coconut_op_U25_U3e)(  #501 (line in Coconut source)
            "out",  #502 (line in Coconut source)
                (lambda out: (bind)(askOracle(Name()), (lambda x: (seqM)(log("!"), writeFile_(out, x)))))))  #503 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"str": lambda: str})  #500 (line in Coconut source)


    build(rules("one"), "out")  #507 (line in Coconut source)
    build(rules("one"), "out")  #508 (line in Coconut source)
    build(rules("two"), "out")  #509 (line in Coconut source)
    assert (read("out"), logged()) == ("two", "!!")  #510 (line in Coconut source)
    assert "(or addOracle)" in crash((_coconut_op_U25_U3e)(  #511 (line in Coconut source)
        "out", (lambda _: (seqM)(askOracle(Name()), pure(())))), "out")  #512 (line in Coconut source)
    twice = crash(all_of(rules("one"), addOracle(Name, lambda _: pure(""))), "out")  #514 (line in Coconut source)
    assert "defined twice" in twice and twice.count("test_shake.coco") == 2  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oracles)  #499 (line in Coconut source)


def test_oracles_that_are_cached_or_hashed() -> None:  #518 (line in Coconut source)
    @_coconut_tco  #519 (line in Coconut source)
    def rules():  #519 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #519 (line in Coconut source)
            addOracleCache(  #520 (line in Coconut source)
                Length,  #521 (line in Coconut source)
                lambda q: (bind)((seqM)(log("#"), readFile_(q.path)), (lambda text: pure(len(text))))),  #522 (line in Coconut source)
            addOracleHash(Contents, lambda q: (seqM)(log("%"), readFile_(q.path))), (_coconut_op_U25_U3e)(  #524 (line in Coconut source)
            "length",  #525 (line in Coconut source)
                (lambda out: (bind)(askOracle(Length("in")),  #526 (line in Coconut source)
                    (lambda n: (seqM)(log("!"), writeFile_(out, str(n)))))))  #527 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #529 (line in Coconut source)
            "contents",  #530 (line in Coconut source)
                (lambda out: (bind)(askOracle(Contents("in")),  #531 (line in Coconut source)
                    (lambda text: (seqM)(log("!"), writeFile_(out, text)))))))  #532 (line in Coconut source)


    @_coconut_tco  #537 (line in Coconut source)
    def runs(text: str, target: str) -> str:  #537 (line in Coconut source)
        write("in", text)  #538 (line in Coconut source)
        build(rules(), target)  #539 (line in Coconut source)
        build(rules(), target)  #540 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #541 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #537 (line in Coconut source)


    assert [runs("aaa", "length"), runs("zzz", "length"), runs("zzzz", "length")] == [  #543 (line in Coconut source)
        "#!", "#", "#!"]  #544 (line in Coconut source)
    # (the question is asked in every build)
    assert [runs("a", "contents"), runs("a", "contents"), runs("b", "contents")] == [  #547 (line in Coconut source)
        "%!%", "%%", "%!%"]  #548 (line in Coconut source)


# What isn't a dependency:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oracles_that_are_cached_or_hashed)  #518 (line in Coconut source)


def test_order_only() -> None:  #555 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #556 (line in Coconut source)
        "bar", (lambda out: copyFile_("bar.in", out))), (_coconut_op_U25_U3e)(  #557 (line in Coconut source)
        "foo",  #558 (line in Coconut source)
            (lambda out: (seqM)((seqM)(  #559 (line in Coconut source)
            (seqM)(  #561 (line in Coconut source)
            orderOnly(["bar",]), log("f")), do_io(  #559 (line in Coconut source)
                lambda: write(out, read("bar")))),  #560 (line in Coconut source)
            need(["bar",])))), (_coconut_op_U25_U3e)(  #561 (line in Coconut source)
        "baz", (lambda out: (seqM)((seqM)(orderOnly(["bar",]), log("z")), writeFile_(out, "")))))  #563 (line in Coconut source)
    write("bar.in", "in")  #565 (line in Coconut source)
    build(rules, "foo", "baz")  #566 (line in Coconut source)
    write("bar.in", "out")  #567 (line in Coconut source)
    build(rules, "foo", "baz")  #568 (line in Coconut source)
    assert (read("foo"), logged()) in [("out", "fzf"), ("out", "zff")]  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order_only)  #555 (line in Coconut source)


@do  #572 (line in Coconut source)
@_coconut_lazy_annotated  #573 (line in Coconut source)
async def _changed(out: str) -> Action[Unit]:  #573 (line in Coconut source)
    changed = await needHasChanged(["An", "Bn"])  #574 (line in Coconut source)
    mine = await resultHasChanged(out)  #575 (line in Coconut source)
    return writeFile_(out, " ".join([*changed, *([out,] if mine else [])]))  #576 (line in Coconut source)



def test_what_has_changed() -> None:  #579 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("On", _changed)  #580 (line in Coconut source)

    @_coconut_tco  #582 (line in Coconut source)
    def runs() -> str:  #582 (line in Coconut source)
        build(rules, "On")  #583 (line in Coconut source)
        return _coconut_tail_call_of(read)("On")  #584 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #582 (line in Coconut source)


    write("An", "1")  #586 (line in Coconut source)
    write("Bn", "1")  #587 (line in Coconut source)
    first = runs()  #588 (line in Coconut source)
    write("An", "1")  #589 (line in Coconut source)
    second = runs()  #590 (line in Coconut source)
    write("Bn", "1")  #591 (line in Coconut source)
    third = runs()  #592 (line in Coconut source)
    os.remove("On")  #593 (line in Coconut source)
    assert [first, second, third, runs()] == ["An Bn On", "An", "Bn", "On"]  #594 (line in Coconut source)


# Rebuilding or skipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_has_changed)  #579 (line in Coconut source)


def test_rebuild_and_skip() -> None:  #600 (line in Coconut source)
    @_coconut_tco  #601 (line in Coconut source)
    def rules(stamp: str):  #601 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #601 (line in Coconut source)
            want(["a.txt",]), (_coconut_op_U25_U3e)(  #602 (line in Coconut source)
            "a.txt",  #603 (line in Coconut source)
                (lambda out: (bind)(readFile_("b.txt"), (lambda text: writeFile_(out, text + stamp)))))  #604 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #605 (line in Coconut source)
            "b.txt",  #606 (line in Coconut source)
                (lambda out: (bind)(readFile_("c.txt"), (lambda text: writeFile_(out, text + stamp))))))  #607 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"str": lambda: str})  #601 (line in Coconut source)


    def runs(stamp: str, text: str, *flags: str) -> str:  #611 (line in Coconut source)
        if not os.path.exists("c.txt") or read("c.txt") != text:  #612 (line in Coconut source)
            write("c.txt", text)  #613 (line in Coconut source)
        build(rules(stamp), *flags)  #614 (line in Coconut source)
        return read("b.txt") + " " + read("a.txt")  #615 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #611 (line in Coconut source)


    assert [  #617 (line in Coconut source)
        runs("1", "x"),  #618 (line in Coconut source)
        runs("2", "x"),  #619 (line in Coconut source)
        runs("3", "x", "--rebuild=a.*"),  #620 (line in Coconut source)
        runs("4", "x"),  #621 (line in Coconut source)
        runs("5", "x", "--rebuild=b.*"),  #622 (line in Coconut source)
        runs("6", "x", "--rebuild"),  #623 (line in Coconut source)
        runs("7", "x"),  #624 (line in Coconut source)
        runs("8", "y")  #625 (line in Coconut source)
        ] == ["x1 x11", "x1 x11", "x1 x13", "x1 x13", "x5 x55", "x6 x66", "x6 x66", "y8 y88"]  #626 (line in Coconut source)
    assert [  #627 (line in Coconut source)
        runs("2", "z", "--skip=a.*"),  #628 (line in Coconut source)
        runs("3", "z"),  #629 (line in Coconut source)
        runs("4", "w", "--skip=b.*"),  #630 (line in Coconut source)
        runs("5", "w", "--skip=b.*"),  #631 (line in Coconut source)
        runs("6", "w"),  #632 (line in Coconut source)
        runs("7", "a", "--skip=c.*"),  #633 (line in Coconut source)
        runs("8", "a", "--skip=b.*"),  #634 (line in Coconut source)
        runs("9", "a", "--skip=a.*"),  #635 (line in Coconut source)
        runs("0", "a")  #636 (line in Coconut source)
        ] == ["z2 y88", "z2 z23", "z2 z23", "z2 z23", "w6 w66", "w6 w66", "w6 w66", "a9 w66", "a9 a90"]  #637 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rebuild_and_skip)  #600 (line in Coconut source)


def test_errors() -> None:  #643 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #644 (line in Coconut source)
        "norule", (lambda _: need(["norule_isavailable",]))), (_coconut_op_U25_U3e)(  #645 (line in Coconut source)
        "failcreate", (lambda _: pure(()))), (_coconut_op_U26_U25_U3e)(  #646 (line in Coconut source)
        ["failcreates", "failcreates2"], (lambda outs: writeFile_(outs[0], ""))), (_coconut_op_U25_U3e)(  #647 (line in Coconut source)
        "recursive", (lambda _: need(["intermediate",]))), (_coconut_op_U25_U3e)(  #648 (line in Coconut source)
        "intermediate", (lambda _: need(["recursive",]))), (_coconut_op_U25_U3e)(  #649 (line in Coconut source)
        "stack1", (lambda _: need(["stack2",]))), (_coconut_op_U25_U3e)(  #650 (line in Coconut source)
        "stack2", (lambda _: need(["stack3",]))), (_coconut_op_U25_U3e)(  #651 (line in Coconut source)
        "stack3", (lambda _: do_io(lambda: 1 // 0))), (_coconut_op_U25_U3e)(  #652 (line in Coconut source)
        "fresh_dir", (lambda out: do_io(lambda: os.mkdir(out)))), (_coconut_op_U25_U3e)(  #653 (line in Coconut source)
        "need_dir",  #654 (line in Coconut source)
            (lambda _: (seqM)(do_io(lambda: os.makedirs("existing", exist_ok=True)), need(  #655 (line in Coconut source)
                ["existing",])))), (_coconut_op_U25_U3e)(  #656 (line in Coconut source)
        "produces1",  #659 (line in Coconut source)
            (lambda out: (seqM)(  #660 (line in Coconut source)
            (seqM)(  #662 (line in Coconut source)
            produces([out + ".also",]), writeFile_(  #660 (line in Coconut source)
                out + ".also", "")),  #661 (line in Coconut source)
            writeFile_(out, ""))))  #662 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #663 (line in Coconut source)
        "produces2", (lambda out: (seqM)(produces([out + ".also",]), writeFile_(out, "")))))  #664 (line in Coconut source)
    expected = {  #666 (line in Coconut source)
        "norule": ["norule_isavailable", "no rule available", "Depends on: norule"],  #667 (line in Coconut source)
        "failcreate": ["failcreate", "did not produce"],  #668 (line in Coconut source)
        "failcreates": ["failed to produce 1 file (out of 2)", "failcreates2 - MISSING"],  #669 (line in Coconut source)
        "recursive": ["recursive", "intermediate"],  #670 (line in Coconut source)
        "stack1": [  #671 (line in Coconut source)
            "Depends on: stack1",  #672 (line in Coconut source)
            "Depends on: stack2",  #673 (line in Coconut source)
            "Depends on: stack3",  #674 (line in Coconut source)
            "ZeroDivisionError"],  #675 (line in Coconut source)
        "fresh_dir": ["expected a file, got a directory", "fresh_dir"],  #677 (line in Coconut source)
        "need_dir": ["expected a file, got a directory", "existing"],  #678 (line in Coconut source)
        "produces2": ["produces", "produces2.also"]}  #679 (line in Coconut source)
    assert {  #681 (line in Coconut source)
        target: [part for part in parts if part not in crash(rules, target)]  #682 (line in Coconut source)
        for target, parts in expected.items()  #683 (line in Coconut source)
        } == {target: [] for target in expected}  #684 (line in Coconut source)
    build(rules, "produces1")  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #643 (line in Coconut source)


def test_errors_do_not_persist() -> None:  #688 (line in Coconut source)
    @do  #689 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "Action": lambda: not TYPE_CHECKING and Action, "Unit": lambda: not TYPE_CHECKING and Unit})  #690 (line in Coconut source)
    async def middle(out: str) -> Action[Unit]:  #690 (line in Coconut source)
        text = await readFile_("source")  #691 (line in Coconut source)
        await when(text == "die", (seqM)(log("E"), do_io(lambda: 1 // 0)))  #692 (line in Coconut source)
        return writeFileChanged(out, text)  #693 (line in Coconut source)


    rules = all_of((_coconut_op_U25_U3e)("middle", middle), (_coconut_op_U25_U3e)("out",  #695 (line in Coconut source)
        (lambda out: (seqM)((seqM)((seqM)(log("<"), need(["middle",])), log(">")), writeFile_(  #696 (line in Coconut source)
            out, "")))))  #697 (line in Coconut source)

    @_coconut_tco  #701 (line in Coconut source)
    def runs(text: str) -> str:  #701 (line in Coconut source)
        write("source", text)  #702 (line in Coconut source)
        raised(lambda: build(rules, "out"))  #703 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #704 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #701 (line in Coconut source)


    assert [runs("test"), runs("die"), runs("test"), runs("more")] == [  #706 (line in Coconut source)
        "<>", "E<", "", "<>"]  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_do_not_persist)  #688 (line in Coconut source)


def test_keep_going() -> None:  #711 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #712 (line in Coconut source)
        "good", (lambda out: writeFile_(out, ""))),  #713 (line in Coconut source)
        phony("bad", do_io(lambda: 1 // 0)),  #714 (line in Coconut source)
        phony("worse", do_io(lambda: [][0])))  #715 (line in Coconut source)
    crash(rules, "bad", "good")  #717 (line in Coconut source)
    assert not os.path.exists("good")  #718 (line in Coconut source)
    error = crash(rules, "bad", "good", "--keep-going")  #719 (line in Coconut source)
    assert os.path.exists("good") and "ZeroDivisionError" in error  #720 (line in Coconut source)
    messages = "\n".join(attempt(rules, "bad", "worse", "-k")[1])  #721 (line in Coconut source)
    assert "ZeroDivisionError" in messages and "IndexError" in messages  #722 (line in Coconut source)


# Lint:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keep_going)  #711 (line in Coconut source)


def _lint(rules: T.Any, *targets: str) -> str:  #728 (line in Coconut source)
    return str(raised(lambda: build(rules, "--lint", *targets)))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lint)  #728 (line in Coconut source)


def test_lint() -> None:  #732 (line in Coconut source)
    rules = all_of(  #733 (line in Coconut source)
        addOracle(  #734 (line in Coconut source)
            Name, lambda _: (seqM)(do_io(lambda: (os.mkdir("dir"), os.chdir("dir"))), pure("")))  #735 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #736 (line in Coconut source)
        "changedir", (lambda out: (seqM)(askOracle(Name()), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #737 (line in Coconut source)
        "existence",  #738 (line in Coconut source)
            (lambda out: (seqM)(  #739 (line in Coconut source)
            (seqM)(  #741 (line in Coconut source)
            doesFileExist("exists"), writeFile_(  #739 (line in Coconut source)
                "exists", "")),  #740 (line in Coconut source)
            writeFile_(out, ""))))  #741 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #742 (line in Coconut source)
        "createonce", (lambda out: writeFile_(out, "X"))), (_coconut_op_U25_U3e)(  #743 (line in Coconut source)
        "createtwice",  #744 (line in Coconut source)
            (lambda out: (seqM)(  #745 (line in Coconut source)
            (seqM)(  #747 (line in Coconut source)
            need(["createonce",]), do_io(  #745 (line in Coconut source)
                lambda: write("createonce", "Y"))),  #746 (line in Coconut source)
            writeFile_(out, ""))))  #747 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #748 (line in Coconut source)
        "copy", (lambda out: copyFile_("source", out))), (_coconut_op_U25_U3e)(  #749 (line in Coconut source)
        "gen*", (lambda out: writeFile_(out, out))), (_coconut_op_U25_U3e)(  #750 (line in Coconut source)
        "needed1", (lambda out: (seqM)(needed(["gen1",]), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #751 (line in Coconut source)
        "needed2",  #752 (line in Coconut source)
            (lambda out: (seqM)((seqM)(orderOnly(["gen2",]), needed(["gen2",])), writeFile_(out, ""))))  #753 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #754 (line in Coconut source)
        "write1",  #755 (line in Coconut source)
            (lambda out: (seqM)((seqM)(trackWrite([out, "gen3"]), need(["gen3",])), writeFile_(  #756 (line in Coconut source)
                out, ""))))  #757 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #759 (line in Coconut source)
        "read1", (lambda out: (seqM)(trackRead(["source",]), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #760 (line in Coconut source)
        "read2",  #761 (line in Coconut source)
            (lambda out: (seqM)((seqM)(trackRead(["source",]), need(["source",])), writeFile_(  #762 (line in Coconut source)
                out, ""))))  #763 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #765 (line in Coconut source)
        "read3",  #766 (line in Coconut source)
            (lambda out: (seqM)((seqM)(trackRead(["copy",]), need(["copy",])), writeFile_(out, "")))))  #767 (line in Coconut source)
    write("source", "")  #770 (line in Coconut source)
    where = os.getcwd()  #771 (line in Coconut source)
    assert "current directory has changed" in _lint(rules, "changedir")  #772 (line in Coconut source)
    os.chdir(where)  #773 (line in Coconut source)
    assert (  #774 (line in Coconut source)
        [_lint(rules, target) for target in ["createonce", "needed2", "read2"]]  #775 (line in Coconut source)
        == ["None",] * 3)  #776 (line in Coconut source)
    expected = {  #778 (line in Coconut source)
        "existence": "changed since being depended upon",  #779 (line in Coconut source)
        "createtwice": "changed since being depended upon",  #780 (line in Coconut source)
        "needed1": "'needed' file required rebuilding",  #781 (line in Coconut source)
        "write1": "not have its creation tracked",  #782 (line in Coconut source)
        "read1": "used but not depended upon",  #783 (line in Coconut source)
        "read3": "depended upon after being used"}  #784 (line in Coconut source)
    assert {target: part in _lint(rules, target) for target, part in expected.items()} == {  #786 (line in Coconut source)
        target: True for target in expected}  #787 (line in Coconut source)
    build(rules, "read1")  #789 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lint)  #732 (line in Coconut source)


def test_options() -> None:  #795 (line in Coconut source)
    rules = phony(  #796 (line in Coconut source)
        "threads",  #797 (line in Coconut source)
        (bind)(getShakeOptions,  #798 (line in Coconut source)
            (lambda opts: writeFile_("threads.txt", str(opts.shakeThreads)))))  #799 (line in Coconut source)
    build(rules, "threads", "-j3")  #802 (line in Coconut source)
    assert read("threads.txt") == "3"  #803 (line in Coconut source)
    build(rules, "threads", "-j")  #804 (line in Coconut source)
    assert read("threads.txt") == str(os.cpu_count())  #805 (line in Coconut source)
    error, messages = attempt(rules, "-jx")  #806 (line in Coconut source)
    assert (_coconut.isinstance)(error, SystemExit) and "requires a number" in messages[0]  #807 (line in Coconut source)
    assert "nothing to do" in "\n".join(build(rules))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #795 (line in Coconut source)


def test_live_files() -> None:  #811 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #812 (line in Coconut source)
        "foo", (lambda out: (seqM)(need(["bar",]), writeFile_(out, "")))), (_coconut_op_U25_U3e)(  #813 (line in Coconut source)
        "bar", (lambda out: writeFile_(out, ""))), (_coconut_op_U25_U3e)(  #814 (line in Coconut source)
        "baz", (lambda out: writeFile_(out, ""))))  #815 (line in Coconut source)

    def live(*targets: str) -> T.List[str]:  #818 (line in Coconut source)
        build(rules, "--live=live.txt", *targets)  #819 (line in Coconut source)
        return sorted(read("live.txt").split())  #820 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(live, None, lambda: {"str": lambda: str, "T": lambda: T})  #818 (line in Coconut source)


    assert [live("foo", "baz"), live("foo", "baz"), live("foo"), live("bar")] == [  #822 (line in Coconut source)
        ["bar", "baz", "foo"], ["bar", "baz", "foo"], ["bar", "foo"], ["bar",]]  #823 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_live_files)  #811 (line in Coconut source)
