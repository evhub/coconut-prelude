#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x308e8a23

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.examples import todo  #24 (line in Coconut source)
from prelude.examples import weather  #24 (line in Coconut source)
from prelude.Euterpea import renderSF  #42 (line in Coconut source)
from prelude.examples.report import main as report_main  #43 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #44 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #45 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #46 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #47 (line in Coconut source)
from prelude.FRP.Yampa import embed  #47 (line in Coconut source)
from prelude.System.Environment import withArgs  #48 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #49 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #49 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #53 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #53 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #53 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #53 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #53 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #60 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #61 (line in Coconut source)
from prelude.tests.brick_helpers import press  #62 (line in Coconut source)
from prelude.tests.helpers import raised  #63 (line in Coconut source)
from prelude.tests.shake_helpers import build  #64 (line in Coconut source)
from prelude.tests.shake_helpers import read  #64 (line in Coconut source)
from prelude.tests.shake_helpers import write  #64 (line in Coconut source)


def test_language() -> None:  #67 (line in Coconut source)
    programs = [  #68 (line in Coconut source)
        "1 + 2 * 3",  #69 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #70 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #71 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #72 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #73 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #75 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #76 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #77 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #78 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #67 (line in Coconut source)


def test_language_lines(  #83 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #84 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #85 (line in Coconut source)
    ) -> None:  #86 (line in Coconut source)
    monkeypatch.setattr(  #87 (line in Coconut source)
        "sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #88 (line in Coconut source)
    unIO(language.interactive)  #90 (line in Coconut source)
    assert capsys.readouterr().out == (  #91 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #92 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #94 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #83 (line in Coconut source)


def test_jobs() -> None:  #98 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all([  #99 (line in Coconut source)
            jobs.Job("a", 1),  #101 (line in Coconut source)
            jobs.Job("b", 60000),  #102 (line in Coconut source)
            jobs.Job("c", 1, fails=True),  #103 (line in Coconut source)
            jobs.Job("d", 2)],  #104 (line in Coconut source)
        limit=1000))  #106 (line in Coconut source)
    assert reports == [  #108 (line in Coconut source)
        "a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #109 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #111 (line in Coconut source)
    assert finished == 2, _coconut_assert_msg('finished == 2', 'finished', finished)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #98 (line in Coconut source)


def test_bank() -> None:  #115 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #115 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #119 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #120 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #121 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #122 (line in Coconut source)
    page = capsys.readouterr().out  #123 (line in Coconut source)
    assert (  #124 (line in Coconut source)
        "<title>Q1</title>" in page  #125 (line in Coconut source)
        and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page)  #126 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #128 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text()  #129 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #130 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit))  #132 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #119 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #137 (line in Coconut source)
    days = tmp_path / "weather.csv"  #138 (line in Coconut source)
    days.write_text(  #139 (line in Coconut source)
        "day,low,high,rain\n"  #140 (line in Coconut source)
        + "".join((f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29))))  #141 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #143 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #144 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text())  #145 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {  #146 (line in Coconut source)
        *texts}  #147 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #149 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #150 (line in Coconut source)
    assert (  #151 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit))  #152 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #137 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #157 (line in Coconut source)
    path = tmp_path / "canon.mid"  #158 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #159 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #160 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #161 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut_sentinel  #161 (line in Coconut source)
        tracks = _coconut_sentinel  #161 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #161 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #161 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #161 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi):  #161 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #161 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #161 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #161 (line in Coconut source)
    if _coconut_case_match_check_0:  #161 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
        notes = [  #162 (line in Coconut source)
            [(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)]  #163 (line in Coconut source)
            for track in tracks]  #164 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #166 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #167 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #168 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #169 (line in Coconut source)
        other = _coconut_case_match_to_0  #169 (line in Coconut source)
        assert False, other  #170 (line in Coconut source)
# as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #172 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #173 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #174 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #157 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #178 (line in Coconut source)
    unIO(  #179 (line in Coconut source)
        withArgs(  #180 (line in Coconut source)
            ["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #181 (line in Coconut source)
    said = re.fullmatch(  #184 (line in Coconut source)
        r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #185 (line in Coconut source)
    assert said is not None, _coconut_assert_msg('said is not None', 'said', said)  #187 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #188 (line in Coconut source)
    assert (  #189 (line in Coconut source)
        (isinstance)(  #191 (line in Coconut source)
        raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))),  #190 (line in Coconut source)
        SystemExit))  #191 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #178 (line in Coconut source)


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
"""  #215 (line in Coconut source)


def test_fleet(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #218 (line in Coconut source)
    path = tmp_path / "fleet.dhall"  #219 (line in Coconut source)
    path.write_text(FLEET)  #220 (line in Coconut source)
    unIO(fleet.main(["Production", str(path)]))  #221 (line in Coconut source)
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
""".lstrip()  #238 (line in Coconut source)
    path.write_text(FLEET.replace('[ "db" ]', '[ "cache" ]'))  #239 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #240 (line in Coconut source)
    assert capsys.readouterr().err == "web needs cache, which isn't there\n"  #241 (line in Coconut source)
    path.write_text(FLEET.replace("replicas = 1\n", 'replicas = "1"\n'))  #242 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #243 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        "List elements should all have the same type\n\n{ replicas : - Text"  #245 (line in Coconut source)
        in capsys.readouterr().err)  #246 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Testing", str(path)]))), SystemExit)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fleet)  #218 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #251 (line in Coconut source)
    flag = tmp_path / "flag"  #252 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #253 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #254 (line in Coconut source)
    unIO(run)  #255 (line in Coconut source)
    first = capsys.readouterr()  #256 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #257 (line in Coconut source)
# once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #259 (line in Coconut source)
    flag.touch()  #260 (line in Coconut source)
    unIO(run)  #261 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #251 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #265 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #266 (line in Coconut source)
        nothing  #267 (line in Coconut source)
        if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body  #268 (line in Coconut source)
        else Just("no link"))))),  #269 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])), (  #271 (line in Coconut source)
        W.get("/2"),  #273 (line in Coconut source)
        W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")), (  #274 (line in Coconut source)
        W.get("/links"),  #277 (line in Coconut source)
        W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #278 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #281 (line in Coconut source)
        W.ResponseMatcher(  #282 (line in Coconut source)
            201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #283 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400), (  #286 (line in Coconut source)
        W.postHtmlForm("/", [("url", "http://b"),]),  #288 (line in Coconut source)
        W.ResponseMatcher(302, [("Location", "/"),]))])  #289 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #292 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get(  #293 (line in Coconut source)
        "/1"))  #294 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #296 (line in Coconut source)
    assert (  #297 (line in Coconut source)
        unIO(  #298 (line in Coconut source)
            withConnection(  #299 (line in Coconut source)
                ":memory:",  #300 (line in Coconut source)
                lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked))))  #301 (line in Coconut source)
        == ())  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #265 (line in Coconut source)


def test_todo() -> None:  #308 (line in Coconut source)
    commands = [  #309 (line in Coconut source)
        ["add", "Write a server"],  #310 (line in Coconut source)
        ["add", "Write a client"],  #311 (line in Coconut source)
        ["done", "1"],  #312 (line in Coconut source)
        ["list",],  #313 (line in Coconut source)
        ["list", "all"],  #314 (line in Coconut source)
        ["done", "7"],  #315 (line in Coconut source)
        ["what",]]  #316 (line in Coconut source)
    answers = unIO(withApplication(  #318 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #319 (line in Coconut source)
        lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #320 (line in Coconut source)
    assert answers[:5] == [  #322 (line in Coconut source)
        "1. [ ] Write a server",  #323 (line in Coconut source)
        "2. [ ] Write a client",  #324 (line in Coconut source)
        "Done",  #325 (line in Coconut source)
        "2. [ ] Write a client",  #326 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #327 (line in Coconut source)
    assert "404" in answers[5], _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #329 (line in Coconut source)
    assert answers[6].startswith("Usage")  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #308 (line in Coconut source)


@do  #333 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #334 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #335 (line in Coconut source)

    @do  #337 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #338 (line in Coconut source)
        await sendTextData(a, "ann")  #339 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #340 (line in Coconut source)

        @do  #342 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #343 (line in Coconut source)
            await sendTextData(b, "ann")  #344 (line in Coconut source)
            taken = await receive(b)  #345 (line in Coconut source)
            await sendTextData(b, "bob")  #346 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #347 (line in Coconut source)
            joined = await receive(a)  #348 (line in Coconut source)
            await sendTextData(a, "hi")  #349 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #350 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bob, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #342 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #352 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #353 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ann, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #337 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #355 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chatting)  #333 (line in Coconut source)


def test_chat() -> None:  #358 (line in Coconut source)
    port, sock = unIO(openFreePort())  #359 (line in Coconut source)
    sock.close()  #360 (line in Coconut source)
    room = unIO(chat.newRoom)  #361 (line in Coconut source)
    said = unIO(  #362 (line in Coconut source)
        withAsync(  #363 (line in Coconut source)
            runServer("127.0.0.1", port, _coconut_partial(chat.app, room)),  #364 (line in Coconut source)
            lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #365 (line in Coconut source)
    assert said == [  #368 (line in Coconut source)
        "Here: ann",  #369 (line in Coconut source)
        "ann joined",  #370 (line in Coconut source)
        "There's already a ann here",  #371 (line in Coconut source)
        "Here: ann, bob",  #372 (line in Coconut source)
        "bob joined",  #373 (line in Coconut source)
        "bob joined",  #374 (line in Coconut source)
        "ann: hi",  #375 (line in Coconut source)
        "ann: hi", "bob left"]  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #358 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #380 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #381 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #382 (line in Coconut source)
    write("style.css", "body { margin: 2em; }")  #383 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #384 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #385 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #387 (line in Coconut source)
        """Which pages it wrote."""  #388 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #389 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #390 (line in Coconut source)
        return {  #391 (line in Coconut source)
            name  #392 (line in Coconut source)
            for name in _public()  #393 (line in Coconut source)
            if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #394 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #387 (line in Coconut source)


    @_coconut_tco  #397 (line in Coconut source)
    def _public() -> T.List[str]:  #397 (line in Coconut source)
        if os.path.exists("public"):  #398 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #398 (line in Coconut source)
        return []  #398 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #397 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #401 (line in Coconut source)
    assert (  #402 (line in Coconut source)
        read("public/one.html")  #403 (line in Coconut source)
        == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n")  #404 (line in Coconut source)
    assert read("public/index.html") == (  #406 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #407 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #408 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #410 (line in Coconut source)
    first = built()  #411 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #412 (line in Coconut source)
    second = built()  #413 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #414 (line in Coconut source)
    third = built()  #415 (line in Coconut source)
    write("pages/three.md", "# Third")  #416 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #417 (line in Coconut source)
        {"one.html"},  #418 (line in Coconut source)
        {"one.html", "index.html"},  #419 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #420 (line in Coconut source)
        {"three.html", "index.html"},  #421 (line in Coconut source)
        set()]  #422 (line in Coconut source)
    build(site.rules(), "clean")  #424 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #380 (line in Coconut source)


def test_board() -> None:  #428 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #429 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #430 (line in Coconut source)
    end = press(  #431 (line in Coconut source)
        app,  #432 (line in Coconut source)
        start,  #433 (line in Coconut source)
        KDown(),  #434 (line in Coconut source)
        ">",  #435 (line in Coconut source)
        ">",  #436 (line in Coconut source)
        "a",  #437 (line in Coconut source)
        *"rest",  #438 (line in Coconut source)
        KEnter(),  #439 (line in Coconut source)
        "\t",  #440 (line in Coconut source)
        "a",  #441 (line in Coconut source)
        *"no",  #442 (line in Coconut source)
        KEsc(),  #443 (line in Coconut source)
        "?",  #444 (line in Coconut source)
        "d",  #445 (line in Coconut source)
        "q")  #446 (line in Coconut source)
    assert board.tasksOf(end) == {  #448 (line in Coconut source)
        "To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #449 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #451 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #428 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #455 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #456 (line in Coconut source)
    main = withArgs(  #457 (line in Coconut source)
        [str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #458 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #460 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #455 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #464 (line in Coconut source)
    database = str(tmp_path / "library.db")  #465 (line in Coconut source)

    @_coconut_tco  #467 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #467 (line in Coconut source)
        """What a command writes, or its error."""  #468 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #469 (line in Coconut source)
        out, err = capsys.readouterr()  #470 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #467 (line in Coconut source)


    assert (  #473 (line in Coconut source)
        [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")]  #474 (line in Coconut source)
        == [[], []])  #475 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #477 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #478 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #479 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #480 (line in Coconut source)
    listed = said("books")  #481 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #482 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #483 (line in Coconut source)
    assert said("late") == []  #484 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [  #485 (line in Coconut source)
        [], ["Emma isn't lent to anyone",]]  #486 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #488 (line in Coconut source)
    long_ago = unIO(  #489 (line in Coconut source)
        runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #490 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #464 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #495 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #496 (line in Coconut source)
    assert (  #497 (line in Coconut source)
        len(pictures) == 10  #498 (line in Coconut source)
        and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)})  #499 (line in Coconut source)
# each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #502 (line in Coconut source)
    path = tmp_path / "balls.gif"  #503 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #504 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #505 (line in Coconut source)
    if TYPE_CHECKING:  #505 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #505 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #505 (line in Coconut source)
        problem = _coconut_sentinel  #505 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #505 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #505 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #505 (line in Coconut source)
            _coconut_case_match_check_1 = True  #505 (line in Coconut source)
    if _coconut_case_match_check_1:  #505 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #505 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #505 (line in Coconut source)
        pytest.fail(problem)  #506 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #507 (line in Coconut source)
        if TYPE_CHECKING:  #507 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #507 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut_sentinel  #507 (line in Coconut source)
            writes = _coconut_sentinel  #507 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #507 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #507 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #507 (line in Coconut source)
                _coconut_case_match_check_1 = True  #507 (line in Coconut source)
        if _coconut_case_match_check_1:  #507 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #507 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #507 (line in Coconut source)
            unIO(writes)  #508 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #504 (line in Coconut source)
        if TYPE_CHECKING:  #504 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #504 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #504 (line in Coconut source)
                _coconut.match_already_handled()  #504 (line in Coconut source)
            else:  #504 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #504 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #504 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #509 (line in Coconut source)
# a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #511 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #495 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #515 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def drawn(name: str) -> str:  #516 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #517 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #518 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)()  #519 (line in Coconut source)

# 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #516 (line in Coconut source)


    tree = drawn("tree")  #522 (line in Coconut source)
    assert (  #523 (line in Coconut source)
        tree.count("<text") == 11  #524 (line in Coconut source)
        and tree.count("<path") == 11 + 10 * 3  #525 (line in Coconut source)
        and ">5 2 8 1 9 3<" in tree)  #526 (line in Coconut source)
# 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #529 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #515 (line in Coconut source)
