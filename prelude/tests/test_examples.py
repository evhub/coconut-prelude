#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5540a120

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Control.Concurrent import threadDelay  #22 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #23 (line in Coconut source)
from prelude.examples import bank  #24 (line in Coconut source)
from prelude.examples import blog  #24 (line in Coconut source)
from prelude.examples import board  #24 (line in Coconut source)
from prelude.examples import bouncing  #24 (line in Coconut source)
from prelude.examples import canon  #24 (line in Coconut source)
from prelude.examples import chat  #24 (line in Coconut source)
from prelude.examples import checks  #24 (line in Coconut source)
from prelude.examples import drawing  #24 (line in Coconut source)
from prelude.examples import fleet  #24 (line in Coconut source)
from prelude.examples import jobs  #24 (line in Coconut source)
from prelude.examples import language  #24 (line in Coconut source)
from prelude.examples import library  #24 (line in Coconut source)
from prelude.examples import links  #24 (line in Coconut source)
from prelude.examples import pendulum  #24 (line in Coconut source)
from prelude.examples import site  #24 (line in Coconut source)
from prelude.examples import tasks  #24 (line in Coconut source)
from prelude.examples import todo  #24 (line in Coconut source)
from prelude.examples import weather  #24 (line in Coconut source)
from prelude.Euterpea import renderSF  #44 (line in Coconut source)
from prelude.examples.report import main as report_main  #45 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #46 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #47 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #48 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #49 (line in Coconut source)
from prelude.FRP.Yampa import embed  #49 (line in Coconut source)
from prelude.System.Environment import withArgs  #50 (line in Coconut source)
from prelude.Data.Aeson import encode  #51 (line in Coconut source)
from prelude.Network.HTTP.Simple import httpBS  #52 (line in Coconut source)
from prelude.Network.HTTP.Simple import parseRequest_  #52 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #53 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #53 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #57 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #57 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #57 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #57 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #57 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #64 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #65 (line in Coconut source)
from prelude.tests.brick_helpers import press  #66 (line in Coconut source)
from prelude.tests.helpers import raised  #67 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #68 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #68 (line in Coconut source)
from prelude.tests.shake_helpers import build  #69 (line in Coconut source)
from prelude.tests.shake_helpers import read  #69 (line in Coconut source)
from prelude.tests.shake_helpers import write  #69 (line in Coconut source)


def test_language() -> None:  #72 (line in Coconut source)
    programs = [  #73 (line in Coconut source)
        "1 + 2 * 3",  #74 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #75 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #76 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #77 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #78 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #80 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #81 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #82 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #83 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #72 (line in Coconut source)


def test_language_lines(  #88 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #89 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #90 (line in Coconut source)
    ) -> None:  #91 (line in Coconut source)
    monkeypatch.setattr(  #92 (line in Coconut source)
        "sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #93 (line in Coconut source)
    unIO(language.interactive)  #95 (line in Coconut source)
    assert capsys.readouterr().out == (  #96 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #97 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #99 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #88 (line in Coconut source)


def test_jobs() -> None:  #103 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all([  #104 (line in Coconut source)
            jobs.Job("a", 1),  #106 (line in Coconut source)
            jobs.Job("b", 60000),  #107 (line in Coconut source)
            jobs.Job("c", 1, fails=True),  #108 (line in Coconut source)
            jobs.Job("d", 2)],  #109 (line in Coconut source)
        limit=1000))  #111 (line in Coconut source)
    assert reports == [  #113 (line in Coconut source)
        "a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #114 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #116 (line in Coconut source)
    assert finished == 2, _coconut_assert_msg('finished == 2', 'finished', finished)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #103 (line in Coconut source)


def test_bank() -> None:  #120 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #120 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #124 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #125 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #126 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #127 (line in Coconut source)
    page = capsys.readouterr().out  #128 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        "<title>Q1</title>" in page  #130 (line in Coconut source)
        and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page)  #131 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #133 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text()  #134 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #135 (line in Coconut source)
    assert (  #136 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit))  #137 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #124 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #142 (line in Coconut source)
    days = tmp_path / "weather.csv"  #143 (line in Coconut source)
    days.write_text(  #144 (line in Coconut source)
        "day,low,high,rain\n"  #145 (line in Coconut source)
        + "".join((f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29))))  #146 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #148 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #149 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text())  #150 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {  #151 (line in Coconut source)
        *texts}  #152 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #154 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #155 (line in Coconut source)
    assert (  #156 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit))  #157 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #142 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #162 (line in Coconut source)
    path = tmp_path / "canon.mid"  #163 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #164 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #165 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #166 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut_sentinel  #166 (line in Coconut source)
        tracks = _coconut_sentinel  #166 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #166 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #166 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi):  #166 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #166 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #166 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_0:  #166 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #166 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
        notes = [  #167 (line in Coconut source)
            [(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)]  #168 (line in Coconut source)
            for track in tracks]  #169 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #171 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #172 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #174 (line in Coconut source)
        other = _coconut_case_match_to_0  #174 (line in Coconut source)
        assert False, other  #175 (line in Coconut source)
# as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #177 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #178 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #179 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #162 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #183 (line in Coconut source)
    unIO(  #184 (line in Coconut source)
        withArgs(  #185 (line in Coconut source)
            ["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #186 (line in Coconut source)
    said = re.fullmatch(  #189 (line in Coconut source)
        r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #190 (line in Coconut source)
    assert said is not None, _coconut_assert_msg('said is not None', 'said', said)  #192 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #193 (line in Coconut source)
    assert (  #194 (line in Coconut source)
        (isinstance)(  #196 (line in Coconut source)
        raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))),  #195 (line in Coconut source)
        SystemExit))  #196 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #183 (line in Coconut source)


FLEET = """
let Image = < Built : { directory : Text } | Tagged : { name : Text, tag : Text } >

in  \\(env : < Production | Staging >) ->
      [ { name = "db"
        , image = Image.Tagged { name = "postgres", tag = "17" }
        , replicas = 1
        , port = None Natural
        , variables = [] : List { mapKey : Text, mapValue : Text }
        , needs = [] : List Text
        }
      , { name = "web"
        , image = Image.Built { directory = "./web" }
        , replicas = merge { Production = 3, Staging = 1 } env
        , port = Some 80
        , variables = toMap { MODE = showConstructor env }
        , needs = [ "db" ]
        }
      ]
"""  #220 (line in Coconut source)


def test_fleet(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #223 (line in Coconut source)
    path = tmp_path / "fleet.dhall"  #224 (line in Coconut source)
    path.write_text(FLEET)  #225 (line in Coconut source)
    unIO(fleet.main(["Production", str(path)]))  #226 (line in Coconut source)
    assert capsys.readouterr().out == """
services:
  db:
    image: postgres:17
    deploy:
      replicas: 1
  web:
    build: ./web
    deploy:
      replicas: 3
    expose:
    - 80
    environment:
      MODE: Production
    depends_on:
    - db
""".lstrip()  #243 (line in Coconut source)
    path.write_text(FLEET.replace('[ "db" ]', '[ "cache" ]'))  #244 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #245 (line in Coconut source)
    assert capsys.readouterr().err == "web needs cache, which isn't there\n"  #246 (line in Coconut source)
    path.write_text(FLEET.replace("replicas = 1\n", 'replicas = "1"\n'))  #247 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #248 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        "List elements should all have the same type\n\n{ replicas : - Text"  #250 (line in Coconut source)
        in capsys.readouterr().err)  #251 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Testing", str(path)]))), SystemExit)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fleet)  #223 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #256 (line in Coconut source)
    flag = tmp_path / "flag"  #257 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #258 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #259 (line in Coconut source)
    unIO(run)  #260 (line in Coconut source)
    first = capsys.readouterr()  #261 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #262 (line in Coconut source)
# once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #264 (line in Coconut source)
    flag.touch()  #265 (line in Coconut source)
    unIO(run)  #266 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #256 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #270 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #271 (line in Coconut source)
        nothing  #272 (line in Coconut source)
        if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body  #273 (line in Coconut source)
        else Just("no link"))))),  #274 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])), (  #276 (line in Coconut source)
        W.get("/2"),  #278 (line in Coconut source)
        W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")), (  #279 (line in Coconut source)
        W.get("/links"),  #282 (line in Coconut source)
        W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #283 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #286 (line in Coconut source)
        W.ResponseMatcher(  #287 (line in Coconut source)
            201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #288 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400), (  #291 (line in Coconut source)
        W.postHtmlForm("/", [("url", "http://b"),]),  #293 (line in Coconut source)
        W.ResponseMatcher(302, [("Location", "/"),]))])  #294 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #297 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get(  #298 (line in Coconut source)
        "/1"))  #299 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #301 (line in Coconut source)
    assert (  #302 (line in Coconut source)
        unIO(  #303 (line in Coconut source)
            withConnection(  #304 (line in Coconut source)
                ":memory:",  #305 (line in Coconut source)
                lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked))))  #306 (line in Coconut source)
        == ())  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #270 (line in Coconut source)


def test_todo() -> None:  #313 (line in Coconut source)
    commands = [  #314 (line in Coconut source)
        ["add", "Write a server"],  #315 (line in Coconut source)
        ["add", "Write a client"],  #316 (line in Coconut source)
        ["done", "1"],  #317 (line in Coconut source)
        ["list",],  #318 (line in Coconut source)
        ["list", "all"],  #319 (line in Coconut source)
        ["done", "7"],  #320 (line in Coconut source)
        ["what",]]  #321 (line in Coconut source)
    answers = unIO(withApplication(  #323 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #324 (line in Coconut source)
        lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #325 (line in Coconut source)
    assert answers[:5] == [  #327 (line in Coconut source)
        "1. [ ] Write a server",  #328 (line in Coconut source)
        "2. [ ] Write a client",  #329 (line in Coconut source)
        "Done",  #330 (line in Coconut source)
        "2. [ ] Write a client",  #331 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #332 (line in Coconut source)
    assert "404" in answers[5], _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #334 (line in Coconut source)
    assert answers[6].startswith("Usage")  #335 (line in Coconut source)
    assert list(todo.document.paths) == ["/items", "/items/{id}"]  #336 (line in Coconut source)
    assert unIO(withApplication(  #337 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #338 (line in Coconut source)
        lambda port: httpBS(parseRequest_(f"http://localhost:{port}/openapi.json"))  #339 (line in Coconut source)
        )).responseBody == encode(todo.document)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #313 (line in Coconut source)


@do  #343 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #344 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #345 (line in Coconut source)

    @do  #347 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #348 (line in Coconut source)
        await sendTextData(a, "ann")  #349 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #350 (line in Coconut source)

        @do  #352 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #353 (line in Coconut source)
            await sendTextData(b, "ann")  #354 (line in Coconut source)
            taken = await receive(b)  #355 (line in Coconut source)
            await sendTextData(b, "bob")  #356 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #357 (line in Coconut source)
            joined = await receive(a)  #358 (line in Coconut source)
            await sendTextData(a, "hi")  #359 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #360 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bob, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #352 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #362 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #363 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ann, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #347 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #365 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chatting)  #343 (line in Coconut source)


def test_chat() -> None:  #368 (line in Coconut source)
    port, sock = unIO(openFreePort())  #369 (line in Coconut source)
    sock.close()  #370 (line in Coconut source)
    room = unIO(chat.newRoom)  #371 (line in Coconut source)
    said = unIO(  #372 (line in Coconut source)
        withAsync(  #373 (line in Coconut source)
            runServer("127.0.0.1", port, _coconut_partial(chat.app, room)),  #374 (line in Coconut source)
            lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #375 (line in Coconut source)
    assert said == [  #378 (line in Coconut source)
        "Here: ann",  #379 (line in Coconut source)
        "ann joined",  #380 (line in Coconut source)
        "There's already a ann here",  #381 (line in Coconut source)
        "Here: ann, bob",  #382 (line in Coconut source)
        "bob joined",  #383 (line in Coconut source)
        "bob joined",  #384 (line in Coconut source)
        "ann: hi",  #385 (line in Coconut source)
        "ann: hi", "bob left"]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #368 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #390 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #391 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #392 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #393 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #394 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #396 (line in Coconut source)
        """Which pages it wrote."""  #397 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #398 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #399 (line in Coconut source)
        return {  #400 (line in Coconut source)
            name  #401 (line in Coconut source)
            for name in _public()  #402 (line in Coconut source)
            if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #403 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #396 (line in Coconut source)


    @_coconut_tco  #406 (line in Coconut source)
    def _public() -> T.List[str]:  #406 (line in Coconut source)
        if os.path.exists("public"):  #407 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #407 (line in Coconut source)
        return []  #407 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #406 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #410 (line in Coconut source)
    assert (  #411 (line in Coconut source)
        read("public/one.html")  #412 (line in Coconut source)
        == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n")  #413 (line in Coconut source)
    assert read("public/index.html") == (  #415 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #416 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #417 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #419 (line in Coconut source)
    first = built()  #420 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #421 (line in Coconut source)
    second = built()  #422 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #423 (line in Coconut source)
    third = built()  #424 (line in Coconut source)
    write("pages/three.md", "# Third")  #425 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #426 (line in Coconut source)
        {"one.html"},  #427 (line in Coconut source)
        {"one.html", "index.html"},  #428 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #429 (line in Coconut source)
        {"three.html", "index.html"},  #430 (line in Coconut source)
        set()]  #431 (line in Coconut source)
    build(site.rules(), "clean")  #433 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #390 (line in Coconut source)


def test_board() -> None:  #437 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #438 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #439 (line in Coconut source)
    end = press(  #440 (line in Coconut source)
        app,  #441 (line in Coconut source)
        start,  #442 (line in Coconut source)
        KDown(),  #443 (line in Coconut source)
        ">",  #444 (line in Coconut source)
        ">",  #445 (line in Coconut source)
        "a",  #446 (line in Coconut source)
        *"rest",  #447 (line in Coconut source)
        KEnter(),  #448 (line in Coconut source)
        "\t",  #449 (line in Coconut source)
        "a",  #450 (line in Coconut source)
        *"no",  #451 (line in Coconut source)
        KEsc(),  #452 (line in Coconut source)
        "?",  #453 (line in Coconut source)
        "d",  #454 (line in Coconut source)
        "q")  #455 (line in Coconut source)
    assert board.tasksOf(end) == {  #457 (line in Coconut source)
        "To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #458 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #460 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #437 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #464 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #465 (line in Coconut source)
    main = withArgs(  #466 (line in Coconut source)
        [str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #467 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #469 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #464 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #473 (line in Coconut source)
    database = str(tmp_path / "library.db")  #474 (line in Coconut source)

    @_coconut_tco  #476 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #476 (line in Coconut source)
        """What a command writes, or its error."""  #477 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #478 (line in Coconut source)
        out, err = capsys.readouterr()  #479 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #480 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #476 (line in Coconut source)


    assert (  #482 (line in Coconut source)
        [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")]  #483 (line in Coconut source)
        == [[], []])  #484 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #486 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #487 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #488 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #489 (line in Coconut source)
    listed = said("books")  #490 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #491 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #492 (line in Coconut source)
    assert said("late") == []  #493 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [  #494 (line in Coconut source)
        [], ["Emma isn't lent to anyone",]]  #495 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #497 (line in Coconut source)
    long_ago = unIO(  #498 (line in Coconut source)
        runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #499 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #473 (line in Coconut source)


@pytest.mark.skipif(not can_run, reason="there's no PostgreSQL server")  #504 (line in Coconut source)
def test_tasks(capsys: pytest.CaptureFixture[str]) -> None:  #505 (line in Coconut source)
    with PostgresServer() as server:  #506 (line in Coconut source)
        @_coconut_tco  #507 (line in Coconut source)
        def said(*args: str) -> T.List[str]:  #507 (line in Coconut source)
            unIO(withArgs([server.connstr, *args], tasks.main))  #508 (line in Coconut source)
            return _coconut_tail_call_of(capsys.readouterr().out.splitlines)()  #509 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #507 (line in Coconut source)


        consume(  #511 (line in Coconut source)
            (said("add", "total", encode({"numbers": [1, n]}).decode()) for n in range(20)))  #512 (line in Coconut source)
        said("add", "greet", '{"name": "Ann"}')  #514 (line in Coconut source)
        said("add", "total", '{"name": "Bob"}')  #515 (line in Coconut source)
        assert said("about", "name") == [  #516 (line in Coconut source)
            'greet {"name":"Ann"}: waiting', 'total {"name":"Bob"}: waiting']  #517 (line in Coconut source)
# (one task fails, and is tried three times)
        assert said("work", "4") == ["did 24 tasks",]  #520 (line in Coconut source)
        listed = said("list")  #521 (line in Coconut source)
        assert listed[:20] == [  #522 (line in Coconut source)
            f'total {{"numbers":[1,{n}]}}: {n + 1}' for n in range(20)]  #523 (line in Coconut source)
        assert listed[20:] == [  #525 (line in Coconut source)
            'greet {"name":"Ann"}: "Hello, Ann!"', 'total {"name":"Bob"}: failed 3 times']  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tasks)  #504 (line in Coconut source)


def test_blog(capsys: pytest.CaptureFixture[str]) -> None:  #530 (line in Coconut source)
    unIO(blog.main)  #531 (line in Coconut source)
    page, stats = capsys.readouterr()  #532 (line in Coconut source)
    assert "<h2>Applicative functors</h2>" in page and "<h2>Sourdough</h2>" not in page  #533 (line in Coconut source)
    assert "<li>Folding (4)</li>" in page and "<li>haskell (3)</li>" in page  #534 (line in Coconut source)
# everything that's needed is fetched in three rounds, and nothing is fetched twice
    rounds = stats.splitlines()  #536 (line in Coconut source)
    assert [line.split(" - ")[1].split(" (")[0] for line in rounds] == [  #537 (line in Coconut source)
        "BlogReq: 1 fetches", "BlogReq: 10 fetches", "BlogReq: 3 fetches"]  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blog)  #530 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #542 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #543 (line in Coconut source)
    assert (  #544 (line in Coconut source)
        len(pictures) == 10  #545 (line in Coconut source)
        and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)})  #546 (line in Coconut source)
# each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #549 (line in Coconut source)
    path = tmp_path / "balls.gif"  #550 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #551 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #552 (line in Coconut source)
    if TYPE_CHECKING:  #552 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #552 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #552 (line in Coconut source)
        problem = _coconut_sentinel  #552 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #552 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #552 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #552 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #552 (line in Coconut source)
            _coconut_case_match_check_1 = True  #552 (line in Coconut source)
    if _coconut_case_match_check_1:  #552 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #552 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #552 (line in Coconut source)
        pytest.fail(problem)  #553 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #554 (line in Coconut source)
        if TYPE_CHECKING:  #554 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #554 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut_sentinel  #554 (line in Coconut source)
            writes = _coconut_sentinel  #554 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #554 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #554 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #554 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #554 (line in Coconut source)
                _coconut_case_match_check_1 = True  #554 (line in Coconut source)
        if _coconut_case_match_check_1:  #554 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #554 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #554 (line in Coconut source)
            unIO(writes)  #555 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #551 (line in Coconut source)
        if TYPE_CHECKING:  #551 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #551 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #551 (line in Coconut source)
                _coconut.match_already_handled()  #551 (line in Coconut source)
            else:  #551 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #551 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #551 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #556 (line in Coconut source)
# a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #558 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #542 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #562 (line in Coconut source)
    @_coconut_tco  #563 (line in Coconut source)
    def drawn(name: str) -> str:  #563 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #564 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #565 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)()  #566 (line in Coconut source)

# 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #563 (line in Coconut source)


    tree = drawn("tree")  #569 (line in Coconut source)
    assert (  #570 (line in Coconut source)
        tree.count("<text") == 11  #571 (line in Coconut source)
        and tree.count("<path") == 11 + 10 * 3  #572 (line in Coconut source)
        and ">5 2 8 1 9 3<" in tree)  #573 (line in Coconut source)
# 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #576 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #562 (line in Coconut source)
