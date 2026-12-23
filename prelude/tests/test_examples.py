#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x66157687

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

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
from prelude.examples import pendulum  #19 (line in Coconut source)
from prelude.examples import site  #19 (line in Coconut source)
from prelude.examples import todo  #19 (line in Coconut source)
from prelude.examples import weather  #19 (line in Coconut source)
from prelude.Euterpea import renderSF  #36 (line in Coconut source)
from prelude.examples.report import main as report_main  #37 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #38 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #39 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #40 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #41 (line in Coconut source)
from prelude.FRP.Yampa import embed  #41 (line in Coconut source)
from prelude.System.Environment import withArgs  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #43 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #43 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #44 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #44 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #44 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #44 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #44 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #45 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #46 (line in Coconut source)
from prelude.tests.brick_helpers import press  #47 (line in Coconut source)
from prelude.tests.helpers import raised  #48 (line in Coconut source)
from prelude.tests.shake_helpers import build  #49 (line in Coconut source)
from prelude.tests.shake_helpers import read  #49 (line in Coconut source)
from prelude.tests.shake_helpers import write  #49 (line in Coconut source)


def test_language() -> None:  #52 (line in Coconut source)
    programs = [  #53 (line in Coconut source)
        "1 + 2 * 3",  #54 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #55 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #56 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #57 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #58 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #60 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #61 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #62 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #63 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #52 (line in Coconut source)


def test_language_lines(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:  #68 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #69 (line in Coconut source)
    unIO(language.interactive)  #70 (line in Coconut source)
    assert capsys.readouterr().out == (  #71 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #72 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #74 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #68 (line in Coconut source)


def test_jobs() -> None:  #78 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all(  #79 (line in Coconut source)
        [jobs.Job("a", 1), jobs.Job("b", 60000), jobs.Job("c", 1, fails=True), jobs.Job("d", 2)], limit=1000))  #80 (line in Coconut source)
    assert reports == ["a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #82 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #83 (line in Coconut source)
    assert finished == 2, _coconut_assert_msg('finished == 2', 'finished', finished)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #78 (line in Coconut source)


def test_bank() -> None:  #87 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #87 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #91 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #92 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #93 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #94 (line in Coconut source)
    page = capsys.readouterr().out  #95 (line in Coconut source)
    assert "<title>Q1</title>" in page and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page  #96 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #97 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text()  #98 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #99 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit)  #100 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #91 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #104 (line in Coconut source)
    days = tmp_path / "weather.csv"  #105 (line in Coconut source)
    days.write_text("day,low,high,rain\n" + "".join((f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29))))  #106 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #107 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #108 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text())  #109 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {*texts}  #110 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #111 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #112 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit)  #113 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #104 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #117 (line in Coconut source)
    path = tmp_path / "canon.mid"  #118 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #119 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #120 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #121 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut_sentinel  #121 (line in Coconut source)
        tracks = _coconut_sentinel  #121 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #121 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #121 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #121 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi):  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #121 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #121 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #121 (line in Coconut source)
    if _coconut_case_match_check_0:  #121 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
        notes = [[(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)] for track in tracks]  #122 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #123 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #124 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
        other = _coconut_case_match_to_0  #126 (line in Coconut source)
        assert False, other  #127 (line in Coconut source)
# as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #129 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #130 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #131 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #117 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #135 (line in Coconut source)
    unIO(withArgs(["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #136 (line in Coconut source)
    said = re.fullmatch(r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #137 (line in Coconut source)
    assert said is not None, _coconut_assert_msg('said is not None', 'said', said)  #138 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #139 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))), SystemExit)  #140 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #135 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #144 (line in Coconut source)
    flag = tmp_path / "flag"  #145 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #146 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #147 (line in Coconut source)
    unIO(run)  #148 (line in Coconut source)
    first = capsys.readouterr()  #149 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #150 (line in Coconut source)
# once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #152 (line in Coconut source)
    flag.touch()  #153 (line in Coconut source)
    unIO(run)  #154 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #144 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #158 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #159 (line in Coconut source)
        nothing if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body else Just("no link"))))),  #160 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])),  #162 (line in Coconut source)
    (W.get("/2"), W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")),  #163 (line in Coconut source)
    (W.get("/links"), W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #164 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #166 (line in Coconut source)
        W.ResponseMatcher(201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #167 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400),  #169 (line in Coconut source)
    (W.postHtmlForm("/", [("url", "http://b"),]), W.ResponseMatcher(302, [("Location", "/"),]))])  #170 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #172 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get("/1"))  #173 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #174 (line in Coconut source)
    assert unIO(withConnection(":memory:", lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked)))) == ()  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #158 (line in Coconut source)


def test_todo() -> None:  #178 (line in Coconut source)
    commands = [  #179 (line in Coconut source)
        ["add", "Write a server"],  #180 (line in Coconut source)
        ["add", "Write a client"],  #181 (line in Coconut source)
        ["done", "1"],  #182 (line in Coconut source)
        ["list",],  #183 (line in Coconut source)
        ["list", "all"],  #184 (line in Coconut source)
        ["done", "7"],  #185 (line in Coconut source)
        ["what",]]  #186 (line in Coconut source)
    answers = unIO(withApplication(  #188 (line in Coconut source)
        todo.newStore.__fmap__(todo.app), lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #189 (line in Coconut source)
    assert answers[:5] == [  #191 (line in Coconut source)
        "1. [ ] Write a server", "2. [ ] Write a client", "Done", "2. [ ] Write a client",  #192 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #193 (line in Coconut source)
    assert "404" in answers[5], _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #195 (line in Coconut source)
    assert answers[6].startswith("Usage")  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #178 (line in Coconut source)


@do  #199 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #200 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #201 (line in Coconut source)

    @do  #203 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #204 (line in Coconut source)
        await sendTextData(a, "ann")  #205 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #206 (line in Coconut source)

        @do  #208 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #209 (line in Coconut source)
            await sendTextData(b, "ann")  #210 (line in Coconut source)
            taken = await receive(b)  #211 (line in Coconut source)
            await sendTextData(b, "bob")  #212 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #213 (line in Coconut source)
            joined = await receive(a)  #214 (line in Coconut source)
            await sendTextData(a, "hi")  #215 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #216 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bob, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #208 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #218 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #219 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ann, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #203 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #221 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chatting)  #199 (line in Coconut source)


def test_chat() -> None:  #224 (line in Coconut source)
    port, sock = unIO(openFreePort())  #225 (line in Coconut source)
    sock.close()  #226 (line in Coconut source)
    room = unIO(chat.newRoom)  #227 (line in Coconut source)
    said = unIO(  #228 (line in Coconut source)
        withAsync(runServer("127.0.0.1", port, _coconut_partial(chat.app, room)), lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #229 (line in Coconut source)
    assert said == [  #231 (line in Coconut source)
        "Here: ann",  #232 (line in Coconut source)
        "ann joined",  #233 (line in Coconut source)
        "There's already a ann here",  #234 (line in Coconut source)
        "Here: ann, bob",  #235 (line in Coconut source)
        "bob joined",  #236 (line in Coconut source)
        "bob joined",  #237 (line in Coconut source)
        "ann: hi",  #238 (line in Coconut source)
        "ann: hi", "bob left"]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #224 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #243 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #244 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #245 (line in Coconut source)
    write("style.css", "body { margin: 2em; }")  #246 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #247 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #248 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #250 (line in Coconut source)
        """Which pages it wrote."""  #251 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #252 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #253 (line in Coconut source)
        return {name for name in _public() if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #254 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #250 (line in Coconut source)


    @_coconut_tco  #256 (line in Coconut source)
    def _public() -> T.List[str]:  #256 (line in Coconut source)
        if os.path.exists("public"):  #256 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #256 (line in Coconut source)
        return []  #256 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #256 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #258 (line in Coconut source)
    assert read("public/one.html") == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n"  #259 (line in Coconut source)
    assert read("public/index.html") == (  #260 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #261 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #262 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #264 (line in Coconut source)
    first = built()  #265 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #266 (line in Coconut source)
    second = built()  #267 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #268 (line in Coconut source)
    third = built()  #269 (line in Coconut source)
    write("pages/three.md", "# Third")  #270 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #271 (line in Coconut source)
        {"one.html"},  #272 (line in Coconut source)
        {"one.html", "index.html"},  #273 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #274 (line in Coconut source)
        {"three.html", "index.html"},  #275 (line in Coconut source)
        set()]  #276 (line in Coconut source)
    build(site.rules(), "clean")  #278 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #243 (line in Coconut source)


def test_board() -> None:  #282 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #283 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #284 (line in Coconut source)
    end = press(app, start, KDown(), ">", ">", "a", *"rest", KEnter(), "\t", "a", *"no", KEsc(), "?", "d", "q")  #285 (line in Coconut source)
    assert board.tasksOf(end) == {"To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #286 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #287 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #282 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #291 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #292 (line in Coconut source)
    main = withArgs([str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #293 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #294 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #291 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #298 (line in Coconut source)
    database = str(tmp_path / "library.db")  #299 (line in Coconut source)

    @_coconut_tco  #301 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #301 (line in Coconut source)
        """What a command writes, or its error."""  #302 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #303 (line in Coconut source)
        out, err = capsys.readouterr()  #304 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #305 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #301 (line in Coconut source)


    assert [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")] == [[], []]  #307 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #308 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #309 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #310 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #311 (line in Coconut source)
    listed = said("books")  #312 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #313 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #314 (line in Coconut source)
    assert said("late") == []  #315 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [[], ["Emma isn't lent to anyone",]]  #316 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #317 (line in Coconut source)
    long_ago = unIO(runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #318 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #298 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #322 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #323 (line in Coconut source)
    assert len(pictures) == 10 and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)}  #324 (line in Coconut source)
# each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #326 (line in Coconut source)
    path = tmp_path / "balls.gif"  #327 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #328 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #329 (line in Coconut source)
    if TYPE_CHECKING:  #329 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #329 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #329 (line in Coconut source)
        problem = _coconut_sentinel  #329 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #329 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #329 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #329 (line in Coconut source)
            _coconut_case_match_check_1 = True  #329 (line in Coconut source)
    if _coconut_case_match_check_1:  #329 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #329 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #329 (line in Coconut source)
        pytest.fail(problem)  #330 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #331 (line in Coconut source)
        if TYPE_CHECKING:  #331 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #331 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut_sentinel  #331 (line in Coconut source)
            writes = _coconut_sentinel  #331 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #331 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #331 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #331 (line in Coconut source)
                _coconut_case_match_check_1 = True  #331 (line in Coconut source)
        if _coconut_case_match_check_1:  #331 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #331 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #331 (line in Coconut source)
            unIO(writes)  #332 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #328 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #328 (line in Coconut source)
                _coconut.match_already_handled()  #328 (line in Coconut source)
            else:  #328 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #328 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #328 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #333 (line in Coconut source)
# a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #335 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #322 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #339 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def drawn(name: str) -> str:  #340 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #341 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #342 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)()  #343 (line in Coconut source)

# 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #340 (line in Coconut source)


    tree = drawn("tree")  #346 (line in Coconut source)
    assert tree.count("<text") == 11 and tree.count("<path") == 11 + 10 * 3 and ">5 2 8 1 9 3<" in tree  #347 (line in Coconut source)
# 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #339 (line in Coconut source)
