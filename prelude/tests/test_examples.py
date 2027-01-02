#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x951ecffe

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from prelude.Codec.Picture import pixelAt  #18 (line in Coconut source)
from prelude.Codec.Picture import pixels  #18 (line in Coconut source)
from prelude.Codec.Picture import writeGifAnimation  #18 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #25 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #26 (line in Coconut source)
from prelude.Control.Exception import try_  #27 (line in Coconut source)
from prelude.examples import bank  #28 (line in Coconut source)
from prelude.examples import blog  #28 (line in Coconut source)
from prelude.examples import board  #28 (line in Coconut source)
from prelude.examples import bouncing  #28 (line in Coconut source)
from prelude.examples import auction  #28 (line in Coconut source)
from prelude.examples import canon  #28 (line in Coconut source)
from prelude.examples import chat  #28 (line in Coconut source)
from prelude.examples import checks  #28 (line in Coconut source)
from prelude.examples import counting  #28 (line in Coconut source)
from prelude.examples import drawing  #28 (line in Coconut source)
from prelude.examples import essays  #28 (line in Coconut source)
from prelude.examples import expenses  #28 (line in Coconut source)
from prelude.examples import fleet  #28 (line in Coconut source)
from prelude.examples import guestbook  #28 (line in Coconut source)
from prelude.examples import heater  #28 (line in Coconut source)
from prelude.examples import imports  #28 (line in Coconut source)
from prelude.examples import jobs  #28 (line in Coconut source)
from prelude.examples import language  #28 (line in Coconut source)
from prelude.examples import library  #28 (line in Coconut source)
from prelude.examples import links  #28 (line in Coconut source)
from prelude.examples import logo  #28 (line in Coconut source)
from prelude.examples import orders  #28 (line in Coconut source)
from prelude.examples import pendulum  #28 (line in Coconut source)
from prelude.examples import recipes  #28 (line in Coconut source)
from prelude.examples import rota  #28 (line in Coconut source)
from prelude.examples import site  #28 (line in Coconut source)
from prelude.examples import snake  #28 (line in Coconut source)
from prelude.examples import sudoku  #28 (line in Coconut source)
from prelude.examples import tasks  #28 (line in Coconut source)
from prelude.examples import theater  #28 (line in Coconut source)
from prelude.examples import todo  #28 (line in Coconut source)
from prelude.examples import translate  #28 (line in Coconut source)
from prelude.examples import weather  #28 (line in Coconut source)
from prelude.Codec.Xlsx import simpleCellFormula  #63 (line in Coconut source)
from prelude.Codec.Xlsx import toXlsx  #63 (line in Coconut source)
from prelude.Language.Haskell.Exts import defaultParseMode  #64 (line in Coconut source)
from prelude.Euterpea import renderSF  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Export import pictureToImage  #66 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Down  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import EventKey  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeyLeft  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeySpace  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeyUp  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Modifiers  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Special  #67 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import white  #67 (line in Coconut source)
from prelude.examples.report import main as report_main  #70 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #71 (line in Coconut source)
from prelude.Data.Time import showGregorian  #71 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #72 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #73 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #74 (line in Coconut source)
from prelude.FRP.Yampa import embed  #74 (line in Coconut source)
from prelude.System.Environment import withArgs  #75 (line in Coconut source)
from prelude.Data.Aeson import encode  #76 (line in Coconut source)
from prelude.Network.GRPC.Client import nonStreaming  #77 (line in Coconut source)
from prelude.Network.GRPC.Client import serverStreaming  #77 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcException  #78 (line in Coconut source)
from prelude.Network.GRPC.Common import defaultHTTP2Settings  #78 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import collect  #79 (line in Coconut source)
from prelude.Network.GRPC.Server import forkServer  #80 (line in Coconut source)
from prelude.Network.GRPC.Server import getServerPort  #80 (line in Coconut source)
from prelude.Network.HTTP.Simple import httpBS  #81 (line in Coconut source)
from prelude.Network.HTTP.Simple import parseRequest_  #81 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #82 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #82 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #86 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #86 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #86 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #86 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #86 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #93 (line in Coconut source)
from prelude.Data.SafeCopy import safeGet  #94 (line in Coconut source)
from prelude.Data.SafeCopy import safePut  #94 (line in Coconut source)
from prelude.Data.Serialize.Get import runGet  #95 (line in Coconut source)
from prelude.Data.Serialize.Put import runPut  #96 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #97 (line in Coconut source)
from prelude.Proto3.Suite.DotProto import parseProto  #98 (line in Coconut source)
from prelude.tests.brick_helpers import press  #99 (line in Coconut source)
from prelude.tests.helpers import compiled  #100 (line in Coconut source)
from prelude.tests.helpers import raised  #100 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #101 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #101 (line in Coconut source)
from prelude.tests.shake_helpers import build  #102 (line in Coconut source)
from prelude.tests.shake_helpers import read  #102 (line in Coconut source)
from prelude.tests.shake_helpers import write  #102 (line in Coconut source)


def test_language() -> None:  #105 (line in Coconut source)
    programs = [  #106 (line in Coconut source)
        "1 + 2 * 3",  #107 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #108 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #109 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #110 (line in Coconut source)
        "nope", "3 4", "1 + (\\x -> x)", "let in = 3 in 4", "1 +"]  #111 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #113 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #114 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #115 (line in Coconut source)
        "a function isn't a number",  #116 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #117 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #105 (line in Coconut source)


def test_language_lines(  #122 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #123 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #124 (line in Coconut source)
    ) -> None:  #125 (line in Coconut source)
    monkeypatch.setattr(  #126 (line in Coconut source)
        "sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #127 (line in Coconut source)
    unIO(language.interactive)  #129 (line in Coconut source)
    assert capsys.readouterr().out == (  #130 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #131 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #133 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #122 (line in Coconut source)


def test_jobs() -> None:  #137 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all([  #138 (line in Coconut source)
            jobs.Job("a", 1),  #140 (line in Coconut source)
            jobs.Job("b", 60000),  #141 (line in Coconut source)
            jobs.Job("c", 1, fails=True),  #142 (line in Coconut source)
            jobs.Job("d", 2)],  #143 (line in Coconut source)
        limit=1000))  #145 (line in Coconut source)
    assert reports == [  #147 (line in Coconut source)
        "a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #148 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #150 (line in Coconut source)
    assert finished == 2, TYPE_CHECKING or _coconut_assert_msg('finished == 2', 'finished', finished)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #137 (line in Coconut source)


def test_bank() -> None:  #154 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #154 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #158 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #159 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #160 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #161 (line in Coconut source)
    page = capsys.readouterr().out  #162 (line in Coconut source)
    assert (  #163 (line in Coconut source)
        "<title>Q1</title>" in page  #164 (line in Coconut source)
        and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page)  #165 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #167 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text("utf-8")  #168 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #169 (line in Coconut source)
    assert ((_coconut.isinstance)(  #170 (line in Coconut source)
        raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit))  #171 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #158 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #176 (line in Coconut source)
    days = tmp_path / "weather.csv"  #177 (line in Coconut source)
    days.write_text(  #178 (line in Coconut source)
        "day,low,high,rain\n"  #179 (line in Coconut source)
        + "".join([f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29)]))  #180 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #182 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #183 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text("utf-8"))  #184 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {  #185 (line in Coconut source)
        *texts}  #186 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #188 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #189 (line in Coconut source)
    assert ((_coconut.isinstance)(  #190 (line in Coconut source)
        raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit))  #191 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #176 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #196 (line in Coconut source)
    path = tmp_path / "canon.mid"  #197 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #198 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #199 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #200 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut.unmatched  #200 (line in Coconut source)
        tracks = _coconut.unmatched  #200 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #200 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #200 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi if TYPE_CHECKING or _coconut_type(Midi) is _coconut_type else _coconut_checkable(Midi)):  #200 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #200 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #200 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #200 (line in Coconut source)
    if _coconut_case_match_check_0:  #200 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #200 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #200 (line in Coconut source)
        notes = [  #201 (line in Coconut source)
            [(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)]  #202 (line in Coconut source)
            for track in tracks]  #203 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #205 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #206 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #207 (line in Coconut source)
    else:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
        other = _coconut_case_match_to_0  #208 (line in Coconut source)
        assert False, other  #209 (line in Coconut source)
    # as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #211 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #212 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #213 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #196 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #217 (line in Coconut source)
    unIO(  #218 (line in Coconut source)
        withArgs(  #219 (line in Coconut source)
            ["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #220 (line in Coconut source)
    said = re.fullmatch(  #223 (line in Coconut source)
        r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #224 (line in Coconut source)
    assert said is not None, TYPE_CHECKING or _coconut_assert_msg('said is not None', 'said', said)  #226 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #227 (line in Coconut source)
    assert ((_coconut.isinstance)(  #228 (line in Coconut source)
        raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))),  #229 (line in Coconut source)
        SystemExit))  #230 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #217 (line in Coconut source)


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
"""  #254 (line in Coconut source)


def test_fleet(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #257 (line in Coconut source)
    path = tmp_path / "fleet.dhall"  #258 (line in Coconut source)
    path.write_text(FLEET)  #259 (line in Coconut source)
    unIO(fleet.main(["Production", str(path)]))  #260 (line in Coconut source)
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
""".lstrip()  #277 (line in Coconut source)
    path.write_text(FLEET.replace('[ "db" ]', '[ "cache" ]'))  #278 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #279 (line in Coconut source)
    assert capsys.readouterr().err == "web needs cache, which isn't there\n"  #280 (line in Coconut source)
    path.write_text(FLEET.replace("replicas = 1\n", 'replicas = "1"\n'))  #281 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #282 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        "List elements should all have the same type\n\n{ replicas : - Text"  #284 (line in Coconut source)
        in capsys.readouterr().err)  #285 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Testing", str(path)]))), SystemExit)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fleet)  #257 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #290 (line in Coconut source)
    flag = tmp_path / "flag"  #291 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #292 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #293 (line in Coconut source)
    unIO(run)  #294 (line in Coconut source)
    first = capsys.readouterr()  #295 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", TYPE_CHECKING or _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #296 (line in Coconut source)
    # once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #298 (line in Coconut source)
    flag.touch()  #299 (line in Coconut source)
    unIO(run)  #300 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #290 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #304 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #305 (line in Coconut source)
        nothing  #306 (line in Coconut source)
        if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body  #307 (line in Coconut source)
        else Just("no link"))))),  #308 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])), (  #310 (line in Coconut source)
        W.get("/2"),  #312 (line in Coconut source)
        W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")), (  #313 (line in Coconut source)
        W.get("/links"),  #316 (line in Coconut source)
        W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #317 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #320 (line in Coconut source)
        W.ResponseMatcher(  #321 (line in Coconut source)
            201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #322 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400), (  #325 (line in Coconut source)
        W.postHtmlForm("/", [("url", "http://b"),]),  #327 (line in Coconut source)
        W.ResponseMatcher(302, [("Location", "/"),]))])  #328 (line in Coconut source)
@_coconut_lazy_annotated  #331 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #331 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get(  #332 (line in Coconut source)
        "/1"))  #333 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #335 (line in Coconut source)
    assert (  #336 (line in Coconut source)
        unIO(  #337 (line in Coconut source)
            withConnection(  #338 (line in Coconut source)
                ":memory:",  #339 (line in Coconut source)
                lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked))))  #340 (line in Coconut source)
        == ())  #343 (line in Coconut source)



@_coconut_tco  #347 (line in Coconut source)
def _seen(directory: str, session: T.Any) -> str:  #347 (line in Coconut source)
    """What the guestbook's page is after some requests."""  #348 (line in Coconut source)
    return _coconut_tail_call_of(unIO(guestbook.withGuestbook(directory, lambda acid:  #349 (line in Coconut source)
        ((bind)(guestbook.application(acid), _coconut_partial(W.runWaiSession, (seqM)(session, W.get("/"))))  #350 (line in Coconut source)
        ))).simpleBody.decode)()  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen)  #347 (line in Coconut source)


def test_expenses(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #354 (line in Coconut source)
    lines = [  #355 (line in Coconut source)
        "day,who,what,amount", "2027-01-03,Ann,Train,90", "2027-01-03,Bo,Lunch,24.50",  #356 (line in Coconut source)
        "2027-01-04,Cleo,Hotel,210", "2027-01-05,Ann,Skis,60.5"]  #357 (line in Coconut source)
    (tmp_path / "trip.csv").write_text("\n".join(lines), encoding="utf-8")  #359 (line in Coconut source)
    csv, xlsx = str(tmp_path / "trip.csv"), str(tmp_path / "trip.xlsx")  #360 (line in Coconut source)
    unIO(withArgs([csv, xlsx], expenses.main()))  #361 (line in Coconut source)
    unIO(withArgs([xlsx,], expenses.main()))  #362 (line in Coconut source)
    assert capsys.readouterr().out == "Bo pays Cleo 81.67\nBo pays Ann 22.16\n"  #363 (line in Coconut source)
    book = toXlsx((tmp_path / "trip.xlsx").read_bytes())  #364 (line in Coconut source)
    assert [  #365 (line in Coconut source)
        f"{showGregorian(x.day)},{x.who},{x.what},{x.amount:g}"  #366 (line in Coconut source)
        for x in expenses.expenses_from(book)  #367 (line in Coconut source)
        ] == ["2027-01-03,Ann,Train,90", "2027-01-03,Bo,Lunch,24.5", *lines[3:]]  #368 (line in Coconut source)
    assert book.sheets[1][1].cells[3, 2].formula == simpleCellFormula(  #369 (line in Coconut source)
        "SUMIF(Expenses!B:B,A3,Expenses!D:D)")  #370 (line in Coconut source)
    assert expenses.expenses_in(b"day,who,what,amount\nsoon,a,b,1") == Left(  #372 (line in Coconut source)
        "'soon' isn't a day, such as 2027-01-31")  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expenses)  #354 (line in Coconut source)


def test_guestbook(tmp_path: T.Any) -> None:  #377 (line in Coconut source)
    signing = lambda message, week: W.postHtmlForm("/", [  #378 (line in Coconut source)
        ("guest.name", "Ann"), ("guest.town", "Oslo"), ("guest.message", message),  #379 (line in Coconut source)
        ("guest.week", week)])  #380 (line in Coconut source)
    directory = str(tmp_path / "book")  #382 (line in Coconut source)
    first = _seen(directory, signing("I <3 it", "guest.week.2"))  #383 (line in Coconut source)
    assert "<blockquote><p>I &lt;3 it</p><cite>Ann, Oslo</cite></blockquote>" in first, TYPE_CHECKING or _coconut_assert_msg('"<blockquote><p>I &lt;3 it</p><cite>Ann, Oslo</cite></blockquote>" in first', 'first', first)  #384 (line in Coconut source)
    assert "digestive-functors-error" not in first, TYPE_CHECKING or _coconut_assert_msg('"digestive-functors-error" not in first', 'first', first)  #385 (line in Coconut source)
    wrong = (bind)(signing("Sell <b>pills</b>", "guest.week.0"),  #386 (line in Coconut source)
        (lambda r: pure(r.simpleBody.decode())))  #387 (line in Coconut source)
    refused = unIO(guestbook.withGuestbook(directory, lambda acid:  #389 (line in Coconut source)
        ((bind)(guestbook.application(acid), _coconut_partial(W.runWaiSession, wrong)))))  #390 (line in Coconut source)
    assert "Count again." in refused and "Sell &lt;b&gt;pills" in refused  #392 (line in Coconut source)
    again = _seen(directory, W.get("/"))  #393 (line in Coconut source)
    assert again.count("<blockquote>") == 1 and "Ann, Oslo" in again  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guestbook)  #377 (line in Coconut source)


def test_old_guestbook_entries() -> None:  #397 (line in Coconut source)
    old = safePut(guestbook.Entry_v1("Ann", "Hi"))  #398 (line in Coconut source)
    assert runGet(safeGet(guestbook.Entry), runPut(old)) == Right(  #399 (line in Coconut source)
        guestbook.Entry("Ann", nothing, "Hi"))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_old_guestbook_entries)  #397 (line in Coconut source)


def test_todo() -> None:  #404 (line in Coconut source)
    commands = [  #405 (line in Coconut source)
        ["add", "Write a server"],  #406 (line in Coconut source)
        ["add", "Write a client"],  #407 (line in Coconut source)
        ["done", "1"],  #408 (line in Coconut source)
        ["list",],  #409 (line in Coconut source)
        ["list", "all"],  #410 (line in Coconut source)
        ["done", "7"],  #411 (line in Coconut source)
        ["what",]]  #412 (line in Coconut source)
    answers = unIO(withApplication(  #414 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #415 (line in Coconut source)
        lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #416 (line in Coconut source)
    assert answers[:5] == [  #418 (line in Coconut source)
        "1. [ ] Write a server",  #419 (line in Coconut source)
        "2. [ ] Write a client",  #420 (line in Coconut source)
        "Done",  #421 (line in Coconut source)
        "2. [ ] Write a client",  #422 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #423 (line in Coconut source)
    assert "404" in answers[5], TYPE_CHECKING or _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #425 (line in Coconut source)
    assert answers[6].startswith("Usage")  #426 (line in Coconut source)
    assert list(todo.document.paths) == ["/items", "/items/{id}"]  #427 (line in Coconut source)
    assert unIO(withApplication(  #428 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #429 (line in Coconut source)
        lambda port: httpBS(parseRequest_(f"http://localhost:{port}/openapi.json"))  #430 (line in Coconut source)
        )).responseBody == encode(todo.document)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #404 (line in Coconut source)


@do  #434 (line in Coconut source)
@_coconut_lazy_annotated  #435 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #435 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #436 (line in Coconut source)

    @do  #438 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #439 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #439 (line in Coconut source)
        await sendTextData(a, "ann")  #440 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #441 (line in Coconut source)

        @do  #443 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #444 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #444 (line in Coconut source)
            await sendTextData(b, "ann")  #445 (line in Coconut source)
            taken = await receive(b)  #446 (line in Coconut source)
            await sendTextData(b, "bob")  #447 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #448 (line in Coconut source)
            joined = await receive(a)  #449 (line in Coconut source)
            await sendTextData(a, "hi")  #450 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #451 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #453 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #454 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #456 (line in Coconut source)



def test_chat() -> None:  #459 (line in Coconut source)
    port, sock = unIO(openFreePort())  #460 (line in Coconut source)
    sock.close()  #461 (line in Coconut source)
    room = unIO(chat.newRoom)  #462 (line in Coconut source)
    said = unIO(  #463 (line in Coconut source)
        withAsync(  #464 (line in Coconut source)
            runServer("127.0.0.1", port, _coconut_partial(chat.app, room)),  #465 (line in Coconut source)
            lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #466 (line in Coconut source)
    assert said == [  #469 (line in Coconut source)
        "Here: ann",  #470 (line in Coconut source)
        "ann joined",  #471 (line in Coconut source)
        "There's already a ann here",  #472 (line in Coconut source)
        "Here: ann, bob",  #473 (line in Coconut source)
        "bob joined",  #474 (line in Coconut source)
        "bob joined",  #475 (line in Coconut source)
        "ann: hi",  #476 (line in Coconut source)
        "ann: hi", "bob left"]  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #459 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #481 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #482 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #483 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #484 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #485 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #487 (line in Coconut source)
        """Which pages it wrote."""  #488 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #489 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #490 (line in Coconut source)
        return {  #491 (line in Coconut source)
            name  #492 (line in Coconut source)
            for name in _public()  #493 (line in Coconut source)
            if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #494 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #487 (line in Coconut source)


    @_coconut_tco  #497 (line in Coconut source)
    def _public() -> T.List[str]:  #497 (line in Coconut source)
        if os.path.exists("public"):  #498 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #498 (line in Coconut source)
        return []  #498 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #497 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #501 (line in Coconut source)
    assert (  #502 (line in Coconut source)
        read("public/one.html")  #503 (line in Coconut source)
        == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n")  #504 (line in Coconut source)
    assert read("public/index.html") == (  #506 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #507 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #508 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #510 (line in Coconut source)
    first = built()  #511 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #512 (line in Coconut source)
    second = built()  #513 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #514 (line in Coconut source)
    third = built()  #515 (line in Coconut source)
    write("pages/three.md", "# Third")  #516 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #517 (line in Coconut source)
        {"one.html"},  #518 (line in Coconut source)
        {"one.html", "index.html"},  #519 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #520 (line in Coconut source)
        {"three.html", "index.html"},  #521 (line in Coconut source)
        set()]  #522 (line in Coconut source)
    build(site.rules(), "clean")  #524 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #481 (line in Coconut source)


def test_board() -> None:  #528 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #529 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #530 (line in Coconut source)
    end = press(  #531 (line in Coconut source)
        app,  #532 (line in Coconut source)
        start,  #533 (line in Coconut source)
        KDown(),  #534 (line in Coconut source)
        ">",  #535 (line in Coconut source)
        ">",  #536 (line in Coconut source)
        "a",  #537 (line in Coconut source)
        *"rest",  #538 (line in Coconut source)
        KEnter(),  #539 (line in Coconut source)
        "\t",  #540 (line in Coconut source)
        "a",  #541 (line in Coconut source)
        *"no",  #542 (line in Coconut source)
        KEsc(),  #543 (line in Coconut source)
        "?",  #544 (line in Coconut source)
        "d",  #545 (line in Coconut source)
        "q")  #546 (line in Coconut source)
    assert board.tasksOf(end) == {  #548 (line in Coconut source)
        "To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #549 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #551 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #528 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #555 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #556 (line in Coconut source)
    main = withArgs(  #557 (line in Coconut source)
        [str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #558 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(main)), SystemExit)  #560 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #555 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #564 (line in Coconut source)
    database = str(tmp_path / "library.db")  #565 (line in Coconut source)

    @_coconut_tco  #567 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #567 (line in Coconut source)
        """What a command writes, or its error."""  #568 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #569 (line in Coconut source)
        out, err = capsys.readouterr()  #570 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #571 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #567 (line in Coconut source)


    assert (  #573 (line in Coconut source)
        [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")]  #574 (line in Coconut source)
        == [[], []])  #575 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #577 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #578 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #579 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #580 (line in Coconut source)
    listed = said("books")  #581 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", TYPE_CHECKING or _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #582 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #583 (line in Coconut source)
    assert said("late") == []  #584 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [  #585 (line in Coconut source)
        [], ["Emma isn't lent to anyone",]]  #586 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #588 (line in Coconut source)
    long_ago = unIO(  #589 (line in Coconut source)
        runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #590 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #564 (line in Coconut source)


@pytest.mark.skipif(not can_run, reason="there's no PostgreSQL server")  #595 (line in Coconut source)
@_coconut_lazy_annotated  #596 (line in Coconut source)
def test_tasks(capsys: pytest.CaptureFixture[str]) -> None:  #596 (line in Coconut source)
    with PostgresServer() as server:  #597 (line in Coconut source)
        @_coconut_tco  #598 (line in Coconut source)
        def said(*args: str) -> T.List[str]:  #598 (line in Coconut source)
            unIO(withArgs([server.connstr, *args], tasks.main))  #599 (line in Coconut source)
            return _coconut_tail_call_of(capsys.readouterr().out.splitlines)()  #600 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #598 (line in Coconut source)


        consume(  #602 (line in Coconut source)
            (said("add", "total", encode({"numbers": [1, n]}).decode()) for n in range(20)))  #603 (line in Coconut source)
        said("add", "greet", '{"name": "Ann"}')  #605 (line in Coconut source)
        said("add", "total", '{"name": "Bob"}')  #606 (line in Coconut source)
        assert said("about", "name") == [  #607 (line in Coconut source)
            'greet {"name":"Ann"}: waiting', 'total {"name":"Bob"}: waiting']  #608 (line in Coconut source)
        # (one task fails, and is tried three times)
        assert said("work", "4") == ["did 24 tasks",]  #611 (line in Coconut source)
        listed = said("list")  #612 (line in Coconut source)
        assert listed[:20] == [  #613 (line in Coconut source)
            f'total {{"numbers":[1,{n}]}}: {n + 1}' for n in range(20)]  #614 (line in Coconut source)
        assert listed[20:] == [  #616 (line in Coconut source)
            'greet {"name":"Ann"}: "Hello, Ann!"', 'total {"name":"Bob"}: failed 3 times']  #617 (line in Coconut source)



def test_blog(capsys: pytest.CaptureFixture[str]) -> None:  #621 (line in Coconut source)
    unIO(blog.main)  #622 (line in Coconut source)
    page, stats = capsys.readouterr()  #623 (line in Coconut source)
    assert "<h2>Applicative functors</h2>" in page and "<h2>Sourdough</h2>" not in page  #624 (line in Coconut source)
    assert "<li>Folding (4)</li>" in page and "<li>haskell (3)</li>" in page  #625 (line in Coconut source)
    # everything that's needed is fetched in three rounds, and nothing is fetched twice
    rounds = stats.splitlines()  #627 (line in Coconut source)
    assert [line.split(" - ")[1].split(" (")[0] for line in rounds] == [  #628 (line in Coconut source)
        "BlogReq: 1 fetches", "BlogReq: 10 fetches", "BlogReq: 3 fetches"]  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blog)  #621 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #633 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #634 (line in Coconut source)
    assert (  #635 (line in Coconut source)
        len(pictures) == 10  #636 (line in Coconut source)
        and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)})  #637 (line in Coconut source)
    # each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #640 (line in Coconut source)
    path = tmp_path / "balls.gif"  #641 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #642 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #643 (line in Coconut source)
    if TYPE_CHECKING:  #643 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #643 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #643 (line in Coconut source)
        problem = _coconut.unmatched  #643 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #643 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #643 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #643 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #643 (line in Coconut source)
            _coconut_case_match_check_1 = True  #643 (line in Coconut source)
    if _coconut_case_match_check_1:  #643 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #643 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #643 (line in Coconut source)
        pytest.fail(problem)  #644 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #645 (line in Coconut source)
        if TYPE_CHECKING:  #645 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #645 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut.unmatched  #645 (line in Coconut source)
            writes = _coconut.unmatched  #645 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #645 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #645 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #645 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #645 (line in Coconut source)
                _coconut_case_match_check_1 = True  #645 (line in Coconut source)
        if _coconut_case_match_check_1:  #645 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #645 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #645 (line in Coconut source)
            unIO(writes)  #646 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #642 (line in Coconut source)
        if TYPE_CHECKING:  #642 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #642 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #642 (line in Coconut source)
                _coconut.match_already_handled()  #642 (line in Coconut source)
            else:  #642 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #642 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #642 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #647 (line in Coconut source)
    # a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #649 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #633 (line in Coconut source)


def test_snake(tmp_path: T.Any) -> None:  #653 (line in Coconut source)
    games = snake.played(seed=1, moves=150)  #654 (line in Coconut source)
    assert len(games) == 150 and len(games[-1].snake) > 8  #655 (line in Coconut source)
    assert all((len(set(x.snake)) == len(x.snake) for x in games))  #656 (line in Coconut source)
    # it can't turn back, and the wall ends the game
    start = games[0]._replace(  #658 (line in Coconut source)
        food=(-9, -9), way=(1, 0), next_way=(1, 0), snake=[(0, 0), (-1, 0)])  #659 (line in Coconut source)

    @_coconut_tco  #662 (line in Coconut source)
    def pressed(key: T.Any, game: T.Any) -> T.Any:  #662 (line in Coconut source)
        return _coconut_tail_call_of(snake.handle)(EventKey(Special(key), Down(), Modifiers(), (0, 0)), game)  #663 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pressed, None, lambda: {"T": lambda: T})  #662 (line in Coconut source)


    assert pressed(KeyLeft(), start) == start  #665 (line in Coconut source)
    up = _coconut_iter_getitem(iterate(_coconut_partial(snake.step, 0), pressed(KeyUp(), start)), 12)  #666 (line in Coconut source)
    assert up.isOver and up.snake == [(0, 10), (0, 9)]  #667 (line in Coconut source)
    assert (  #668 (line in Coconut source)
        len(pressed(KeySpace(), up).snake) == 3 and pressed(KeySpace(), start) == start)  #669 (line in Coconut source)
    img = pictureToImage((480, 500), white, snake.drawn(up))  #671 (line in Coconut source)
    assert pixelAt(img, 240, 50)[:3] == (128, 128, 128)  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_snake)  #653 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #675 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def drawn(name: str) -> str:  #676 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #677 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #678 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)("utf-8")  #679 (line in Coconut source)

    # 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #676 (line in Coconut source)


    tree = drawn("tree")  #682 (line in Coconut source)
    assert (  #683 (line in Coconut source)
        tree.count("<text") == 11  #684 (line in Coconut source)
        and tree.count("<path") == 11 + 10 * 3  #685 (line in Coconut source)
        and ">5 2 8 1 9 3<" in tree)  #686 (line in Coconut source)
    # 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #675 (line in Coconut source)


def test_essays(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #692 (line in Coconut source)
    (tmp_path / "2024-05-01-on-tea.md").write_text(  #693 (line in Coconut source)
        "---\ntitle: On tea\ntags: drinks, good habits\n---\nIt's *hot*.\n\n<!--more-->\n\nVery.\n")  #694 (line in Coconut source)
    (tmp_path / "2024-06-02-on-rain.md").write_text(  #696 (line in Coconut source)
        "---\ntitle: On rain\n---\nIt's wet. See [tea](/2024-05-01-on-tea.html).\n")  #697 (line in Coconut source)

    def said(*args: str) -> str:  #700 (line in Coconut source)
        ended = raised(lambda: unIO(withArgs([str(tmp_path), *args], essays.main)))  #701 (line in Coconut source)
        out = capsys.readouterr().out  #702 (line in Coconut source)
        assert (_coconut.isinstance)(ended, SystemExit) and ended.code in (0, None), out  #703 (line in Coconut source)
        return out  #704 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str})  #700 (line in Coconut source)


    made = lambda name: (tmp_path / "_site" / name).read_text("utf-8")  #706 (line in Coconut source)
    said("build")  #707 (line in Coconut source)
    assert "<p>It’s <em>hot</em>.</p>" in made("2024-05-01-on-tea.html")  #708 (line in Coconut source)
    assert 'May 1, 2024, about <a title="' in made("2024-05-01-on-tea.html")  #709 (line in Coconut source)
    assert '<p class="about">June 2, 2024</p>' in made("2024-06-02-on-rain.html")  #710 (line in Coconut source)
    index = made("index.html")  #711 (line in Coconut source)
    assert (  #712 (line in Coconut source)
        index.index("On rain") < index.index("On tea") < index.index("good habits (1)"))  #713 (line in Coconut source)
    topic = made("topics/good-habits.html")  #715 (line in Coconut source)
    assert (  #716 (line in Coconut source)
        '<a href="../2024-05-01-on-tea.html">On tea</a>' in topic  #717 (line in Coconut source)
        and "On rain" not in topic)  #718 (line in Coconut source)
    assert "hot" in made("feed.xml") and "Very" not in made("feed.xml")  #720 (line in Coconut source)
    assert "max-width" in made("style.css")  #721 (line in Coconut source)
    said("check", "--internal-links")  #722 (line in Coconut source)
    assert "updated" not in said("build")  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_essays)  #692 (line in Coconut source)


def test_imports(tmp_path: T.Any) -> None:  #726 (line in Coconut source)
    package = tmp_path / "shop"  #727 (line in Coconut source)
    (package / "pages").mkdir(parents=True)  #728 (line in Coconut source)
    codes = {  #729 (line in Coconut source)
        "__init__.py": "from .pages import home\n",  #730 (line in Coconut source)
        "money.py": "import json\n",  #731 (line in Coconut source)
        "stock.py": "from shop.money import price\n",  #732 (line in Coconut source)
        "pages/__init__.py": "",  #733 (line in Coconut source)
        "pages/home.py": "from .. import stock\nfrom ..money import price\n"}  #734 (line in Coconut source)
    consume(((package / name).write_text(code) for name, code in codes.items()))  #736 (line in Coconut source)
    output = tmp_path / "shop.gv"  #737 (line in Coconut source)
    unIO(withArgs([str(package), str(output)], imports.main()))  #738 (line in Coconut source)
    edges = [  #739 (line in Coconut source)
        line.strip().split(" [")[0]  #740 (line in Coconut source)
        for line in output.read_text("utf-8").splitlines()  #741 (line in Coconut source)
        if "->" in line]  #742 (line in Coconut source)
    assert edges == [  #744 (line in Coconut source)
        "shop -> \"shop.pages.home\";",  #745 (line in Coconut source)
        "\"shop.pages.home\" -> \"shop.stock\";",  #746 (line in Coconut source)
        "\"shop.stock\" -> \"shop.money\";"]  #747 (line in Coconut source)
    assert "subgraph \"cluster_shop.pages\"" in output.read_text("utf-8")  #749 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(withArgs([], imports.main()))), SystemExit)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_imports)  #726 (line in Coconut source)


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
"""  #763 (line in Coconut source)


def test_sudoku(tmp_path, capsys) -> None:  #766 (line in Coconut source)
    puzzle = tmp_path / "puzzle.txt"  #767 (line in Coconut source)
    puzzle.write_text(_SUDOKU)  #768 (line in Coconut source)
    unIO(withArgs([str(puzzle),], sudoku.main()))  #769 (line in Coconut source)
    drawn = capsys.readouterr().out  #770 (line in Coconut source)
    assert drawn.startswith("5 3 4 | 6 7 8 | 9 1 2\n") and "only solution" not in drawn  #771 (line in Coconut source)
    solved = sudoku.parse(drawn)  #772 (line in Coconut source)
    digits = set(range(1, 10))  #773 (line in Coconut source)
    assert solved is not None and all((set(row) == digits for row in solved))  #774 (line in Coconut source)
    assert all((set(column) == digits for column in zip(*solved)))  #775 (line in Coconut source)
    assert all(  #776 (line in Coconut source)
        (a in (0, b) for row, given in zip(solved, ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (sudoku.parse(_SUDOKU),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(sudoku.parse(_SUDOKU))))  #777 (line in Coconut source)
        for b, a in zip(row, given)))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudoku)  #766 (line in Coconut source)


_PEOPLE = """
Ana 4 !sat !sun ?mon-early
Ben 5 ?fri-late
Cleo 6 !mon ?sun
Dev 5 !wed-late ?sat-late
Eli 5 ?mon !tue-early
Fay 6 !thu ?sat ?sun
"""  #789 (line in Coconut source)


def test_rota(tmp_path, capsys) -> None:  #792 (line in Coconut source)
    people = tmp_path / "people.txt"  #793 (line in Coconut source)
    people.write_text(_PEOPLE)  #794 (line in Coconut source)
    unIO(withArgs([str(people),], rota.main()))  #795 (line in Coconut source)
    _, *days, _, wishes = capsys.readouterr().out.splitlines()  #796 (line in Coconut source)
    assert wishes == "Nobody has a shift that they'd rather not have.", TYPE_CHECKING or _coconut_assert_msg('wishes == "Nobody has a shift that they\'d rather not have."', 'wishes', wishes)  #797 (line in Coconut source)
    shifts = [re.findall(r"\w+, \w+", day) for day in days]  #798 (line in Coconut source)
    assert [len(x) for x in shifts] == [2,] * 7  #799 (line in Coconut source)
    counted = [  #800 (line in Coconut source)
        " ".join(sum(shifts, [])).count(x)  #801 (line in Coconut source)
        for x in ("Ana", "Ben", "Cleo", "Dev", "Eli", "Fay")]  #802 (line in Coconut source)
    assert sum(counted) == 28 and max(counted) - min(counted) == 1  #804 (line in Coconut source)
    assert (  #805 (line in Coconut source)
        "Ana" not in days[5] + days[6] and "Cleo" not in days[0] and "Fay" not in days[3])  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rota)  #792 (line in Coconut source)


def test_rotas_that_arent() -> None:  #810 (line in Coconut source)
    assert rota.parse("Ana 4 sat") is None and rota.parse("Ana") is None  #811 (line in Coconut source)
    few = ([] if (__coconut_none_coalesce_0__ := rota.parse("Ana 9 !sat-late\nBen 9")) is None else __coconut_none_coalesce_0__)  #812 (line in Coconut source)
    answer = unIO(rota.report(few))  #813 (line in Coconut source)
    assert answer.startswith("There's no such rota")  #814 (line in Coconut source)
    assert "sat-late needs 2 people" in answer or "Ana's limit is 9" in answer  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rotas_that_arent)  #810 (line in Coconut source)


_ORDERS = """day,region,product,price,amount
2026-01-02,north,tea,4.5,3
2026-01-02,south,coffee,,2
2026-01-03,south,coffee,6,1
2026-01-03,north,cake,3.25,10
2026-01-04,south,tea,5,4
2026-01-05,east,coffee,7,8
"""  #825 (line in Coconut source)


def test_orders(tmp_path, capsys) -> None:  #828 (line in Coconut source)
    path = tmp_path / "orders.csv"  #829 (line in Coconut source)
    path.write_text(_ORDERS)  #830 (line in Coconut source)
    unIO(withArgs([str(path),], orders.main()))  #831 (line in Coconut source)
    drawn = capsys.readouterr().out  #832 (line in Coconut source)
    # (the coffee without a price costs 6.5, between the others)
    assert "coffee  | 11   | 75.00  | 53%" in drawn, TYPE_CHECKING or _coconut_assert_msg('"coffee  | 11   | 75.00  | 53%" in drawn', 'drawn', drawn)  #834 (line in Coconut source)
    assert "north  | cake    | 32.50" in drawn and "sum(earned) by product" in drawn  #835 (line in Coconut source)
    path.write_text("day,region\n2026-01-02,north\n")  #836 (line in Coconut source)
    assert raised(lambda: unIO(withArgs([str(path),], orders.main()))) is not None  #837 (line in Coconut source)
    assert "no column for amount, price, product" in capsys.readouterr().err  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_orders)  #828 (line in Coconut source)


def test_sudokus_that_arent() -> None:  #841 (line in Coconut source)
    assert sudoku.parse("123") is None  #842 (line in Coconut source)
    empty = [[0,] * 9 for _ in range(9)]  #843 (line in Coconut source)
    assert "This isn't the only solution" in unIO(sudoku.report(empty))  #844 (line in Coconut source)
    twice = [[1, 1] + [0,] * 7,] + empty[1:]  #845 (line in Coconut source)
    assert unIO(sudoku.report(twice)) == "There's no solution.\n"  #846 (line in Coconut source)


# A worker whose first text is its last:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudokus_that_arent)  #841 (line in Coconut source)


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
"""  #862 (line in Coconut source)


@pytest.mark.parametrize("dying", [0, 1, 2])  #865 (line in Coconut source)
@_coconut_lazy_annotated  #866 (line in Coconut source)
def test_counting(dying: int) -> None:  #866 (line in Coconut source)
    texts = ["a b", "b c", "c d e", "a", ""] * 3  #867 (line in Coconut source)
    started: T.List[T.Any] = []  #868 (line in Coconut source)

    def start(there: T.Any) -> T.Any:  #870 (line in Coconut source)
        address = there.nodeAddress.endPointAddressToByteString.decode()  #871 (line in Coconut source)
        started.append(subprocess.Popen([sys.executable, "-c", _DYING, address] if len(started) < dying else [sys.executable, "-m", "prelude.examples.counting", "--worker", address]))  # NOQA (what the test records)  #872 (line in Coconut source)
        return started  #876 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T})  #870 (line in Coconut source)


    counts = unIO(counting.with_node(counting.master(  #878 (line in Coconut source)
        dying + 1, texts, lambda there: IO(lambda: start(there)))))  #879 (line in Coconut source)
    assert counts == {"a": 6, "b": 6, "c": 6, "d": 3, "e": 3}  #881 (line in Coconut source)
    assert sorted((program.wait(timeout=60) for program in started)) == [0,] + [1,] * dying  #882 (line in Coconut source)



def test_theater() -> None:  #885 (line in Coconut source)
    names = ["Ada", "Alan", "Grace", "Kurt", "Emmy", "Haskell"]  #886 (line in Coconut source)
    papers, repairs = unIO(theater.on_a_node(theater.evening(5, names)))  #887 (line in Coconut source)
    tickets = [paper for paper in papers if paper.startswith("[")]  #888 (line in Coconut source)
    assert sorted((paper.rstrip(" ]")[-1] for paper in tickets)) == [*"12345",]  #889 (line in Coconut source)
    assert sum((paper.endswith("goes home: sold out") for paper in papers)) == 1  #890 (line in Coconut source)
    # (two tickets each time)
    assert repairs == 2, TYPE_CHECKING or _coconut_assert_msg('repairs == 2', 'repairs', repairs)  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_theater)  #885 (line in Coconut source)


def test_recipes() -> None:  #895 (line in Coconut source)
    @_coconut_tco  #896 (line in Coconut source)
    def seen(path: str) -> str:  #896 (line in Coconut source)
        return _coconut_tail_call_of(unIO(  #896 (line in Coconut source)
            (bind)(recipes.application(), _coconut_partial(W.runWaiSession, W.get(path)))  #897 (line in Coconut source)
            ).simpleBody.decode)()  #898 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen, None, lambda: {"str": lambda: str})  #896 (line in Coconut source)


    assert '<li><a href="/recipe/pancakes/2">Pancakes</a>' in seen("/")  #900 (line in Coconut source)
    page = seen("/recipe/pancakes/4")  #901 (line in Coconut source)
    assert '<td class="amount">300 g</td>' in page and "(or &lt; 3)" in page  #902 (line in Coconut source)
    assert '<a class="chosen" href="/recipe/pancakes/4">4</a>' in page, TYPE_CHECKING or _coconut_assert_msg('\'<a class="chosen" href="/recipe/pancakes/4">4</a>\' in page', 'page', page)  #903 (line in Coconut source)
    assert '<link rel="stylesheet" href="/style.css">' in page, TYPE_CHECKING or _coconut_assert_msg('\'<link rel="stylesheet" href="/style.css">\' in page', 'page', page)  #904 (line in Coconut source)
    assert seen("/recipe/pizza/4") == seen("/recipe/soup/0") == seen("/nothing")  #905 (line in Coconut source)
    style = seen("/style.css")  #906 (line in Coconut source)
    assert "nav a.chosen,p a.chosen{font-weight:bold}" in style, TYPE_CHECKING or _coconut_assert_msg('"nav a.chosen,p a.chosen{font-weight:bold}" in style', 'style', style)  #907 (line in Coconut source)
    assert "nav a,p a{padding:0 0.5em;border:1px solid #000;border-radius:4px}" in style, TYPE_CHECKING or _coconut_assert_msg('"nav a,p a{padding:0 0.5em;border:1px solid #000;border-radius:4px}" in style', 'style', style)  #908 (line in Coconut source)
    assert 'classList.toggle("done")' in seen("/script.js")  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recipes)  #895 (line in Coconut source)


def test_logo(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #912 (line in Coconut source)
    squares = logo.draw(  #913 (line in Coconut source)
        "repeat 4 [forward 10 right 90]  penup forward 5 pendown color red back 2")  #914 (line in Coconut source)
    assert (isinstance)(squares, Right) and len(squares.x) == 5  #916 (line in Coconut source)
    assert [line.color for line in squares.x] == ["black",] * 4 + ["red",]  #917 (line in Coconut source)
    last = squares.x[-1]  #918 (line in Coconut source)
    assert (*last.start, *last.end) == pytest.approx((5, 0, 3, 0))  #919 (line in Coconut source)
    assert [  #920 (line in Coconut source)
        logo.draw(text).x  #921 (line in Coconut source)
        for text in ("hop", "forward :x", "right 1 / 0", "to f :x end f")  #922 (line in Coconut source)
        ] == [  #923 (line in Coconut source)
        "there's no procedure hop",  #924 (line in Coconut source)
        "there's no :x here",  #925 (line in Coconut source)
        "division by zero",  #926 (line in Coconut source)
        "f takes 1 arguments, not 0"]  #927 (line in Coconut source)
    source, target = tmp_path / "tree.logo", tmp_path / "tree.svg"  #929 (line in Coconut source)
    source.write_text(  #930 (line in Coconut source)
        (("" if (__coconut_none_coalesce_1__ := logo.__doc__) is None else __coconut_none_coalesce_1__)).split("for example,")[1].split("There are")[0],  #931 (line in Coconut source)
        encoding="utf-8")  #932 (line in Coconut source)
    unIO(logo.convert(str(source), str(target)))  #934 (line in Coconut source)
    assert capsys.readouterr().out == f"{target}: 2046 lines\n"  #935 (line in Coconut source)
    assert target.read_text(encoding="utf-8").count('stroke="green"') == 2046  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logo)  #912 (line in Coconut source)


def test_auction() -> None:  #939 (line in Coconut source)
    @do  #940 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #941 (line in Coconut source)
    async def sale(conn: T.Any) -> IO[T.Any]:  #941 (line in Coconut source)
        ask = _coconut_partial(nonStreaming, conn)  #942 (line in Coconut source)
        await ask(auction.sell, auction.Sale("clock", 0.5))  #943 (line in Coconut source)
        watcher = await async_(serverStreaming(  #944 (line in Coconut source)
            conn, auction.watch, auction.Thing("clock"), collect))  #945 (line in Coconut source)
        for_sale = _coconut_partial(auction.Offer, "clock")  #947 (line in Coconut source)
        results = await mapM(lambda offer: try_(ask(auction.bid, offer), GrpcException), [  #948 (line in Coconut source)
            for_sale("Ann", 5),  #949 (line in Coconut source)
            for_sale("Bo", 5),  #950 (line in Coconut source)
            for_sale("Bo", 7),  #951 (line in Coconut source)
            auction.Offer("vase", "Bo", 1)])  #952 (line in Coconut source)
        seen = await wait(watcher)  #954 (line in Coconut source)
        late = await try_(ask(auction.bid, for_sale("Ann", 9)), GrpcException)  #955 (line in Coconut source)
        return pure((results, seen, late))  #956 (line in Coconut source)


    @do  #958 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #959 (line in Coconut source)
    async def running(server: T.Any) -> IO[T.Any]:  #959 (line in Coconut source)
        port = await getServerPort(server)  #960 (line in Coconut source)
        return auction.ask(sale, port)  #961 (line in Coconut source)


    results, seen, late = unIO(auction.auction().__bind__(  #963 (line in Coconut source)
        lambda made: forkServer(defaultHTTP2Settings, auction.on_port(0), made, running)))  #964 (line in Coconut source)
    lot = _coconut_partial(auction.Lot, "clock")  #966 (line in Coconut source)
    message = (  #967 (line in Coconut source)
        lambda result: result.x.grpcErrorMessage.x if (isinstance)(result, Left) else result.x)  #968 (line in Coconut source)
    assert [message(result) for result in (*results, late)] == [  #970 (line in Coconut source)
        lot("Ann", 5),  #971 (line in Coconut source)
        "Ann bids 5 already",  #972 (line in Coconut source)
        lot("Bo", 7),  #973 (line in Coconut source)
        "nobody sells vase",  #974 (line in Coconut source)
        "Bo got it"]  #975 (line in Coconut source)
    # (whoever watches can miss some of the bids, but not the last)
    assert seen[-1] == lot("Bo", 7, True) and len(seen) == len(frozenset(seen))  #978 (line in Coconut source)
    assert auction.described(seen[-1]) == "clock: 7 from Bo, sold"  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auction)  #939 (line in Coconut source)


def test_auction_proto_file() -> None:  #982 (line in Coconut source)
    parsed = parseProto(auction.proto_file())  #983 (line in Coconut source)
    assert (isinstance)(parsed, Right)  #984 (line in Coconut source)
    assert "  rpc Watch (Thing) returns (stream Lot);\n" in auction.proto_file()  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auction_proto_file)  #982 (line in Coconut source)


SHAPES = r"""
-- | Shapes, and a few functions of lists.
module Shapes where

data Shape = Circle Double | Rect { width :: Double, height :: Double }
  deriving (Eq, Show, Ord)

data Tree a = Leaf | Node (Tree a) a (Tree a)

area :: Shape -> Double
area (Circle r) = 3 * r * r
area (Rect w h) = w * h

collatz :: Int -> [Int]
collatz 1 = [1]
collatz n
  | even n    = n : collatz (n `div` 2)
  | otherwise = n : collatz (3 * n + 1)

insert :: Ord a => a -> Tree a -> Tree a
insert x Leaf = Node Leaf x Leaf
insert x t@(Node l y r)
  | x < y     = Node (insert x l) y r
  | x > y     = Node l y (insert x r)
  | otherwise = t

toList' :: Tree a -> [a]
toList' Leaf = []
toList' (Node l x r) = toList' l ++ [x] ++ toList' r

sorted :: [Int] -> [Int]
sorted xs = toList' (foldr insert Leaf xs)

total :: [Shape] -> Double
total = sum . map area

quicksort :: [Int] -> [Int]
quicksort [] = []
quicksort (p:xs) = quicksort smaller ++ [p] ++ quicksort (filter (>= p) xs)
  where
    smaller = [x | x <- xs, x < p]

describe :: Maybe Int -> String
describe m = case m of
  Just n -> "it's " ++ show (negate n)
  Nothing -> "nothing"

sums :: [(Int, Int)] -> [Int]
sums ps = map (\(a, b) -> a + b) ps

power :: Int -> Int -> Int
power b n = (b ^ 2) ^ n - (n - 1) - 1

limited :: Int -> Int -> Int
limited most n = if n > most then most else n

small :: [Int]
small = map (limited 3) [1 .. 5]
"""  #1046 (line in Coconut source)


def test_translate(monkeypatch: pytest.MonkeyPatch) -> None:  #1049 (line in Coconut source)
    code = translate.translated(defaultParseMode, SHAPES)  #1050 (line in Coconut source)
    assert "    case(n if even(n)) = [n, *collatz(n // 2)]\n" in code, TYPE_CHECKING or _coconut_assert_msg('"    case(n if even(n)) = [n, *collatz(n // 2)]\\n" in code', 'code', code)  #1051 (line in Coconut source)
    assert "total: Shape[] -> float = sum .. map$(area)\n" in code, TYPE_CHECKING or _coconut_assert_msg('"total: Shape[] -> float = sum .. map$(area)\\n" in code', 'code', code)  #1052 (line in Coconut source)
    assert "case def insert[A]:\n    type(x: A, t: Tree[A]) -> Tree[A]\n" in code, TYPE_CHECKING or _coconut_assert_msg('"case def insert[A]:\\n    type(x: A, t: Tree[A]) -> Tree[A]\\n" in code', 'code', code)  #1053 (line in Coconut source)
    made = compiled(monkeypatch, code, "shapes")  #1054 (line in Coconut source)
    assert made["collatz"](6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]  #1055 (line in Coconut source)
    assert made["sorted"]([3, 1, 2, 1]) == [1, 2, 3]  #1056 (line in Coconut source)
    assert made["total"]([made["Circle"](1.0), made["Rect"](2.0, 3.0)]) == 9  #1057 (line in Coconut source)
    assert made["Circle"](2.0) < made["Rect"](1.0, 1.0)  #1058 (line in Coconut source)
    assert made["quicksort"]([3, 1, 2, 3]) == [1, 2, 3, 3]  #1059 (line in Coconut source)
    assert [made["describe"](m) for m in [Just(3), nothing]] == ["it's -3", "nothing"]  #1060 (line in Coconut source)
    assert made["sums"]([(1, 2), (3, 4)]) == [3, 7]  #1061 (line in Coconut source)
    assert made["power"](2, 3) == 61  #1062 (line in Coconut source)
    assert made["small"] == [1, 2, 3, 3, 3]  #1063 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_translate)  #1049 (line in Coconut source)


def test_translate_something_else(  #1066 (line in Coconut source)
    tmp_path: T.Any,  #1067 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #1068 (line in Coconut source)
    ) -> None:  #1069 (line in Coconut source)
    path = tmp_path / "Main.hs"  #1070 (line in Coconut source)
    path.write_text("x = 1\n\nmain = do\n  print x\n", encoding="utf-8")  #1071 (line in Coconut source)
    problem = raised(lambda: unIO(withArgs([str(path),], translate.main())))  #1072 (line in Coconut source)
    assert str(problem).endswith("Main.hs:3:8: can't translate do print x")  #1073 (line in Coconut source)
    path.write_text("x = 1\n", encoding="utf-8")  #1074 (line in Coconut source)
    unIO(withArgs([str(path),], translate.main()))  #1075 (line in Coconut source)
    assert capsys.readouterr().out.endswith("x = 1\n")  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_translate_something_else)  #1066 (line in Coconut source)


def test_heater(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #1079 (line in Coconut source)
    unIO(heater.main(["run", "90", "125", "90", "90", "90", "90"]))  #1080 (line in Coconut source)
    table = [line.split() for line in capsys.readouterr().out.splitlines()]  #1081 (line in Coconut source)
    assert table[0] == ["turn_on:", "turn_off:", "broken:"]  #1082 (line in Coconut source)
    assert [[x != "--" for x in line] for line in table[1:]] == [  #1083 (line in Coconut source)
        [True, False, False],  #1084 (line in Coconut source)
        [False, True, False],  #1085 (line in Coconut source)
        [True, False, False],  #1086 (line in Coconut source)
        *[[False, False, False],] * 2,  #1087 (line in Coconut source)
        [False, False, True]]  #1088 (line in Coconut source)
    unIO(heater.main(["prove",]))  #1090 (line in Coconut source)
    *proved, wrong = capsys.readouterr().out.splitlines()  #1091 (line in Coconut source)
    assert len(proved) == 4 and all((line.endswith(": always") for line in proved))  #1092 (line in Coconut source)
    assert wrong.startswith("always off: not in step 0 if sensor is ")  #1093 (line in Coconut source)
    unIO(heater.main(["compile", str(tmp_path)]))  #1094 (line in Coconut source)
    assert sorted((path.name for path in tmp_path.iterdir())) == [  #1095 (line in Coconut source)
        "heater.c", "heater.h", "heater_types.h"]  #1096 (line in Coconut source)
    unIO(heater.main([]))  #1098 (line in Coconut source)
    assert "turned into C" in capsys.readouterr().out  #1099 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heater)  #1079 (line in Coconut source)
