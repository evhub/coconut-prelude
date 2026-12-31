#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c66d610

# Compiled with Coconut version 3.4.0-post_dev130
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import subprocess  #6 (line in Coconut source)
import sys  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from itertools import islice  #9 (line in Coconut source)
from itertools import repeat  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import IO  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import Right  #13 (line in Coconut source)
from prelude import bind  #13 (line in Coconut source)
from prelude import either  #13 (line in Coconut source)
from prelude import error  #13 (line in Coconut source)
from prelude import mapM  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import seqM  #13 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #14 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #14 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.Codec.Midi import importFile  #17 (line in Coconut source)
from prelude.Codec.Midi import Midi  #17 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #17 (line in Coconut source)
from prelude.Codec.Picture import decodeGifImages  #18 (line in Coconut source)
from prelude.Codec.Picture import LoopingForever  #18 (line in Coconut source)
from prelude.Codec.Picture import pixels  #18 (line in Coconut source)
from prelude.Codec.Picture import writeGifAnimation  #18 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #24 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #25 (line in Coconut source)
from prelude.examples import bank  #26 (line in Coconut source)
from prelude.examples import blog  #26 (line in Coconut source)
from prelude.examples import board  #26 (line in Coconut source)
from prelude.examples import bouncing  #26 (line in Coconut source)
from prelude.examples import canon  #26 (line in Coconut source)
from prelude.examples import chat  #26 (line in Coconut source)
from prelude.examples import checks  #26 (line in Coconut source)
from prelude.examples import counting  #26 (line in Coconut source)
from prelude.examples import drawing  #26 (line in Coconut source)
from prelude.examples import essays  #26 (line in Coconut source)
from prelude.examples import fleet  #26 (line in Coconut source)
from prelude.examples import imports  #26 (line in Coconut source)
from prelude.examples import jobs  #26 (line in Coconut source)
from prelude.examples import language  #26 (line in Coconut source)
from prelude.examples import library  #26 (line in Coconut source)
from prelude.examples import links  #26 (line in Coconut source)
from prelude.examples import pendulum  #26 (line in Coconut source)
from prelude.examples import site  #26 (line in Coconut source)
from prelude.examples import sudoku  #26 (line in Coconut source)
from prelude.examples import tasks  #26 (line in Coconut source)
from prelude.examples import theater  #26 (line in Coconut source)
from prelude.examples import todo  #26 (line in Coconut source)
from prelude.examples import weather  #26 (line in Coconut source)
from prelude.Euterpea import renderSF  #51 (line in Coconut source)
from prelude.examples.report import main as report_main  #52 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #53 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #54 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #55 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #56 (line in Coconut source)
from prelude.FRP.Yampa import embed  #56 (line in Coconut source)
from prelude.System.Environment import withArgs  #57 (line in Coconut source)
from prelude.Data.Aeson import encode  #58 (line in Coconut source)
from prelude.Network.HTTP.Simple import httpBS  #59 (line in Coconut source)
from prelude.Network.HTTP.Simple import parseRequest_  #59 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #60 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #60 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #64 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #64 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #64 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #64 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #64 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #71 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #72 (line in Coconut source)
from prelude.tests.brick_helpers import press  #73 (line in Coconut source)
from prelude.tests.helpers import raised  #74 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #75 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #75 (line in Coconut source)
from prelude.tests.shake_helpers import build  #76 (line in Coconut source)
from prelude.tests.shake_helpers import read  #76 (line in Coconut source)
from prelude.tests.shake_helpers import write  #76 (line in Coconut source)


def test_language() -> None:  #79 (line in Coconut source)
    programs = [  #80 (line in Coconut source)
        "1 + 2 * 3",  #81 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #82 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #83 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #84 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #85 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #87 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #88 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #89 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #90 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #79 (line in Coconut source)


def test_language_lines(  #95 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #96 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #97 (line in Coconut source)
    ) -> None:  #98 (line in Coconut source)
    monkeypatch.setattr(  #99 (line in Coconut source)
        "sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #100 (line in Coconut source)
    unIO(language.interactive)  #102 (line in Coconut source)
    assert capsys.readouterr().out == (  #103 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #104 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #106 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #95 (line in Coconut source)


def test_jobs() -> None:  #110 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all([  #111 (line in Coconut source)
            jobs.Job("a", 1),  #113 (line in Coconut source)
            jobs.Job("b", 60000),  #114 (line in Coconut source)
            jobs.Job("c", 1, fails=True),  #115 (line in Coconut source)
            jobs.Job("d", 2)],  #116 (line in Coconut source)
        limit=1000))  #118 (line in Coconut source)
    assert reports == [  #120 (line in Coconut source)
        "a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #121 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #123 (line in Coconut source)
    assert finished == 2, TYPE_CHECKING or _coconut_assert_msg('finished == 2', 'finished', finished)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #110 (line in Coconut source)


def test_bank() -> None:  #127 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #127 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #131 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #132 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #133 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #134 (line in Coconut source)
    page = capsys.readouterr().out  #135 (line in Coconut source)
    assert (  #136 (line in Coconut source)
        "<title>Q1</title>" in page  #137 (line in Coconut source)
        and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page)  #138 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #140 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text("utf-8")  #141 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #142 (line in Coconut source)
    assert (  #143 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit))  #144 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #131 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #149 (line in Coconut source)
    days = tmp_path / "weather.csv"  #150 (line in Coconut source)
    days.write_text(  #151 (line in Coconut source)
        "day,low,high,rain\n"  #152 (line in Coconut source)
        + "".join([f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29)]))  #153 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #155 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #156 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text("utf-8"))  #157 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {  #158 (line in Coconut source)
        *texts}  #159 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #161 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #162 (line in Coconut source)
    assert (  #163 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit))  #164 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #149 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #169 (line in Coconut source)
    path = tmp_path / "canon.mid"  #170 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #171 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #172 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #173 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut_sentinel  #173 (line in Coconut source)
        tracks = _coconut_sentinel  #173 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #173 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #173 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #173 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi):  #173 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #173 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #173 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_0:  #173 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
        notes = [  #174 (line in Coconut source)
            [(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)]  #175 (line in Coconut source)
            for track in tracks]  #176 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #178 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #179 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #180 (line in Coconut source)
    else:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
        other = _coconut_case_match_to_0  #181 (line in Coconut source)
        assert False, other  #182 (line in Coconut source)
    # as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #184 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #185 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #186 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #169 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #190 (line in Coconut source)
    unIO(  #191 (line in Coconut source)
        withArgs(  #192 (line in Coconut source)
            ["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #193 (line in Coconut source)
    said = re.fullmatch(  #196 (line in Coconut source)
        r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #197 (line in Coconut source)
    assert said is not None, TYPE_CHECKING or _coconut_assert_msg('said is not None', 'said', said)  #199 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #200 (line in Coconut source)
    assert (  #201 (line in Coconut source)
        (isinstance)(  #203 (line in Coconut source)
        raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))),  #202 (line in Coconut source)
        SystemExit))  #203 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #190 (line in Coconut source)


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
"""  #227 (line in Coconut source)


def test_fleet(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #230 (line in Coconut source)
    path = tmp_path / "fleet.dhall"  #231 (line in Coconut source)
    path.write_text(FLEET)  #232 (line in Coconut source)
    unIO(fleet.main(["Production", str(path)]))  #233 (line in Coconut source)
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
""".lstrip()  #250 (line in Coconut source)
    path.write_text(FLEET.replace('[ "db" ]', '[ "cache" ]'))  #251 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #252 (line in Coconut source)
    assert capsys.readouterr().err == "web needs cache, which isn't there\n"  #253 (line in Coconut source)
    path.write_text(FLEET.replace("replicas = 1\n", 'replicas = "1"\n'))  #254 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        "List elements should all have the same type\n\n{ replicas : - Text"  #257 (line in Coconut source)
        in capsys.readouterr().err)  #258 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fleet.main(["Testing", str(path)]))), SystemExit)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fleet)  #230 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #263 (line in Coconut source)
    flag = tmp_path / "flag"  #264 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #265 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #266 (line in Coconut source)
    unIO(run)  #267 (line in Coconut source)
    first = capsys.readouterr()  #268 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", TYPE_CHECKING or _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #269 (line in Coconut source)
    # once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #271 (line in Coconut source)
    flag.touch()  #272 (line in Coconut source)
    unIO(run)  #273 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #263 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #277 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #278 (line in Coconut source)
        nothing  #279 (line in Coconut source)
        if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body  #280 (line in Coconut source)
        else Just("no link"))))),  #281 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])), (  #283 (line in Coconut source)
        W.get("/2"),  #285 (line in Coconut source)
        W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")), (  #286 (line in Coconut source)
        W.get("/links"),  #289 (line in Coconut source)
        W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #290 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #293 (line in Coconut source)
        W.ResponseMatcher(  #294 (line in Coconut source)
            201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #295 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400), (  #298 (line in Coconut source)
        W.postHtmlForm("/", [("url", "http://b"),]),  #300 (line in Coconut source)
        W.ResponseMatcher(302, [("Location", "/"),]))])  #301 (line in Coconut source)
@_coconut_lazy_annotated  #304 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #304 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get(  #305 (line in Coconut source)
        "/1"))  #306 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #308 (line in Coconut source)
    assert (  #309 (line in Coconut source)
        unIO(  #310 (line in Coconut source)
            withConnection(  #311 (line in Coconut source)
                ":memory:",  #312 (line in Coconut source)
                lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked))))  #313 (line in Coconut source)
        == ())  #316 (line in Coconut source)



def test_todo() -> None:  #320 (line in Coconut source)
    commands = [  #321 (line in Coconut source)
        ["add", "Write a server"],  #322 (line in Coconut source)
        ["add", "Write a client"],  #323 (line in Coconut source)
        ["done", "1"],  #324 (line in Coconut source)
        ["list",],  #325 (line in Coconut source)
        ["list", "all"],  #326 (line in Coconut source)
        ["done", "7"],  #327 (line in Coconut source)
        ["what",]]  #328 (line in Coconut source)
    answers = unIO(withApplication(  #330 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #331 (line in Coconut source)
        lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #332 (line in Coconut source)
    assert answers[:5] == [  #334 (line in Coconut source)
        "1. [ ] Write a server",  #335 (line in Coconut source)
        "2. [ ] Write a client",  #336 (line in Coconut source)
        "Done",  #337 (line in Coconut source)
        "2. [ ] Write a client",  #338 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #339 (line in Coconut source)
    assert "404" in answers[5], TYPE_CHECKING or _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #341 (line in Coconut source)
    assert answers[6].startswith("Usage")  #342 (line in Coconut source)
    assert list(todo.document.paths) == ["/items", "/items/{id}"]  #343 (line in Coconut source)
    assert unIO(withApplication(  #344 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #345 (line in Coconut source)
        lambda port: httpBS(parseRequest_(f"http://localhost:{port}/openapi.json"))  #346 (line in Coconut source)
        )).responseBody == encode(todo.document)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #320 (line in Coconut source)


@do  #350 (line in Coconut source)
@_coconut_lazy_annotated  #351 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #351 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #352 (line in Coconut source)

    @do  #354 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #355 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #355 (line in Coconut source)
        await sendTextData(a, "ann")  #356 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #357 (line in Coconut source)

        @do  #359 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #360 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #360 (line in Coconut source)
            await sendTextData(b, "ann")  #361 (line in Coconut source)
            taken = await receive(b)  #362 (line in Coconut source)
            await sendTextData(b, "bob")  #363 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #364 (line in Coconut source)
            joined = await receive(a)  #365 (line in Coconut source)
            await sendTextData(a, "hi")  #366 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #367 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #369 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #370 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #372 (line in Coconut source)



def test_chat() -> None:  #375 (line in Coconut source)
    port, sock = unIO(openFreePort())  #376 (line in Coconut source)
    sock.close()  #377 (line in Coconut source)
    room = unIO(chat.newRoom)  #378 (line in Coconut source)
    said = unIO(  #379 (line in Coconut source)
        withAsync(  #380 (line in Coconut source)
            runServer("127.0.0.1", port, _coconut_partial(chat.app, room)),  #381 (line in Coconut source)
            lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #382 (line in Coconut source)
    assert said == [  #385 (line in Coconut source)
        "Here: ann",  #386 (line in Coconut source)
        "ann joined",  #387 (line in Coconut source)
        "There's already a ann here",  #388 (line in Coconut source)
        "Here: ann, bob",  #389 (line in Coconut source)
        "bob joined",  #390 (line in Coconut source)
        "bob joined",  #391 (line in Coconut source)
        "ann: hi",  #392 (line in Coconut source)
        "ann: hi", "bob left"]  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #375 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #397 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #398 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #399 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #400 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #401 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #403 (line in Coconut source)
        """Which pages it wrote."""  #404 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #405 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #406 (line in Coconut source)
        return {  #407 (line in Coconut source)
            name  #408 (line in Coconut source)
            for name in _public()  #409 (line in Coconut source)
            if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #410 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #403 (line in Coconut source)


    @_coconut_tco  #413 (line in Coconut source)
    def _public() -> T.List[str]:  #413 (line in Coconut source)
        if os.path.exists("public"):  #414 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #414 (line in Coconut source)
        return []  #414 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #413 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #417 (line in Coconut source)
    assert (  #418 (line in Coconut source)
        read("public/one.html")  #419 (line in Coconut source)
        == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n")  #420 (line in Coconut source)
    assert read("public/index.html") == (  #422 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #423 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #424 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #426 (line in Coconut source)
    first = built()  #427 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #428 (line in Coconut source)
    second = built()  #429 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #430 (line in Coconut source)
    third = built()  #431 (line in Coconut source)
    write("pages/three.md", "# Third")  #432 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #433 (line in Coconut source)
        {"one.html"},  #434 (line in Coconut source)
        {"one.html", "index.html"},  #435 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #436 (line in Coconut source)
        {"three.html", "index.html"},  #437 (line in Coconut source)
        set()]  #438 (line in Coconut source)
    build(site.rules(), "clean")  #440 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #397 (line in Coconut source)


def test_board() -> None:  #444 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #445 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #446 (line in Coconut source)
    end = press(  #447 (line in Coconut source)
        app,  #448 (line in Coconut source)
        start,  #449 (line in Coconut source)
        KDown(),  #450 (line in Coconut source)
        ">",  #451 (line in Coconut source)
        ">",  #452 (line in Coconut source)
        "a",  #453 (line in Coconut source)
        *"rest",  #454 (line in Coconut source)
        KEnter(),  #455 (line in Coconut source)
        "\t",  #456 (line in Coconut source)
        "a",  #457 (line in Coconut source)
        *"no",  #458 (line in Coconut source)
        KEsc(),  #459 (line in Coconut source)
        "?",  #460 (line in Coconut source)
        "d",  #461 (line in Coconut source)
        "q")  #462 (line in Coconut source)
    assert board.tasksOf(end) == {  #464 (line in Coconut source)
        "To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #465 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #467 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #444 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #471 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #472 (line in Coconut source)
    main = withArgs(  #473 (line in Coconut source)
        [str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #474 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #476 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #471 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #480 (line in Coconut source)
    database = str(tmp_path / "library.db")  #481 (line in Coconut source)

    @_coconut_tco  #483 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #483 (line in Coconut source)
        """What a command writes, or its error."""  #484 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #485 (line in Coconut source)
        out, err = capsys.readouterr()  #486 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #487 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #483 (line in Coconut source)


    assert (  #489 (line in Coconut source)
        [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")]  #490 (line in Coconut source)
        == [[], []])  #491 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #493 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #494 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #495 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #496 (line in Coconut source)
    listed = said("books")  #497 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", TYPE_CHECKING or _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #498 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #499 (line in Coconut source)
    assert said("late") == []  #500 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [  #501 (line in Coconut source)
        [], ["Emma isn't lent to anyone",]]  #502 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #504 (line in Coconut source)
    long_ago = unIO(  #505 (line in Coconut source)
        runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #506 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #480 (line in Coconut source)


@pytest.mark.skipif(not can_run, reason="there's no PostgreSQL server")  #511 (line in Coconut source)
@_coconut_lazy_annotated  #512 (line in Coconut source)
def test_tasks(capsys: pytest.CaptureFixture[str]) -> None:  #512 (line in Coconut source)
    with PostgresServer() as server:  #513 (line in Coconut source)
        @_coconut_tco  #514 (line in Coconut source)
        def said(*args: str) -> T.List[str]:  #514 (line in Coconut source)
            unIO(withArgs([server.connstr, *args], tasks.main))  #515 (line in Coconut source)
            return _coconut_tail_call_of(capsys.readouterr().out.splitlines)()  #516 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #514 (line in Coconut source)


        consume(  #518 (line in Coconut source)
            (said("add", "total", encode({"numbers": [1, n]}).decode()) for n in range(20)))  #519 (line in Coconut source)
        said("add", "greet", '{"name": "Ann"}')  #521 (line in Coconut source)
        said("add", "total", '{"name": "Bob"}')  #522 (line in Coconut source)
        assert said("about", "name") == [  #523 (line in Coconut source)
            'greet {"name":"Ann"}: waiting', 'total {"name":"Bob"}: waiting']  #524 (line in Coconut source)
        # (one task fails, and is tried three times)
        assert said("work", "4") == ["did 24 tasks",]  #527 (line in Coconut source)
        listed = said("list")  #528 (line in Coconut source)
        assert listed[:20] == [  #529 (line in Coconut source)
            f'total {{"numbers":[1,{n}]}}: {n + 1}' for n in range(20)]  #530 (line in Coconut source)
        assert listed[20:] == [  #532 (line in Coconut source)
            'greet {"name":"Ann"}: "Hello, Ann!"', 'total {"name":"Bob"}: failed 3 times']  #533 (line in Coconut source)



def test_blog(capsys: pytest.CaptureFixture[str]) -> None:  #537 (line in Coconut source)
    unIO(blog.main)  #538 (line in Coconut source)
    page, stats = capsys.readouterr()  #539 (line in Coconut source)
    assert "<h2>Applicative functors</h2>" in page and "<h2>Sourdough</h2>" not in page  #540 (line in Coconut source)
    assert "<li>Folding (4)</li>" in page and "<li>haskell (3)</li>" in page  #541 (line in Coconut source)
    # everything that's needed is fetched in three rounds, and nothing is fetched twice
    rounds = stats.splitlines()  #543 (line in Coconut source)
    assert [line.split(" - ")[1].split(" (")[0] for line in rounds] == [  #544 (line in Coconut source)
        "BlogReq: 1 fetches", "BlogReq: 10 fetches", "BlogReq: 3 fetches"]  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blog)  #537 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #549 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #550 (line in Coconut source)
    assert (  #551 (line in Coconut source)
        len(pictures) == 10  #552 (line in Coconut source)
        and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)})  #553 (line in Coconut source)
    # each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #556 (line in Coconut source)
    path = tmp_path / "balls.gif"  #557 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #558 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #559 (line in Coconut source)
    if TYPE_CHECKING:  #559 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #559 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #559 (line in Coconut source)
        problem = _coconut_sentinel  #559 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #559 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #559 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #559 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #559 (line in Coconut source)
            _coconut_case_match_check_1 = True  #559 (line in Coconut source)
    if _coconut_case_match_check_1:  #559 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #559 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #559 (line in Coconut source)
        pytest.fail(problem)  #560 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #561 (line in Coconut source)
        if TYPE_CHECKING:  #561 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #561 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut_sentinel  #561 (line in Coconut source)
            writes = _coconut_sentinel  #561 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #561 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #561 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #561 (line in Coconut source)
                _coconut_case_match_check_1 = True  #561 (line in Coconut source)
        if _coconut_case_match_check_1:  #561 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #561 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #561 (line in Coconut source)
            unIO(writes)  #562 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #558 (line in Coconut source)
        if TYPE_CHECKING:  #558 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #558 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #558 (line in Coconut source)
                _coconut.match_already_handled()  #558 (line in Coconut source)
            else:  #558 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #558 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #558 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #563 (line in Coconut source)
    # a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #565 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #549 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #569 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def drawn(name: str) -> str:  #570 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #571 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #572 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)("utf-8")  #573 (line in Coconut source)

    # 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #570 (line in Coconut source)


    tree = drawn("tree")  #576 (line in Coconut source)
    assert (  #577 (line in Coconut source)
        tree.count("<text") == 11  #578 (line in Coconut source)
        and tree.count("<path") == 11 + 10 * 3  #579 (line in Coconut source)
        and ">5 2 8 1 9 3<" in tree)  #580 (line in Coconut source)
    # 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #569 (line in Coconut source)


def test_essays(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #586 (line in Coconut source)
    (tmp_path / "2024-05-01-on-tea.md").write_text(  #587 (line in Coconut source)
        "---\ntitle: On tea\ntags: drinks, good habits\n---\nIt's *hot*.\n\n<!--more-->\n\nVery.\n")  #588 (line in Coconut source)
    (tmp_path / "2024-06-02-on-rain.md").write_text(  #590 (line in Coconut source)
        "---\ntitle: On rain\n---\nIt's wet. See [tea](/2024-05-01-on-tea.html).\n")  #591 (line in Coconut source)

    def said(*args: str) -> str:  #594 (line in Coconut source)
        ended = raised(lambda: unIO(withArgs([str(tmp_path), *args], essays.main)))  #595 (line in Coconut source)
        out = capsys.readouterr().out  #596 (line in Coconut source)
        assert (isinstance)(ended, SystemExit) and ended.code in (0, None), out  #597 (line in Coconut source)
        return out  #598 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str})  #594 (line in Coconut source)


    made = lambda name: (tmp_path / "_site" / name).read_text("utf-8")  #600 (line in Coconut source)
    said("build")  #601 (line in Coconut source)
    assert "<p>It’s <em>hot</em>.</p>" in made("2024-05-01-on-tea.html")  #602 (line in Coconut source)
    assert 'May 1, 2024, about <a title="' in made("2024-05-01-on-tea.html")  #603 (line in Coconut source)
    assert '<p class="about">June 2, 2024</p>' in made("2024-06-02-on-rain.html")  #604 (line in Coconut source)
    index = made("index.html")  #605 (line in Coconut source)
    assert (  #606 (line in Coconut source)
        index.index("On rain") < index.index("On tea") < index.index("good habits (1)"))  #607 (line in Coconut source)
    topic = made("topics/good-habits.html")  #609 (line in Coconut source)
    assert (  #610 (line in Coconut source)
        '<a href="../2024-05-01-on-tea.html">On tea</a>' in topic  #611 (line in Coconut source)
        and "On rain" not in topic)  #612 (line in Coconut source)
    assert "hot" in made("feed.xml") and "Very" not in made("feed.xml")  #614 (line in Coconut source)
    assert "max-width" in made("style.css")  #615 (line in Coconut source)
    said("check", "--internal-links")  #616 (line in Coconut source)
    assert "updated" not in said("build")  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_essays)  #586 (line in Coconut source)


def test_imports(tmp_path: T.Any) -> None:  #620 (line in Coconut source)
    package = tmp_path / "shop"  #621 (line in Coconut source)
    (package / "pages").mkdir(parents=True)  #622 (line in Coconut source)
    codes = {  #623 (line in Coconut source)
        "__init__.py": "from .pages import home\n",  #624 (line in Coconut source)
        "money.py": "import json\n",  #625 (line in Coconut source)
        "stock.py": "from shop.money import price\n",  #626 (line in Coconut source)
        "pages/__init__.py": "",  #627 (line in Coconut source)
        "pages/home.py": "from .. import stock\nfrom ..money import price\n"}  #628 (line in Coconut source)
    consume(((package / name).write_text(code) for name, code in codes.items()))  #630 (line in Coconut source)
    output = tmp_path / "shop.gv"  #631 (line in Coconut source)
    unIO(withArgs([str(package), str(output)], imports.main()))  #632 (line in Coconut source)
    edges = [  #633 (line in Coconut source)
        line.strip().split(" [")[0]  #634 (line in Coconut source)
        for line in output.read_text("utf-8").splitlines()  #635 (line in Coconut source)
        if "->" in line]  #636 (line in Coconut source)
    assert edges == [  #638 (line in Coconut source)
        "shop -> \"shop.pages.home\";",  #639 (line in Coconut source)
        "\"shop.pages.home\" -> \"shop.stock\";",  #640 (line in Coconut source)
        "\"shop.stock\" -> \"shop.money\";"]  #641 (line in Coconut source)
    assert "subgraph \"cluster_shop.pages\"" in output.read_text("utf-8")  #643 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([], imports.main()))), SystemExit)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_imports)  #620 (line in Coconut source)


_SUDOKU = """
53. .7. ...
6.. 195 ...
.98 ... .6.
8.. .6. ..3
4.. 8.3 ..1
7.. .2. ..6
.6. ... 28.
... 419 ..5
... .8. .79
"""  #657 (line in Coconut source)


def test_sudoku(tmp_path, capsys) -> None:  #660 (line in Coconut source)
    puzzle = tmp_path / "puzzle.txt"  #661 (line in Coconut source)
    puzzle.write_text(_SUDOKU)  #662 (line in Coconut source)
    unIO(withArgs([str(puzzle),], sudoku.main()))  #663 (line in Coconut source)
    drawn = capsys.readouterr().out  #664 (line in Coconut source)
    assert drawn.startswith("5 3 4 | 6 7 8 | 9 1 2\n") and "only solution" not in drawn  #665 (line in Coconut source)
    solved = sudoku.parse(drawn)  #666 (line in Coconut source)
    digits = set(range(1, 10))  #667 (line in Coconut source)
    assert solved is not None and all((set(row) == digits for row in solved))  #668 (line in Coconut source)
    assert all((set(column) == digits for column in zip(*solved)))  #669 (line in Coconut source)
    assert all(  #670 (line in Coconut source)
        (a in (0, b) for row, given in zip(solved, ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (sudoku.parse(_SUDOKU),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(sudoku.parse(_SUDOKU))))  #671 (line in Coconut source)
        for b, a in zip(row, given)))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudoku)  #660 (line in Coconut source)


def test_sudokus_that_arent() -> None:  #676 (line in Coconut source)
    assert sudoku.parse("123") is None  #677 (line in Coconut source)
    empty = [[0,] * 9 for _ in range(9)]  #678 (line in Coconut source)
    assert "This isn't the only solution" in unIO(sudoku.report(empty))  #679 (line in Coconut source)
    twice = [[1, 1] + [0,] * 7,] + empty[1:]  #680 (line in Coconut source)
    assert unIO(sudoku.report(twice)) == "There's no solution.\n"  #681 (line in Coconut source)


# A worker whose first text is its last:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudokus_that_arent)  #676 (line in Coconut source)


_DYING = """
import os, sys
import prelude.examples.counting as counting
from prelude.base.io import unIO
from prelude.Control.Distributed.Static import remotable

def count_words(text):
    os._exit(1)

count_words.__module__ = "prelude.examples.counting"
remotable(count_words)
unIO(counting.worker_program(sys.argv[1]))
"""  #697 (line in Coconut source)


@pytest.mark.parametrize("dying", [0, 1, 2])  #700 (line in Coconut source)
@_coconut_lazy_annotated  #701 (line in Coconut source)
def test_counting(dying: int) -> None:  #701 (line in Coconut source)
    texts = ["a b", "b c", "c d e", "a", ""] * 3  #702 (line in Coconut source)
    started: T.List[T.Any] = []  #703 (line in Coconut source)

    def start(there: T.Any) -> T.Any:  #705 (line in Coconut source)
        address = there.nodeAddress.endPointAddressToByteString.decode()  #706 (line in Coconut source)
        started.append(subprocess.Popen(  #707 (line in Coconut source)
            [sys.executable, "-c", _DYING, address] if len(started) < dying  #708 (line in Coconut source)
            else [sys.executable, "-m", "prelude.examples.counting", "--worker", address]))  #709 (line in Coconut source)
        return started  #711 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T})  #705 (line in Coconut source)


    counts = unIO(counting.with_node(counting.master(  #713 (line in Coconut source)
        dying + 1, texts, lambda there: IO(lambda: start(there)))))  #714 (line in Coconut source)
    assert counts == {"a": 6, "b": 6, "c": 6, "d": 3, "e": 3}  #716 (line in Coconut source)
    assert sorted((program.wait(timeout=60) for program in started)) == [0,] + [1,] * dying  #717 (line in Coconut source)



def test_theater() -> None:  #720 (line in Coconut source)
    names = ["Ada", "Alan", "Grace", "Kurt", "Emmy", "Haskell"]  #721 (line in Coconut source)
    papers, repairs = unIO(theater.on_a_node(theater.evening(5, names)))  #722 (line in Coconut source)
    tickets = [paper for paper in papers if paper.startswith("[")]  #723 (line in Coconut source)
    assert sorted((paper.rstrip(" ]")[-1] for paper in tickets)) == [*"12345",]  #724 (line in Coconut source)
    assert sum((paper.endswith("goes home: sold out") for paper in papers)) == 1  #725 (line in Coconut source)
    # (two tickets each time)
    assert repairs == 2, TYPE_CHECKING or _coconut_assert_msg('repairs == 2', 'repairs', repairs)  #727 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_theater)  #720 (line in Coconut source)
