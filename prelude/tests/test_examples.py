#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3740428

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
import os  #4 (line in Coconut source)
import re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
from itertools import islice  #7 (line in Coconut source)
from itertools import repeat  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import IO  #11 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import bind  #11 (line in Coconut source)
from prelude import either  #11 (line in Coconut source)
from prelude import error  #11 (line in Coconut source)
from prelude import mapM  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import pure  #11 (line in Coconut source)
from prelude import seqM  #11 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #12 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #12 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.Codec.Midi import importFile  #15 (line in Coconut source)
from prelude.Codec.Midi import Midi  #15 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #15 (line in Coconut source)
from prelude.Codec.Picture import decodeGifImages  #16 (line in Coconut source)
from prelude.Codec.Picture import LoopingForever  #16 (line in Coconut source)
from prelude.Codec.Picture import pixels  #16 (line in Coconut source)
from prelude.Codec.Picture import writeGifAnimation  #16 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #17 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #18 (line in Coconut source)
from prelude.examples import bank  #19 (line in Coconut source)
from prelude.examples import board  #19 (line in Coconut source)
from prelude.examples import bouncing  #19 (line in Coconut source)
from prelude.examples import canon  #19 (line in Coconut source)
from prelude.examples import chat  #19 (line in Coconut source)
from prelude.examples import checks  #19 (line in Coconut source)
from prelude.examples import drawing  #19 (line in Coconut source)
from prelude.examples import jobs  #19 (line in Coconut source)
from prelude.examples import language  #19 (line in Coconut source)
from prelude.examples import library  #19 (line in Coconut source)
from prelude.examples import links  #19 (line in Coconut source)
from prelude.examples import site  #19 (line in Coconut source)
from prelude.examples import todo  #19 (line in Coconut source)
from prelude.examples import weather  #19 (line in Coconut source)
from prelude.Euterpea import renderSF  #35 (line in Coconut source)
from prelude.examples.report import main as report_main  #36 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #37 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #38 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #39 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #40 (line in Coconut source)
from prelude.FRP.Yampa import embed  #40 (line in Coconut source)
from prelude.System.Environment import withArgs  #41 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #42 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #43 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #43 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #43 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #43 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #43 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #44 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #45 (line in Coconut source)
from prelude.tests.brick_helpers import press  #46 (line in Coconut source)
from prelude.tests.helpers import raised  #47 (line in Coconut source)
from prelude.tests.shake_helpers import build  #48 (line in Coconut source)
from prelude.tests.shake_helpers import read  #48 (line in Coconut source)
from prelude.tests.shake_helpers import write  #48 (line in Coconut source)


def test_language() -> None:  #51 (line in Coconut source)
    programs = [  #52 (line in Coconut source)
        "1 + 2 * 3",  #53 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #54 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #55 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #56 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #57 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #59 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #60 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #61 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #62 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #51 (line in Coconut source)


def test_language_lines(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:  #67 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #68 (line in Coconut source)
    unIO(language.interactive)  #69 (line in Coconut source)
    assert capsys.readouterr().out == (  #70 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #71 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #73 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #67 (line in Coconut source)


def test_jobs() -> None:  #77 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all(  #78 (line in Coconut source)
        [jobs.Job("a", 1), jobs.Job("b", 60000), jobs.Job("c", 1, fails=True), jobs.Job("d", 2)], limit=1000))  #79 (line in Coconut source)
    assert reports == ["a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #81 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #82 (line in Coconut source)
    assert finished == 2, _coconut_assert_msg('finished == 2', 'finished', finished)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #77 (line in Coconut source)


def test_bank() -> None:  #86 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #86 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #90 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #91 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #92 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #93 (line in Coconut source)
    page = capsys.readouterr().out  #94 (line in Coconut source)
    assert "<title>Q1</title>" in page and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page  #95 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #96 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text()  #97 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #98 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit)  #99 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #90 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #103 (line in Coconut source)
    days = tmp_path / "weather.csv"  #104 (line in Coconut source)
    days.write_text("day,low,high,rain\n" + "".join((f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29))))  #105 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #106 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #107 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text())  #108 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {*texts}  #109 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #110 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #111 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit)  #112 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #103 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #116 (line in Coconut source)
    path = tmp_path / "canon.mid"  #117 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #118 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #119 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #120 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut_sentinel  #120 (line in Coconut source)
        tracks = _coconut_sentinel  #120 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #120 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #120 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #120 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi):  #120 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #120 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #120 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #120 (line in Coconut source)
    if _coconut_case_match_check_0:  #120 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #120 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
        notes = [[(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)] for track in tracks]  #121 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #122 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #123 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
        other = _coconut_case_match_to_0  #125 (line in Coconut source)
        assert False, other  #126 (line in Coconut source)
# as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #128 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #129 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #130 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #116 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #134 (line in Coconut source)
    flag = tmp_path / "flag"  #135 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #136 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #137 (line in Coconut source)
    unIO(run)  #138 (line in Coconut source)
    first = capsys.readouterr()  #139 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #140 (line in Coconut source)
# once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #142 (line in Coconut source)
    flag.touch()  #143 (line in Coconut source)
    unIO(run)  #144 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #134 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #148 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #149 (line in Coconut source)
        nothing if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body else Just("no link"))))),  #150 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])),  #152 (line in Coconut source)
    (W.get("/2"), W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")),  #153 (line in Coconut source)
    (W.get("/links"), W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #154 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #156 (line in Coconut source)
        W.ResponseMatcher(201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #157 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400),  #159 (line in Coconut source)
    (W.postHtmlForm("/", [("url", "http://b"),]), W.ResponseMatcher(302, [("Location", "/"),]))])  #160 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #162 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get("/1"))  #163 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #164 (line in Coconut source)
    assert unIO(withConnection(":memory:", lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked)))) == ()  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #148 (line in Coconut source)


def test_todo() -> None:  #168 (line in Coconut source)
    commands = [  #169 (line in Coconut source)
        ["add", "Write a server"],  #170 (line in Coconut source)
        ["add", "Write a client"],  #171 (line in Coconut source)
        ["done", "1"],  #172 (line in Coconut source)
        ["list",],  #173 (line in Coconut source)
        ["list", "all"],  #174 (line in Coconut source)
        ["done", "7"],  #175 (line in Coconut source)
        ["what",]]  #176 (line in Coconut source)
    answers = unIO(withApplication(  #178 (line in Coconut source)
        todo.newStore.__fmap__(todo.app), lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #179 (line in Coconut source)
    assert answers[:5] == [  #181 (line in Coconut source)
        "1. [ ] Write a server", "2. [ ] Write a client", "Done", "2. [ ] Write a client",  #182 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #183 (line in Coconut source)
    assert "404" in answers[5], _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #185 (line in Coconut source)
    assert answers[6].startswith("Usage")  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #168 (line in Coconut source)


@do  #189 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #190 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #191 (line in Coconut source)

    @do  #193 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #194 (line in Coconut source)
        await sendTextData(a, "ann")  #195 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #196 (line in Coconut source)

        @do  #198 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #199 (line in Coconut source)
            await sendTextData(b, "ann")  #200 (line in Coconut source)
            taken = await receive(b)  #201 (line in Coconut source)
            await sendTextData(b, "bob")  #202 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #203 (line in Coconut source)
            joined = await receive(a)  #204 (line in Coconut source)
            await sendTextData(a, "hi")  #205 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #206 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bob, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #198 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #208 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #209 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ann, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #193 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #211 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chatting)  #189 (line in Coconut source)


def test_chat() -> None:  #214 (line in Coconut source)
    port, sock = unIO(openFreePort())  #215 (line in Coconut source)
    sock.close()  #216 (line in Coconut source)
    room = unIO(chat.newRoom)  #217 (line in Coconut source)
    said = unIO(  #218 (line in Coconut source)
        withAsync(runServer("127.0.0.1", port, _coconut_partial(chat.app, room)), lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #219 (line in Coconut source)
    assert said == [  #221 (line in Coconut source)
        "Here: ann",  #222 (line in Coconut source)
        "ann joined",  #223 (line in Coconut source)
        "There's already a ann here",  #224 (line in Coconut source)
        "Here: ann, bob",  #225 (line in Coconut source)
        "bob joined",  #226 (line in Coconut source)
        "bob joined",  #227 (line in Coconut source)
        "ann: hi",  #228 (line in Coconut source)
        "ann: hi", "bob left"]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #214 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #233 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #234 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #235 (line in Coconut source)
    write("style.css", "body { margin: 2em; }")  #236 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #237 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #238 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #240 (line in Coconut source)
        """Which pages it wrote."""  #241 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #242 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #243 (line in Coconut source)
        return {name for name in _public() if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #244 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #240 (line in Coconut source)


    @_coconut_tco  #246 (line in Coconut source)
    def _public() -> T.List[str]:  #246 (line in Coconut source)
        if os.path.exists("public"):  #246 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #246 (line in Coconut source)
        return []  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #246 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #248 (line in Coconut source)
    assert read("public/one.html") == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n"  #249 (line in Coconut source)
    assert read("public/index.html") == (  #250 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #251 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #252 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #254 (line in Coconut source)
    first = built()  #255 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #256 (line in Coconut source)
    second = built()  #257 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #258 (line in Coconut source)
    third = built()  #259 (line in Coconut source)
    write("pages/three.md", "# Third")  #260 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #261 (line in Coconut source)
        {"one.html"},  #262 (line in Coconut source)
        {"one.html", "index.html"},  #263 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #264 (line in Coconut source)
        {"three.html", "index.html"},  #265 (line in Coconut source)
        set()]  #266 (line in Coconut source)
    build(site.rules(), "clean")  #268 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #233 (line in Coconut source)


def test_board() -> None:  #272 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #273 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #274 (line in Coconut source)
    end = press(app, start, KDown(), ">", ">", "a", *"rest", KEnter(), "\t", "a", *"no", KEsc(), "?", "d", "q")  #275 (line in Coconut source)
    assert board.tasksOf(end) == {"To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #276 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #277 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #272 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #281 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #282 (line in Coconut source)
    main = withArgs([str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #283 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #284 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #281 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #288 (line in Coconut source)
    database = str(tmp_path / "library.db")  #289 (line in Coconut source)

    @_coconut_tco  #291 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #291 (line in Coconut source)
        """What a command writes, or its error."""  #292 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #293 (line in Coconut source)
        out, err = capsys.readouterr()  #294 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #295 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #291 (line in Coconut source)


    assert [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")] == [[], []]  #297 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #298 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #299 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #300 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #301 (line in Coconut source)
    listed = said("books")  #302 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #303 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #304 (line in Coconut source)
    assert said("late") == []  #305 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [[], ["Emma isn't lent to anyone",]]  #306 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #307 (line in Coconut source)
    long_ago = unIO(runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #308 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #288 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #312 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #313 (line in Coconut source)
    assert len(pictures) == 10 and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)}  #314 (line in Coconut source)
# each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #316 (line in Coconut source)
    path = tmp_path / "balls.gif"  #317 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #318 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #319 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #319 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #319 (line in Coconut source)
        problem = _coconut_sentinel  #319 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #319 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #319 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #319 (line in Coconut source)
            _coconut_case_match_check_1 = True  #319 (line in Coconut source)
    if _coconut_case_match_check_1:  #319 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #319 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #319 (line in Coconut source)
        pytest.fail(problem)  #320 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #321 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut_sentinel  #321 (line in Coconut source)
            writes = _coconut_sentinel  #321 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #321 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #321 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #321 (line in Coconut source)
                _coconut_case_match_check_1 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_1:  #321 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #321 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #321 (line in Coconut source)
            unIO(writes)  #322 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #318 (line in Coconut source)
        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #318 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #318 (line in Coconut source)
                _coconut.match_already_handled()  #318 (line in Coconut source)
            else:  #318 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #318 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #318 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #323 (line in Coconut source)
# a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #325 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #312 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #329 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def drawn(name: str) -> str:  #330 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #331 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #332 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)()  #333 (line in Coconut source)

# 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #330 (line in Coconut source)


    tree = drawn("tree")  #336 (line in Coconut source)
    assert tree.count("<text") == 11 and tree.count("<path") == 11 + 10 * 3 and ">5 2 8 1 9 3<" in tree  #337 (line in Coconut source)
# 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #339 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #329 (line in Coconut source)
