#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x25edca95

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_progress_bar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of System.ProgressBar, mostly those of Haskell's terminal-progress-bar package."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import io  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import _coconut_op_U3c_U3e  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #12 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #13 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #13 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #13 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #13 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #13 (line in Coconut source)
from prelude.System.ProgressBar import Clear  #16 (line in Coconut source)
from prelude.System.ProgressBar import ConstantWidth  #16 (line in Coconut source)
from prelude.System.ProgressBar import Progress  #16 (line in Coconut source)
from prelude.System.ProgressBar import Style  #16 (line in Coconut source)
from prelude.System.ProgressBar import Timing  #16 (line in Coconut source)
from prelude.System.ProgressBar import defStyle  #16 (line in Coconut source)
from prelude.System.ProgressBar import elapsedTime  #16 (line in Coconut source)
from prelude.System.ProgressBar import exact  #16 (line in Coconut source)
from prelude.System.ProgressBar import hNewProgressBar  #16 (line in Coconut source)
from prelude.System.ProgressBar import incProgress  #16 (line in Coconut source)
from prelude.System.ProgressBar import msg  #16 (line in Coconut source)
from prelude.System.ProgressBar import percentage  #16 (line in Coconut source)
from prelude.System.ProgressBar import remainingTime  #16 (line in Coconut source)
from prelude.System.ProgressBar import renderDuration  #16 (line in Coconut source)
from prelude.System.ProgressBar import renderProgressBar  #16 (line in Coconut source)
from prelude.System.ProgressBar import totalTime  #16 (line in Coconut source)
from prelude.System.ProgressBar import updateProgress  #16 (line in Coconut source)

START = UTCTime(fromGregorian(2000, 1, 1), secondsToDiffTime(0))  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def after(seconds):  #39 (line in Coconut source)
    return _coconut_tail_call_of(Timing)(START, addUTCTime(secondsToNominalDiffTime(seconds), START))  #39 (line in Coconut source)



@pytest.mark.parametrize("expected, prefix, postfix, width, done, todo", [  #42 (line in Coconut source)
    ("[]", "", "", 0, 0, 0),  #43 (line in Coconut source)
    ("pre []", "pre", "", 0, 0, 0),  #44 (line in Coconut source)
    ("[] post", "", msg("post"), 0, 0, 0),  #45 (line in Coconut source)
    ("pre [] post", "pre", "post", 0, 0, 0),  #46 (line in Coconut source)
    ("[....]", "", "", 6, 0, 1),  #47 (line in Coconut source)
    ("[=>..]", "", "", 6, 49, 100),  #48 (line in Coconut source)
    ("[==>.]", "", "", 6, 1, 2),  #49 (line in Coconut source)
    ("[===>]", "", "", 6, 99, 100),  #50 (line in Coconut source)
    ("[====]", "", "", 6, 1, 1),  #51 (line in Coconut source)
    ("[====]", "", "", 6, 2, 1),  #52 (line in Coconut source)
    ("  0% [....]", percentage, "", 11, 0, 1),  #53 (line in Coconut source)
    ("100% [====]", percentage, "", 11, 1, 1),  #54 (line in Coconut source)
    (" 50% [==>.]", percentage, "", 11, 1, 2),  #55 (line in Coconut source)
    ("200% [====]", percentage, "", 11, 2, 1),  #56 (line in Coconut source)
    ("0/0 [....]", exact, "", 10, 0, 0),  #57 (line in Coconut source)
    ("1/2 [==>.]", exact, "", 10, 1, 2),  #58 (line in Coconut source)
    ("2/1 [====]", exact, "", 10, 2, 1),  #59 (line in Coconut source)
    ("1/2 -  50% [===>...]", (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(exact, msg(" - ")), percentage), "", 20, 1, 2),  #60 (line in Coconut source)
    ("1/2! [==>.]", (_coconut_op_U3c_U3e)(exact, "!"), "", 11, 1, 2)])  #61 (line in Coconut source)
def test_rendering(expected, prefix, postfix, width, done, todo):  #63 (line in Coconut source)
    style = Style(  #64 (line in Coconut source)
        stylePrefix=prefix, stylePostfix=postfix, styleWidth=ConstantWidth(width))  #65 (line in Coconut source)
    assert renderProgressBar(style, Progress(done, todo), after(0)) == expected  #67 (line in Coconut source)



@_coconut_tco  #70 (line in Coconut source)
def shown(label, done, todo, seconds=0):  #70 (line in Coconut source)
    return _coconut_tail_call_of(label.runLabel)(  #70 (line in Coconut source)
        Progress(done, todo), after(seconds))  #71 (line in Coconut source)



def test_labels():  #75 (line in Coconut source)
    assert shown(percentage, 10, 0) == "100%"  #76 (line in Coconut source)
    assert shown(exact, 10, 0) == "10/0"  #77 (line in Coconut source)
    assert shown(exact, 5, 100) == "  5/100"  #78 (line in Coconut source)
    assert [renderDuration(secondsToNominalDiffTime(n)) for n in [42, 342, 29142, 446399]] == [  #79 (line in Coconut source)
        "42", "05:42", "08:05:42", "123:59:59"]  #80 (line in Coconut source)
    assert shown(elapsedTime(renderDuration), 0, 1, 61) == "01:01"  #82 (line in Coconut source)



def test_estimates():  #85 (line in Coconut source)
    remaining = remainingTime(renderDuration, "Estimating")  #86 (line in Coconut source)
    cases = [  #87 (line in Coconut source)
        (0, 100, 0, "Estimating"),  #88 (line in Coconut source)
        (0, 100, 10, "Estimating"),  #89 (line in Coconut source)
        (50, 100, 0, "Estimating"),  #90 (line in Coconut source)
        (50, 100, 10, "10"), (0, 0, 0, "Estimating"), (0, 0, 10, "Estimating"),  #91 (line in Coconut source)
        (50, 0, 0, "Estimating"), (50, 0, 10, "00"), (25, 100, 10, "30")]  #92 (line in Coconut source)
    assert [shown(remaining, *case[:3]) for case in cases] == [case[3] for case in cases]  #94 (line in Coconut source)
    assert shown(totalTime(renderDuration, "?"), 25, 100, 10) == "40"  #95 (line in Coconut source)
    assert shown(totalTime(renderDuration, "?"), 25, 100) == "?"  #96 (line in Coconut source)



def test_colors():  #99 (line in Coconut source)
    style = Style(  #100 (line in Coconut source)
        stylePostfix="",  #101 (line in Coconut source)
        styleWidth=ConstantWidth(6),  #102 (line in Coconut source)
        styleEscapeDone=lambda progress: f"<{progress.progressCustom}>",  #103 (line in Coconut source)
        styleEscapeClose=lambda _: "</>")  #104 (line in Coconut source)
    assert (  #106 (line in Coconut source)
        renderProgressBar(style, Progress(1, 2, "green"), after(0)) == "[<green>==>.</>]")  #107 (line in Coconut source)



def test_drawing():  #111 (line in Coconut source)
    out = io.StringIO()  #112 (line in Coconut source)

    @do  #114 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #115 (line in Coconut source)
    async def drawn() -> IO[Unit]:  #115 (line in Coconut source)
        bar = await hNewProgressBar(  #116 (line in Coconut source)
            out, Style(stylePostfix=exact), 0.001, Progress(0, 3))  #117 (line in Coconut source)
        await incProgress(bar, 1)  # (too soon to be drawn)  #119 (line in Coconut source)
        await incProgress(bar, 1)  #120 (line in Coconut source)
        return updateProgress(bar, ((lambda _coconut_obj: _coconut_obj._replace(progressDone=3)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", progressDone=3)))  #121 (line in Coconut source)


    unIO(drawn())  #123 (line in Coconut source)
    first, last = out.getvalue().split("\r")  #124 (line in Coconut source)
    # (it isn't a terminal, so the bar is 50 wide)
    assert first == "[" + "." * 44 + "] 0/3"  #126 (line in Coconut source)
    assert last == "[" + "=" * 44 + "] 3/3\n"  #127 (line in Coconut source)



def test_clearing_and_threads():  #130 (line in Coconut source)
    out = io.StringIO()  #131 (line in Coconut source)

    @do  #133 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #134 (line in Coconut source)
    async def drawn() -> IO[Unit]:  #134 (line in Coconut source)
        bar = await hNewProgressBar(  #135 (line in Coconut source)
            out, defStyle._replace(styleOnComplete=Clear()), 1000000, Progress(0, 100))  #136 (line in Coconut source)
        return mapConcurrently_((lambda _: incProgress(bar, 10)), range(10))  #138 (line in Coconut source)


    unIO(drawn())  #140 (line in Coconut source)
    assert out.getvalue().endswith("100%\r\x1b[K")  #141 (line in Coconut source)
    assert NominalDiffTime(0) == 0  #142 (line in Coconut source)
