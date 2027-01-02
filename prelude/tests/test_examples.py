#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c5c90e9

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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import io  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import re  #5 (line in Coconut source)
import shutil  #6 (line in Coconut source)
import subprocess  #7 (line in Coconut source)
import sys  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from itertools import islice  #10 (line in Coconut source)
from itertools import repeat  #10 (line in Coconut source)

import pytest  #12 (line in Coconut source)

from prelude import IO  #14 (line in Coconut source)
from prelude import Just  #14 (line in Coconut source)
from prelude import Left  #14 (line in Coconut source)
from prelude import Right  #14 (line in Coconut source)
from prelude import bind  #14 (line in Coconut source)
from prelude import either  #14 (line in Coconut source)
from prelude import error  #14 (line in Coconut source)
from prelude import mapM  #14 (line in Coconut source)
from prelude import nothing  #14 (line in Coconut source)
from prelude import pure  #14 (line in Coconut source)
from prelude import seqM  #14 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #15 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #15 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.Codec.Midi import importFile  #18 (line in Coconut source)
from prelude.Codec.Midi import Midi  #18 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #18 (line in Coconut source)
from prelude.Codec.Picture import decodeGifImages  #19 (line in Coconut source)
from prelude.Codec.Picture import LoopingForever  #19 (line in Coconut source)
from prelude.Codec.Picture import pixelAt  #19 (line in Coconut source)
from prelude.Codec.Picture import pixels  #19 (line in Coconut source)
from prelude.Codec.Picture import writeGifAnimation  #19 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #27 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #27 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #27 (line in Coconut source)
from prelude.Control.Exception import try_  #28 (line in Coconut source)
from prelude.examples import auction  #29 (line in Coconut source)
from prelude.examples import bank  #29 (line in Coconut source)
from prelude.examples import blog  #29 (line in Coconut source)
from prelude.examples import board  #29 (line in Coconut source)
from prelude.examples import bouncing  #29 (line in Coconut source)
from prelude.examples import bounds  #29 (line in Coconut source)
from prelude.examples import canon  #29 (line in Coconut source)
from prelude.examples import chat  #29 (line in Coconut source)
from prelude.examples import checks  #29 (line in Coconut source)
from prelude.examples import counting  #29 (line in Coconut source)
from prelude.examples import drawing  #29 (line in Coconut source)
from prelude.examples import essays  #29 (line in Coconut source)
from prelude.examples import expenses  #29 (line in Coconut source)
from prelude.examples import fleet  #29 (line in Coconut source)
from prelude.examples import gallery  #29 (line in Coconut source)
from prelude.examples import guestbook  #29 (line in Coconut source)
from prelude.examples import heater  #29 (line in Coconut source)
from prelude.examples import imports  #29 (line in Coconut source)
from prelude.examples import jobs  #29 (line in Coconut source)
from prelude.examples import language  #29 (line in Coconut source)
from prelude.examples import library  #29 (line in Coconut source)
from prelude.examples import links  #29 (line in Coconut source)
from prelude.examples import logo  #29 (line in Coconut source)
from prelude.examples import orders  #29 (line in Coconut source)
from prelude.examples import pendulum  #29 (line in Coconut source)
from prelude.examples import recipes  #29 (line in Coconut source)
from prelude.examples import rota  #29 (line in Coconut source)
from prelude.examples import site  #29 (line in Coconut source)
from prelude.examples import snake  #29 (line in Coconut source)
from prelude.examples import sudoku  #29 (line in Coconut source)
from prelude.examples import tasks  #29 (line in Coconut source)
from prelude.examples import theater  #29 (line in Coconut source)
from prelude.examples import todo  #29 (line in Coconut source)
from prelude.examples import translate  #29 (line in Coconut source)
from prelude.examples import transpile  #29 (line in Coconut source)
from prelude.examples import weather  #29 (line in Coconut source)
from prelude.Codec.Xlsx import simpleCellFormula  #67 (line in Coconut source)
from prelude.Codec.Xlsx import toXlsx  #67 (line in Coconut source)
from prelude.Language.Haskell.Exts import defaultParseMode  #68 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #69 (line in Coconut source)
from prelude.Data.Geometry.Polygon import insidePolygon  #70 (line in Coconut source)
from prelude.Euterpea import renderSF  #71 (line in Coconut source)
from prelude.Graphics.Gloss.Export import pictureToImage  #72 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Down  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import EventKey  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeyLeft  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeySpace  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeyUp  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Modifiers  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Special  #73 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import white  #73 (line in Coconut source)
from prelude.examples.report import main as report_main  #76 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #77 (line in Coconut source)
from prelude.Data.Time import showGregorian  #77 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #78 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #79 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #80 (line in Coconut source)
from prelude.FRP.Yampa import embed  #80 (line in Coconut source)
from prelude.System.Environment import withArgs  #81 (line in Coconut source)
from prelude.Data.Aeson import encode  #82 (line in Coconut source)
from prelude.Network.GRPC.Client import nonStreaming  #83 (line in Coconut source)
from prelude.Network.GRPC.Client import serverStreaming  #83 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcException  #84 (line in Coconut source)
from prelude.Network.GRPC.Common import defaultHTTP2Settings  #84 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import collect  #85 (line in Coconut source)
from prelude.Network.GRPC.Server import forkServer  #86 (line in Coconut source)
from prelude.Network.GRPC.Server import getServerPort  #86 (line in Coconut source)
from prelude.Network.HTTP.Simple import httpBS  #87 (line in Coconut source)
from prelude.Network.HTTP.Simple import parseRequest_  #87 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #88 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #88 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #92 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #92 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #92 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #92 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #92 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #99 (line in Coconut source)
from prelude.Data.SafeCopy import safeGet  #100 (line in Coconut source)
from prelude.Data.SafeCopy import safePut  #100 (line in Coconut source)
from prelude.Data.Serialize.Get import runGet  #101 (line in Coconut source)
from prelude.Data.Serialize.Put import runPut  #102 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #103 (line in Coconut source)
from prelude.Proto3.Suite.DotProto import parseProto  #104 (line in Coconut source)
from prelude.tests.brick_helpers import press  #105 (line in Coconut source)
from prelude.tests.helpers import compiled  #106 (line in Coconut source)
from prelude.tests.helpers import raised  #106 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #107 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #107 (line in Coconut source)
from prelude.tests.shake_helpers import build  #108 (line in Coconut source)
from prelude.tests.shake_helpers import read  #108 (line in Coconut source)
from prelude.tests.shake_helpers import write  #108 (line in Coconut source)


def test_language() -> None:  #111 (line in Coconut source)
    programs = [  #112 (line in Coconut source)
        "1 + 2 * 3",  #113 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #114 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #115 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #116 (line in Coconut source)
        "nope", "3 4", "1 + (\\x -> x)", "let in = 3 in 4", "1 +"]  #117 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #119 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #120 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #121 (line in Coconut source)
        "a function isn't a number",  #122 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #123 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #111 (line in Coconut source)


def test_language_lines(  #128 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #129 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #130 (line in Coconut source)
    ) -> None:  #131 (line in Coconut source)
    monkeypatch.setattr(  #132 (line in Coconut source)
        "sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #133 (line in Coconut source)
    unIO(language.interactive)  #135 (line in Coconut source)
    assert capsys.readouterr().out == (  #136 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #137 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #139 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #128 (line in Coconut source)


def test_jobs() -> None:  #143 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all([  #144 (line in Coconut source)
            jobs.Job("a", 1),  #146 (line in Coconut source)
            jobs.Job("b", 60000),  #147 (line in Coconut source)
            jobs.Job("c", 1, fails=True),  #148 (line in Coconut source)
            jobs.Job("d", 2)],  #149 (line in Coconut source)
        limit=1000))  #151 (line in Coconut source)
    assert reports == [  #153 (line in Coconut source)
        "a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #154 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #156 (line in Coconut source)
    assert finished == 2, TYPE_CHECKING or _coconut_assert_msg('finished == 2', 'finished', finished)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #143 (line in Coconut source)


def test_bank() -> None:  #160 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #160 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #164 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #165 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #166 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #167 (line in Coconut source)
    page = capsys.readouterr().out  #168 (line in Coconut source)
    assert (  #169 (line in Coconut source)
        "<title>Q1</title>" in page  #170 (line in Coconut source)
        and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page)  #171 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #173 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text("utf-8")  #174 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #175 (line in Coconut source)
    assert ((_coconut.isinstance)(  #176 (line in Coconut source)
        raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit))  #177 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #164 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #182 (line in Coconut source)
    days = tmp_path / "weather.csv"  #183 (line in Coconut source)
    days.write_text(  #184 (line in Coconut source)
        "day,low,high,rain\n"  #185 (line in Coconut source)
        + "".join([f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29)]))  #186 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #188 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #189 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text("utf-8"))  #190 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {  #191 (line in Coconut source)
        *texts}  #192 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #194 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #195 (line in Coconut source)
    assert ((_coconut.isinstance)(  #196 (line in Coconut source)
        raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit))  #197 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #182 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #202 (line in Coconut source)
    path = tmp_path / "canon.mid"  #203 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #204 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #205 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #206 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut.unmatched  #206 (line in Coconut source)
        tracks = _coconut.unmatched  #206 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #206 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #206 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #206 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi if TYPE_CHECKING or _coconut_type(Midi) is _coconut_type else _coconut_checkable(Midi)):  #206 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #206 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #206 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #206 (line in Coconut source)
    if _coconut_case_match_check_0:  #206 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #206 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
        notes = [  #207 (line in Coconut source)
            [(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)]  #208 (line in Coconut source)
            for track in tracks]  #209 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #211 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #212 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #213 (line in Coconut source)
    else:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
        other = _coconut_case_match_to_0  #214 (line in Coconut source)
        assert False, other  #215 (line in Coconut source)
    # as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #217 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #218 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #219 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #202 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #223 (line in Coconut source)
    unIO(  #224 (line in Coconut source)
        withArgs(  #225 (line in Coconut source)
            ["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #226 (line in Coconut source)
    said = re.fullmatch(  #229 (line in Coconut source)
        r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #230 (line in Coconut source)
    assert said is not None, TYPE_CHECKING or _coconut_assert_msg('said is not None', 'said', said)  #232 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #233 (line in Coconut source)
    assert ((_coconut.isinstance)(  #234 (line in Coconut source)
        raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))),  #235 (line in Coconut source)
        SystemExit))  #236 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #223 (line in Coconut source)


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
"""  #260 (line in Coconut source)


def test_fleet(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #263 (line in Coconut source)
    path = tmp_path / "fleet.dhall"  #264 (line in Coconut source)
    path.write_text(FLEET)  #265 (line in Coconut source)
    unIO(fleet.main(["Production", str(path)]))  #266 (line in Coconut source)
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
""".lstrip()  #283 (line in Coconut source)
    path.write_text(FLEET.replace('[ "db" ]', '[ "cache" ]'))  #284 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #285 (line in Coconut source)
    assert capsys.readouterr().err == "web needs cache, which isn't there\n"  #286 (line in Coconut source)
    path.write_text(FLEET.replace("replicas = 1\n", 'replicas = "1"\n'))  #287 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #288 (line in Coconut source)
    assert (  #289 (line in Coconut source)
        "List elements should all have the same type\n\n{ replicas : - Text"  #290 (line in Coconut source)
        in capsys.readouterr().err)  #291 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Testing", str(path)]))), SystemExit)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fleet)  #263 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #296 (line in Coconut source)
    flag = tmp_path / "flag"  #297 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #298 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #299 (line in Coconut source)
    unIO(run)  #300 (line in Coconut source)
    first = capsys.readouterr()  #301 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", TYPE_CHECKING or _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #302 (line in Coconut source)
    # once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #304 (line in Coconut source)
    flag.touch()  #305 (line in Coconut source)
    unIO(run)  #306 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #296 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #310 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #311 (line in Coconut source)
        nothing  #312 (line in Coconut source)
        if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body  #313 (line in Coconut source)
        else Just("no link"))))),  #314 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])), (  #316 (line in Coconut source)
        W.get("/2"),  #318 (line in Coconut source)
        W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")), (  #319 (line in Coconut source)
        W.get("/links"),  #322 (line in Coconut source)
        W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #323 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #326 (line in Coconut source)
        W.ResponseMatcher(  #327 (line in Coconut source)
            201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #328 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400), (  #331 (line in Coconut source)
        W.postHtmlForm("/", [("url", "http://b"),]),  #333 (line in Coconut source)
        W.ResponseMatcher(302, [("Location", "/"),]))])  #334 (line in Coconut source)
@_coconut_lazy_annotated  #337 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #337 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get(  #338 (line in Coconut source)
        "/1"))  #339 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #341 (line in Coconut source)
    assert (  #342 (line in Coconut source)
        unIO(  #343 (line in Coconut source)
            withConnection(  #344 (line in Coconut source)
                ":memory:",  #345 (line in Coconut source)
                lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked))))  #346 (line in Coconut source)
        == ())  #349 (line in Coconut source)



@_coconut_tco  #353 (line in Coconut source)
def _seen(directory: str, session: T.Any) -> str:  #353 (line in Coconut source)
    """What the guestbook's page is after some requests."""  #354 (line in Coconut source)
    return _coconut_tail_call_of(unIO(guestbook.withGuestbook(directory, lambda acid:  #355 (line in Coconut source)
        ((bind)(guestbook.application(acid), _coconut_partial(W.runWaiSession, (seqM)(session, W.get("/"))))  #356 (line in Coconut source)
        ))).simpleBody.decode)()  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen)  #353 (line in Coconut source)


def test_expenses(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #360 (line in Coconut source)
    lines = [  #361 (line in Coconut source)
        "day,who,what,amount", "2027-01-03,Ann,Train,90", "2027-01-03,Bo,Lunch,24.50",  #362 (line in Coconut source)
        "2027-01-04,Cleo,Hotel,210", "2027-01-05,Ann,Skis,60.5"]  #363 (line in Coconut source)
    (tmp_path / "trip.csv").write_text("\n".join(lines), encoding="utf-8")  #365 (line in Coconut source)
    csv, xlsx = str(tmp_path / "trip.csv"), str(tmp_path / "trip.xlsx")  #366 (line in Coconut source)
    unIO(withArgs([csv, xlsx], expenses.main()))  #367 (line in Coconut source)
    unIO(withArgs([xlsx,], expenses.main()))  #368 (line in Coconut source)
    assert capsys.readouterr().out == "Bo pays Cleo 81.67\nBo pays Ann 22.16\n"  #369 (line in Coconut source)
    book = toXlsx((tmp_path / "trip.xlsx").read_bytes())  #370 (line in Coconut source)
    assert [  #371 (line in Coconut source)
        f"{showGregorian(x.day)},{x.who},{x.what},{x.amount:g}"  #372 (line in Coconut source)
        for x in expenses.expenses_from(book)  #373 (line in Coconut source)
        ] == ["2027-01-03,Ann,Train,90", "2027-01-03,Bo,Lunch,24.5", *lines[3:]]  #374 (line in Coconut source)
    assert book.sheets[1][1].cells[3, 2].formula == simpleCellFormula(  #375 (line in Coconut source)
        "SUMIF(Expenses!B:B,A3,Expenses!D:D)")  #376 (line in Coconut source)
    assert expenses.expenses_in(b"day,who,what,amount\nsoon,a,b,1") == Left(  #378 (line in Coconut source)
        "'soon' isn't a day, such as 2027-01-31")  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expenses)  #360 (line in Coconut source)


def test_guestbook(tmp_path: T.Any) -> None:  #383 (line in Coconut source)
    signing = lambda message, week: W.postHtmlForm("/", [  #384 (line in Coconut source)
        ("guest.name", "Ann"), ("guest.town", "Oslo"), ("guest.message", message),  #385 (line in Coconut source)
        ("guest.week", week)])  #386 (line in Coconut source)
    directory = str(tmp_path / "book")  #388 (line in Coconut source)
    first = _seen(directory, signing("I <3 it", "guest.week.2"))  #389 (line in Coconut source)
    assert "<blockquote><p>I &lt;3 it</p><cite>Ann, Oslo</cite></blockquote>" in first, TYPE_CHECKING or _coconut_assert_msg('"<blockquote><p>I &lt;3 it</p><cite>Ann, Oslo</cite></blockquote>" in first', 'first', first)  #390 (line in Coconut source)
    assert "digestive-functors-error" not in first, TYPE_CHECKING or _coconut_assert_msg('"digestive-functors-error" not in first', 'first', first)  #391 (line in Coconut source)
    wrong = (bind)(signing("Sell <b>pills</b>", "guest.week.0"),  #392 (line in Coconut source)
        (lambda r: pure(r.simpleBody.decode())))  #393 (line in Coconut source)
    refused = unIO(guestbook.withGuestbook(directory, lambda acid:  #395 (line in Coconut source)
        ((bind)(guestbook.application(acid), _coconut_partial(W.runWaiSession, wrong)))))  #396 (line in Coconut source)
    assert "Count again." in refused and "Sell &lt;b&gt;pills" in refused  #398 (line in Coconut source)
    again = _seen(directory, W.get("/"))  #399 (line in Coconut source)
    assert again.count("<blockquote>") == 1 and "Ann, Oslo" in again  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guestbook)  #383 (line in Coconut source)


def test_old_guestbook_entries() -> None:  #403 (line in Coconut source)
    old = safePut(guestbook.Entry_v1("Ann", "Hi"))  #404 (line in Coconut source)
    assert runGet(safeGet(guestbook.Entry), runPut(old)) == Right(  #405 (line in Coconut source)
        guestbook.Entry("Ann", nothing, "Hi"))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_old_guestbook_entries)  #403 (line in Coconut source)


def test_todo() -> None:  #410 (line in Coconut source)
    commands = [  #411 (line in Coconut source)
        ["add", "Write a server"],  #412 (line in Coconut source)
        ["add", "Write a client"],  #413 (line in Coconut source)
        ["done", "1"],  #414 (line in Coconut source)
        ["list",],  #415 (line in Coconut source)
        ["list", "all"],  #416 (line in Coconut source)
        ["done", "7"],  #417 (line in Coconut source)
        ["what",]]  #418 (line in Coconut source)
    answers = unIO(withApplication(  #420 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #421 (line in Coconut source)
        lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #422 (line in Coconut source)
    assert answers[:5] == [  #424 (line in Coconut source)
        "1. [ ] Write a server",  #425 (line in Coconut source)
        "2. [ ] Write a client",  #426 (line in Coconut source)
        "Done",  #427 (line in Coconut source)
        "2. [ ] Write a client",  #428 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #429 (line in Coconut source)
    assert "404" in answers[5], TYPE_CHECKING or _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #431 (line in Coconut source)
    assert answers[6].startswith("Usage")  #432 (line in Coconut source)
    assert list(todo.document.paths) == ["/items", "/items/{id}"]  #433 (line in Coconut source)
    assert unIO(withApplication(  #434 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #435 (line in Coconut source)
        lambda port: httpBS(parseRequest_(f"http://localhost:{port}/openapi.json"))  #436 (line in Coconut source)
        )).responseBody == encode(todo.document)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #410 (line in Coconut source)


@do  #440 (line in Coconut source)
@_coconut_lazy_annotated  #441 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #441 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #442 (line in Coconut source)

    @do  #444 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #445 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #445 (line in Coconut source)
        await sendTextData(a, "ann")  #446 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #447 (line in Coconut source)

        @do  #449 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #450 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #450 (line in Coconut source)
            await sendTextData(b, "ann")  #451 (line in Coconut source)
            taken = await receive(b)  #452 (line in Coconut source)
            await sendTextData(b, "bob")  #453 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #454 (line in Coconut source)
            joined = await receive(a)  #455 (line in Coconut source)
            await sendTextData(a, "hi")  #456 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #457 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #459 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #460 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #462 (line in Coconut source)



def test_chat() -> None:  #465 (line in Coconut source)
    port, sock = unIO(openFreePort())  #466 (line in Coconut source)
    sock.close()  #467 (line in Coconut source)
    room = unIO(chat.newRoom)  #468 (line in Coconut source)
    said = unIO(  #469 (line in Coconut source)
        withAsync(  #470 (line in Coconut source)
            runServer("127.0.0.1", port, _coconut_partial(chat.app, room)),  #471 (line in Coconut source)
            lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #472 (line in Coconut source)
    assert said == [  #475 (line in Coconut source)
        "Here: ann",  #476 (line in Coconut source)
        "ann joined",  #477 (line in Coconut source)
        "There's already a ann here",  #478 (line in Coconut source)
        "Here: ann, bob",  #479 (line in Coconut source)
        "bob joined",  #480 (line in Coconut source)
        "bob joined",  #481 (line in Coconut source)
        "ann: hi",  #482 (line in Coconut source)
        "ann: hi", "bob left"]  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #465 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #487 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #488 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #489 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #490 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #491 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #493 (line in Coconut source)
        """Which pages it wrote."""  #494 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #495 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #496 (line in Coconut source)
        return {  #497 (line in Coconut source)
            name  #498 (line in Coconut source)
            for name in _public()  #499 (line in Coconut source)
            if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #500 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #493 (line in Coconut source)


    @_coconut_tco  #503 (line in Coconut source)
    def _public() -> T.List[str]:  #503 (line in Coconut source)
        if os.path.exists("public"):  #504 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #504 (line in Coconut source)
        return []  #504 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #503 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #507 (line in Coconut source)
    assert (  #508 (line in Coconut source)
        read("public/one.html")  #509 (line in Coconut source)
        == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n")  #510 (line in Coconut source)
    assert read("public/index.html") == (  #512 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #513 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #514 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #516 (line in Coconut source)
    first = built()  #517 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #518 (line in Coconut source)
    second = built()  #519 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #520 (line in Coconut source)
    third = built()  #521 (line in Coconut source)
    write("pages/three.md", "# Third")  #522 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #523 (line in Coconut source)
        {"one.html"},  #524 (line in Coconut source)
        {"one.html", "index.html"},  #525 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #526 (line in Coconut source)
        {"three.html", "index.html"},  #527 (line in Coconut source)
        set()]  #528 (line in Coconut source)
    build(site.rules(), "clean")  #530 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #487 (line in Coconut source)


def test_board() -> None:  #534 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #535 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #536 (line in Coconut source)
    end = press(  #537 (line in Coconut source)
        app,  #538 (line in Coconut source)
        start,  #539 (line in Coconut source)
        KDown(),  #540 (line in Coconut source)
        ">",  #541 (line in Coconut source)
        ">",  #542 (line in Coconut source)
        "a",  #543 (line in Coconut source)
        *"rest",  #544 (line in Coconut source)
        KEnter(),  #545 (line in Coconut source)
        "\t",  #546 (line in Coconut source)
        "a",  #547 (line in Coconut source)
        *"no",  #548 (line in Coconut source)
        KEsc(),  #549 (line in Coconut source)
        "?",  #550 (line in Coconut source)
        "d",  #551 (line in Coconut source)
        "q")  #552 (line in Coconut source)
    assert board.tasksOf(end) == {  #554 (line in Coconut source)
        "To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #555 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #557 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #534 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #561 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #562 (line in Coconut source)
    main = withArgs(  #563 (line in Coconut source)
        [str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #564 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(main)), SystemExit)  #566 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #561 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #570 (line in Coconut source)
    database = str(tmp_path / "library.db")  #571 (line in Coconut source)

    @_coconut_tco  #573 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #573 (line in Coconut source)
        """What a command writes, or its error."""  #574 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #575 (line in Coconut source)
        out, err = capsys.readouterr()  #576 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #577 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #573 (line in Coconut source)


    assert (  #579 (line in Coconut source)
        [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")]  #580 (line in Coconut source)
        == [[], []])  #581 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #583 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #584 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #585 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #586 (line in Coconut source)
    listed = said("books")  #587 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", TYPE_CHECKING or _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #588 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #589 (line in Coconut source)
    assert said("late") == []  #590 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [  #591 (line in Coconut source)
        [], ["Emma isn't lent to anyone",]]  #592 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #594 (line in Coconut source)
    long_ago = unIO(  #595 (line in Coconut source)
        runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #596 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #570 (line in Coconut source)


@pytest.mark.skipif(not can_run, reason="there's no PostgreSQL server")  #601 (line in Coconut source)
@_coconut_lazy_annotated  #602 (line in Coconut source)
def test_tasks(capsys: pytest.CaptureFixture[str]) -> None:  #602 (line in Coconut source)
    with PostgresServer() as server:  #603 (line in Coconut source)
        @_coconut_tco  #604 (line in Coconut source)
        def said(*args: str) -> T.List[str]:  #604 (line in Coconut source)
            unIO(withArgs([server.connstr, *args], tasks.main))  #605 (line in Coconut source)
            return _coconut_tail_call_of(capsys.readouterr().out.splitlines)()  #606 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #604 (line in Coconut source)


        consume(  #608 (line in Coconut source)
            (said("add", "total", encode({"numbers": [1, n]}).decode()) for n in range(20)))  #609 (line in Coconut source)
        said("add", "greet", '{"name": "Ann"}')  #611 (line in Coconut source)
        said("add", "total", '{"name": "Bob"}')  #612 (line in Coconut source)
        assert said("about", "name") == [  #613 (line in Coconut source)
            'greet {"name":"Ann"}: waiting', 'total {"name":"Bob"}: waiting']  #614 (line in Coconut source)
        # (one task fails, and is tried three times)
        assert said("work", "4") == ["did 24 tasks",]  #617 (line in Coconut source)
        listed = said("list")  #618 (line in Coconut source)
        assert listed[:20] == [  #619 (line in Coconut source)
            f'total {{"numbers":[1,{n}]}}: {n + 1}' for n in range(20)]  #620 (line in Coconut source)
        assert listed[20:] == [  #622 (line in Coconut source)
            'greet {"name":"Ann"}: "Hello, Ann!"', 'total {"name":"Bob"}: failed 3 times']  #623 (line in Coconut source)



def test_blog(capsys: pytest.CaptureFixture[str]) -> None:  #627 (line in Coconut source)
    unIO(blog.main)  #628 (line in Coconut source)
    page, stats = capsys.readouterr()  #629 (line in Coconut source)
    assert "<h2>Applicative functors</h2>" in page and "<h2>Sourdough</h2>" not in page  #630 (line in Coconut source)
    assert "<li>Folding (4)</li>" in page and "<li>haskell (3)</li>" in page  #631 (line in Coconut source)
    # everything that's needed is fetched in three rounds, and nothing is fetched twice
    rounds = stats.splitlines()  #633 (line in Coconut source)
    assert [line.split(" - ")[1].split(" (")[0] for line in rounds] == [  #634 (line in Coconut source)
        "BlogReq: 1 fetches", "BlogReq: 10 fetches", "BlogReq: 3 fetches"]  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blog)  #627 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #639 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #640 (line in Coconut source)
    assert (  #641 (line in Coconut source)
        len(pictures) == 10  #642 (line in Coconut source)
        and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)})  #643 (line in Coconut source)
    # each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #646 (line in Coconut source)
    path = tmp_path / "balls.gif"  #647 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #648 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #649 (line in Coconut source)
    if TYPE_CHECKING:  #649 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #649 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #649 (line in Coconut source)
        problem = _coconut.unmatched  #649 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #649 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #649 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #649 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #649 (line in Coconut source)
            _coconut_case_match_check_1 = True  #649 (line in Coconut source)
    if _coconut_case_match_check_1:  #649 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #649 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #649 (line in Coconut source)
        pytest.fail(problem)  #650 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #651 (line in Coconut source)
        if TYPE_CHECKING:  #651 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #651 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut.unmatched  #651 (line in Coconut source)
            writes = _coconut.unmatched  #651 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #651 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #651 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #651 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #651 (line in Coconut source)
                _coconut_case_match_check_1 = True  #651 (line in Coconut source)
        if _coconut_case_match_check_1:  #651 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #651 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #651 (line in Coconut source)
            unIO(writes)  #652 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #648 (line in Coconut source)
        if TYPE_CHECKING:  #648 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #648 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #648 (line in Coconut source)
                _coconut.match_already_handled()  #648 (line in Coconut source)
            else:  #648 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #648 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #648 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #653 (line in Coconut source)
    # a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #655 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #639 (line in Coconut source)


def test_snake(tmp_path: T.Any) -> None:  #659 (line in Coconut source)
    games = snake.played(seed=1, moves=150)  #660 (line in Coconut source)
    assert len(games) == 150 and len(games[-1].snake) > 8  #661 (line in Coconut source)
    assert all((len(set(x.snake)) == len(x.snake) for x in games))  #662 (line in Coconut source)
    # it can't turn back, and the wall ends the game
    start = games[0]._replace(  #664 (line in Coconut source)
        food=(-9, -9), way=(1, 0), next_way=(1, 0), snake=[(0, 0), (-1, 0)])  #665 (line in Coconut source)

    @_coconut_tco  #668 (line in Coconut source)
    def pressed(key: T.Any, game: T.Any) -> T.Any:  #668 (line in Coconut source)
        return _coconut_tail_call_of(snake.handle)(EventKey(Special(key), Down(), Modifiers(), (0, 0)), game)  #669 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pressed, None, lambda: {"T": lambda: T})  #668 (line in Coconut source)


    assert pressed(KeyLeft(), start) == start  #671 (line in Coconut source)
    up = _coconut_iter_getitem(iterate(_coconut_partial(snake.step, 0), pressed(KeyUp(), start)), 12)  #672 (line in Coconut source)
    assert up.isOver and up.snake == [(0, 10), (0, 9)]  #673 (line in Coconut source)
    assert (  #674 (line in Coconut source)
        len(pressed(KeySpace(), up).snake) == 3 and pressed(KeySpace(), start) == start)  #675 (line in Coconut source)
    img = pictureToImage((480, 500), white, snake.drawn(up))  #677 (line in Coconut source)
    assert pixelAt(img, 240, 50)[:3] == (128, 128, 128)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_snake)  #659 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #681 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    def drawn(name: str) -> str:  #682 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #683 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #684 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)("utf-8")  #685 (line in Coconut source)

    # 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #682 (line in Coconut source)


    tree = drawn("tree")  #688 (line in Coconut source)
    assert (  #689 (line in Coconut source)
        tree.count("<text") == 11  #690 (line in Coconut source)
        and tree.count("<path") == 11 + 10 * 3  #691 (line in Coconut source)
        and ">5 2 8 1 9 3<" in tree)  #692 (line in Coconut source)
    # 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #681 (line in Coconut source)


def test_essays(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #698 (line in Coconut source)
    (tmp_path / "2024-05-01-on-tea.md").write_text(  #699 (line in Coconut source)
        "---\ntitle: On tea\ntags: drinks, good habits\n---\nIt's *hot*.\n\n<!--more-->\n\nVery.\n")  #700 (line in Coconut source)
    (tmp_path / "2024-06-02-on-rain.md").write_text(  #702 (line in Coconut source)
        "---\ntitle: On rain\n---\nIt's wet. See [tea](/2024-05-01-on-tea.html).\n")  #703 (line in Coconut source)

    def said(*args: str) -> str:  #706 (line in Coconut source)
        ended = raised(lambda: unIO(withArgs([str(tmp_path), *args], essays.main)))  #707 (line in Coconut source)
        out = capsys.readouterr().out  #708 (line in Coconut source)
        assert (_coconut.isinstance)(ended, SystemExit) and ended.code in (0, None), out  #709 (line in Coconut source)
        return out  #710 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str})  #706 (line in Coconut source)


    made = lambda name: (tmp_path / "_site" / name).read_text("utf-8")  #712 (line in Coconut source)
    said("build")  #713 (line in Coconut source)
    assert "<p>It’s <em>hot</em>.</p>" in made("2024-05-01-on-tea.html")  #714 (line in Coconut source)
    assert 'May 1, 2024, about <a title="' in made("2024-05-01-on-tea.html")  #715 (line in Coconut source)
    assert '<p class="about">June 2, 2024</p>' in made("2024-06-02-on-rain.html")  #716 (line in Coconut source)
    index = made("index.html")  #717 (line in Coconut source)
    assert (  #718 (line in Coconut source)
        index.index("On rain") < index.index("On tea") < index.index("good habits (1)"))  #719 (line in Coconut source)
    topic = made("topics/good-habits.html")  #721 (line in Coconut source)
    assert (  #722 (line in Coconut source)
        '<a href="../2024-05-01-on-tea.html">On tea</a>' in topic  #723 (line in Coconut source)
        and "On rain" not in topic)  #724 (line in Coconut source)
    assert "hot" in made("feed.xml") and "Very" not in made("feed.xml")  #726 (line in Coconut source)
    assert "max-width" in made("style.css")  #727 (line in Coconut source)
    said("check", "--internal-links")  #728 (line in Coconut source)
    assert "updated" not in said("build")  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_essays)  #698 (line in Coconut source)


def test_imports(tmp_path: T.Any) -> None:  #732 (line in Coconut source)
    package = tmp_path / "shop"  #733 (line in Coconut source)
    (package / "pages").mkdir(parents=True)  #734 (line in Coconut source)
    codes = {  #735 (line in Coconut source)
        "__init__.py": "from .pages import home\n",  #736 (line in Coconut source)
        "money.py": "import json\n",  #737 (line in Coconut source)
        "stock.py": "from shop.money import price\n",  #738 (line in Coconut source)
        "pages/__init__.py": "",  #739 (line in Coconut source)
        "pages/home.py": "from .. import stock\nfrom ..money import price\n"}  #740 (line in Coconut source)
    consume(((package / name).write_text(code) for name, code in codes.items()))  #742 (line in Coconut source)
    output = tmp_path / "shop.gv"  #743 (line in Coconut source)
    unIO(withArgs([str(package), str(output)], imports.main()))  #744 (line in Coconut source)
    edges = [  #745 (line in Coconut source)
        line.strip().split(" [")[0]  #746 (line in Coconut source)
        for line in output.read_text("utf-8").splitlines()  #747 (line in Coconut source)
        if "->" in line]  #748 (line in Coconut source)
    assert edges == [  #750 (line in Coconut source)
        "shop -> \"shop.pages.home\";",  #751 (line in Coconut source)
        "\"shop.pages.home\" -> \"shop.stock\";",  #752 (line in Coconut source)
        "\"shop.stock\" -> \"shop.money\";"]  #753 (line in Coconut source)
    assert "subgraph \"cluster_shop.pages\"" in output.read_text("utf-8")  #755 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(withArgs([], imports.main()))), SystemExit)  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_imports)  #732 (line in Coconut source)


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
"""  #769 (line in Coconut source)


def test_sudoku(tmp_path, capsys) -> None:  #772 (line in Coconut source)
    puzzle = tmp_path / "puzzle.txt"  #773 (line in Coconut source)
    puzzle.write_text(_SUDOKU)  #774 (line in Coconut source)
    unIO(withArgs([str(puzzle),], sudoku.main()))  #775 (line in Coconut source)
    drawn = capsys.readouterr().out  #776 (line in Coconut source)
    assert drawn.startswith("5 3 4 | 6 7 8 | 9 1 2\n") and "only solution" not in drawn  #777 (line in Coconut source)
    solved = sudoku.parse(drawn)  #778 (line in Coconut source)
    digits = set(range(1, 10))  #779 (line in Coconut source)
    assert solved is not None and all((set(row) == digits for row in solved))  #780 (line in Coconut source)
    assert all((set(column) == digits for column in zip(*solved)))  #781 (line in Coconut source)
    assert all(  #782 (line in Coconut source)
        (a in (0, b) for row, given in zip(solved, ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (sudoku.parse(_SUDOKU),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(sudoku.parse(_SUDOKU))))  #783 (line in Coconut source)
        for b, a in zip(row, given)))  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudoku)  #772 (line in Coconut source)


_PEOPLE = """
Ana 4 !sat !sun ?mon-early
Ben 5 ?fri-late
Cleo 6 !mon ?sun
Dev 5 !wed-late ?sat-late
Eli 5 ?mon !tue-early
Fay 6 !thu ?sat ?sun
"""  #795 (line in Coconut source)


def test_rota(tmp_path, capsys) -> None:  #798 (line in Coconut source)
    people = tmp_path / "people.txt"  #799 (line in Coconut source)
    people.write_text(_PEOPLE)  #800 (line in Coconut source)
    unIO(withArgs([str(people),], rota.main()))  #801 (line in Coconut source)
    _, *days, _, wishes = capsys.readouterr().out.splitlines()  #802 (line in Coconut source)
    assert wishes == "Nobody has a shift that they'd rather not have.", TYPE_CHECKING or _coconut_assert_msg('wishes == "Nobody has a shift that they\'d rather not have."', 'wishes', wishes)  #803 (line in Coconut source)
    shifts = [re.findall(r"\w+, \w+", day) for day in days]  #804 (line in Coconut source)
    assert [len(x) for x in shifts] == [2,] * 7  #805 (line in Coconut source)
    counted = [  #806 (line in Coconut source)
        " ".join(sum(shifts, [])).count(x)  #807 (line in Coconut source)
        for x in ("Ana", "Ben", "Cleo", "Dev", "Eli", "Fay")]  #808 (line in Coconut source)
    assert sum(counted) == 28 and max(counted) - min(counted) == 1  #810 (line in Coconut source)
    assert (  #811 (line in Coconut source)
        "Ana" not in days[5] + days[6] and "Cleo" not in days[0] and "Fay" not in days[3])  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rota)  #798 (line in Coconut source)


def test_rotas_that_arent() -> None:  #816 (line in Coconut source)
    assert rota.parse("Ana 4 sat") is None and rota.parse("Ana") is None  #817 (line in Coconut source)
    few = ([] if (__coconut_none_coalesce_0__ := rota.parse("Ana 9 !sat-late\nBen 9")) is None else __coconut_none_coalesce_0__)  #818 (line in Coconut source)
    answer = unIO(rota.report(few))  #819 (line in Coconut source)
    assert answer.startswith("There's no such rota")  #820 (line in Coconut source)
    assert "sat-late needs 2 people" in answer or "Ana's limit is 9" in answer  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rotas_that_arent)  #816 (line in Coconut source)


_GALLERY = """0 0
20 0
20 5
16 5
16 9
24 9
24 18
14 18
14 13
10 13
10 20
0 20
0 14
5 14
5 10
9 10
9 4
4 4
4 8
0 8
"""  #844 (line in Coconut source)


def test_gallery(tmp_path, capsys) -> None:  #847 (line in Coconut source)
    corners, plan = tmp_path / "corners.txt", tmp_path / "plan.svg"  #848 (line in Coconut source)
    corners.write_text(_GALLERY)  #849 (line in Coconut source)
    unIO(withArgs([str(corners), str(plan)], gallery.main()))  #850 (line in Coconut source)
    assert capsys.readouterr().out.startswith(  #851 (line in Coconut source)
        "4 of 20 corners see everything:\n\n  (16, 5) sees 60%\n")  #852 (line in Coconut source)
    assert plan.read_text(encoding="utf-8").count("<circle") == 4  #854 (line in Coconut source)
    building: T.Any = gallery.parse(_GALLERY)  #855 (line in Coconut source)
    guards = gallery.placed(building)  #856 (line in Coconut source)
    # Each spot of a grid in the building is seen by somebody.
    grid = [Point2(x + 0.3, y + 0.6) for x in range(24) for y in range(20)]  #858 (line in Coconut source)
    assert all(  #859 (line in Coconut source)
        (any(((insidePolygon)(p, g.sees) for g in guards))  #860 (line in Coconut source)
        for p in grid  #861 (line in Coconut source)
        if (insidePolygon)(p, building)))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gallery)  #847 (line in Coconut source)


def test_galleries_that_arent() -> None:  #866 (line in Coconut source)
    assert [gallery.parse(x) for x in ("", "0 0\n1 1", "0 0\n2 2\n2 0\n0 2", "a b\n" * 3)] == [  #867 (line in Coconut source)
        None,  #868 (line in Coconut source)
        ] * 4  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_galleries_that_arent)  #866 (line in Coconut source)


_ORDERS = """day,region,product,price,amount
2026-01-02,north,tea,4.5,3
2026-01-02,south,coffee,,2
2026-01-03,south,coffee,6,1
2026-01-03,north,cake,3.25,10
2026-01-04,south,tea,5,4
2026-01-05,east,coffee,7,8
"""  #879 (line in Coconut source)


def test_orders(tmp_path, capsys) -> None:  #882 (line in Coconut source)
    path = tmp_path / "orders.csv"  #883 (line in Coconut source)
    path.write_text(_ORDERS)  #884 (line in Coconut source)
    unIO(withArgs([str(path),], orders.main()))  #885 (line in Coconut source)
    drawn = capsys.readouterr().out  #886 (line in Coconut source)
    # (the coffee without a price costs 6.5, between the others)
    assert "coffee  | 11   | 75.00  | 53%" in drawn, TYPE_CHECKING or _coconut_assert_msg('"coffee  | 11   | 75.00  | 53%" in drawn', 'drawn', drawn)  #888 (line in Coconut source)
    assert "north  | cake    | 32.50" in drawn and "sum(earned) by product" in drawn  #889 (line in Coconut source)
    path.write_text("day,region\n2026-01-02,north\n")  #890 (line in Coconut source)
    assert raised(lambda: unIO(withArgs([str(path),], orders.main()))) is not None  #891 (line in Coconut source)
    assert "no column for amount, price, product" in capsys.readouterr().err  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_orders)  #882 (line in Coconut source)


def test_sudokus_that_arent() -> None:  #895 (line in Coconut source)
    assert sudoku.parse("123") is None  #896 (line in Coconut source)
    empty = [[0,] * 9 for _ in range(9)]  #897 (line in Coconut source)
    assert "This isn't the only solution" in unIO(sudoku.report(empty))  #898 (line in Coconut source)
    twice = [[1, 1] + [0,] * 7,] + empty[1:]  #899 (line in Coconut source)
    assert unIO(sudoku.report(twice)) == "There's no solution.\n"  #900 (line in Coconut source)


# A worker whose first text is its last:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudokus_that_arent)  #895 (line in Coconut source)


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
"""  #916 (line in Coconut source)


@pytest.mark.parametrize("dying", [0, 1, 2])  #919 (line in Coconut source)
@_coconut_lazy_annotated  #920 (line in Coconut source)
def test_counting(dying: int) -> None:  #920 (line in Coconut source)
    texts = ["a b", "b c", "c d e", "a", ""] * 3  #921 (line in Coconut source)
    started: T.List[T.Any] = []  #922 (line in Coconut source)

    def start(there: T.Any) -> T.Any:  #924 (line in Coconut source)
        address = there.nodeAddress.endPointAddressToByteString.decode()  #925 (line in Coconut source)
        started.append(subprocess.Popen([sys.executable, "-c", _DYING, address] if len(started) < dying else [sys.executable, "-m", "prelude.examples.counting", "--worker", address]))  # NOQA (what the test records)  #926 (line in Coconut source)
        return started  #930 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T})  #924 (line in Coconut source)


    counts = unIO(counting.with_node(counting.master(  #932 (line in Coconut source)
        dying + 1, texts, lambda there: IO(lambda: start(there)))))  #933 (line in Coconut source)
    assert counts == {"a": 6, "b": 6, "c": 6, "d": 3, "e": 3}  #935 (line in Coconut source)
    assert sorted((program.wait(timeout=60) for program in started)) == [0,] + [1,] * dying  #936 (line in Coconut source)



def test_theater() -> None:  #939 (line in Coconut source)
    names = ["Ada", "Alan", "Grace", "Kurt", "Emmy", "Haskell"]  #940 (line in Coconut source)
    papers, repairs = unIO(theater.on_a_node(theater.evening(5, names)))  #941 (line in Coconut source)
    tickets = [paper for paper in papers if paper.startswith("[")]  #942 (line in Coconut source)
    assert sorted((paper.rstrip(" ]")[-1] for paper in tickets)) == [*"12345",]  #943 (line in Coconut source)
    assert sum((paper.endswith("goes home: sold out") for paper in papers)) == 1  #944 (line in Coconut source)
    # (two tickets each time)
    assert repairs == 2, TYPE_CHECKING or _coconut_assert_msg('repairs == 2', 'repairs', repairs)  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_theater)  #939 (line in Coconut source)


def test_recipes() -> None:  #949 (line in Coconut source)
    @_coconut_tco  #950 (line in Coconut source)
    def seen(path: str) -> str:  #950 (line in Coconut source)
        return _coconut_tail_call_of(unIO(  #950 (line in Coconut source)
            (bind)(recipes.application(), _coconut_partial(W.runWaiSession, W.get(path)))  #951 (line in Coconut source)
            ).simpleBody.decode)()  #952 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen, None, lambda: {"str": lambda: str})  #950 (line in Coconut source)


    assert '<li><a href="/recipe/pancakes/2">Pancakes</a>' in seen("/")  #954 (line in Coconut source)
    page = seen("/recipe/pancakes/4")  #955 (line in Coconut source)
    assert '<td class="amount">300 g</td>' in page and "(or &lt; 3)" in page  #956 (line in Coconut source)
    assert '<a class="chosen" href="/recipe/pancakes/4">4</a>' in page, TYPE_CHECKING or _coconut_assert_msg('\'<a class="chosen" href="/recipe/pancakes/4">4</a>\' in page', 'page', page)  #957 (line in Coconut source)
    assert '<link rel="stylesheet" href="/style.css">' in page, TYPE_CHECKING or _coconut_assert_msg('\'<link rel="stylesheet" href="/style.css">\' in page', 'page', page)  #958 (line in Coconut source)
    assert seen("/recipe/pizza/4") == seen("/recipe/soup/0") == seen("/nothing")  #959 (line in Coconut source)
    style = seen("/style.css")  #960 (line in Coconut source)
    assert "nav a.chosen,p a.chosen{font-weight:bold}" in style, TYPE_CHECKING or _coconut_assert_msg('"nav a.chosen,p a.chosen{font-weight:bold}" in style', 'style', style)  #961 (line in Coconut source)
    assert "nav a,p a{padding:0 0.5em;border:1px solid #000;border-radius:4px}" in style, TYPE_CHECKING or _coconut_assert_msg('"nav a,p a{padding:0 0.5em;border:1px solid #000;border-radius:4px}" in style', 'style', style)  #962 (line in Coconut source)
    assert 'classList.toggle("done")' in seen("/script.js")  #963 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recipes)  #949 (line in Coconut source)


def test_logo(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #966 (line in Coconut source)
    squares = logo.draw(  #967 (line in Coconut source)
        "repeat 4 [forward 10 right 90]  penup forward 5 pendown color red back 2")  #968 (line in Coconut source)
    assert (isinstance)(squares, Right) and len(squares.x) == 5  #970 (line in Coconut source)
    assert [line.color for line in squares.x] == ["black",] * 4 + ["red",]  #971 (line in Coconut source)
    last = squares.x[-1]  #972 (line in Coconut source)
    assert (*last.start, *last.end) == pytest.approx((5, 0, 3, 0))  #973 (line in Coconut source)
    assert [  #974 (line in Coconut source)
        logo.draw(text).x  #975 (line in Coconut source)
        for text in ("hop", "forward :x", "right 1 / 0", "to f :x end f")  #976 (line in Coconut source)
        ] == [  #977 (line in Coconut source)
        "there's no procedure hop",  #978 (line in Coconut source)
        "there's no :x here",  #979 (line in Coconut source)
        "division by zero",  #980 (line in Coconut source)
        "f takes 1 arguments, not 0"]  #981 (line in Coconut source)
    source, target = tmp_path / "tree.logo", tmp_path / "tree.svg"  #983 (line in Coconut source)
    source.write_text(  #984 (line in Coconut source)
        (("" if (__coconut_none_coalesce_1__ := logo.__doc__) is None else __coconut_none_coalesce_1__)).split("for example,")[1].split("There are")[0],  #985 (line in Coconut source)
        encoding="utf-8")  #986 (line in Coconut source)
    unIO(logo.convert(str(source), str(target)))  #988 (line in Coconut source)
    assert capsys.readouterr().out == f"{target}: 2046 lines\n"  #989 (line in Coconut source)
    assert target.read_text(encoding="utf-8").count('stroke="green"') == 2046  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logo)  #966 (line in Coconut source)


def test_auction() -> None:  #993 (line in Coconut source)
    @do  #994 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #995 (line in Coconut source)
    async def sale(conn: T.Any) -> IO[T.Any]:  #995 (line in Coconut source)
        ask = _coconut_partial(nonStreaming, conn)  #996 (line in Coconut source)
        await ask(auction.sell, auction.Sale("clock", 0.5))  #997 (line in Coconut source)
        watcher = await async_(serverStreaming(  #998 (line in Coconut source)
            conn, auction.watch, auction.Thing("clock"), collect))  #999 (line in Coconut source)
        for_sale = _coconut_partial(auction.Offer, "clock")  #1001 (line in Coconut source)
        results = await mapM(lambda offer: try_(ask(auction.bid, offer), GrpcException), [  #1002 (line in Coconut source)
            for_sale("Ann", 5),  #1003 (line in Coconut source)
            for_sale("Bo", 5),  #1004 (line in Coconut source)
            for_sale("Bo", 7),  #1005 (line in Coconut source)
            auction.Offer("vase", "Bo", 1)])  #1006 (line in Coconut source)
        seen = await wait(watcher)  #1008 (line in Coconut source)
        late = await try_(ask(auction.bid, for_sale("Ann", 9)), GrpcException)  #1009 (line in Coconut source)
        return pure((results, seen, late))  #1010 (line in Coconut source)


    @do  #1012 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #1013 (line in Coconut source)
    async def running(server: T.Any) -> IO[T.Any]:  #1013 (line in Coconut source)
        port = await getServerPort(server)  #1014 (line in Coconut source)
        return auction.ask(sale, port)  #1015 (line in Coconut source)


    results, seen, late = unIO(auction.auction().__bind__(  #1017 (line in Coconut source)
        lambda made: forkServer(defaultHTTP2Settings, auction.on_port(0), made, running)))  #1018 (line in Coconut source)
    lot = _coconut_partial(auction.Lot, "clock")  #1020 (line in Coconut source)
    message = (  #1021 (line in Coconut source)
        lambda result: result.x.grpcErrorMessage.x if (isinstance)(result, Left) else result.x)  #1022 (line in Coconut source)
    assert [message(result) for result in (*results, late)] == [  #1024 (line in Coconut source)
        lot("Ann", 5),  #1025 (line in Coconut source)
        "Ann bids 5 already",  #1026 (line in Coconut source)
        lot("Bo", 7),  #1027 (line in Coconut source)
        "nobody sells vase",  #1028 (line in Coconut source)
        "Bo got it"]  #1029 (line in Coconut source)
    # (whoever watches can miss some of the bids, but not the last)
    assert seen[-1] == lot("Bo", 7, True) and len(seen) == len(frozenset(seen))  #1032 (line in Coconut source)
    assert auction.described(seen[-1]) == "clock: 7 from Bo, sold"  #1033 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auction)  #993 (line in Coconut source)


def test_auction_proto_file() -> None:  #1036 (line in Coconut source)
    parsed = parseProto(auction.proto_file())  #1037 (line in Coconut source)
    assert (isinstance)(parsed, Right)  #1038 (line in Coconut source)
    assert "  rpc Watch (Thing) returns (stream Lot);\n" in auction.proto_file()  #1039 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auction_proto_file)  #1036 (line in Coconut source)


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
"""  #1100 (line in Coconut source)


def test_translate(monkeypatch: pytest.MonkeyPatch) -> None:  #1103 (line in Coconut source)
    code = translate.translated(defaultParseMode, SHAPES)  #1104 (line in Coconut source)
    assert "    case(n if even(n)) = [n, *collatz(n // 2)]\n" in code, TYPE_CHECKING or _coconut_assert_msg('"    case(n if even(n)) = [n, *collatz(n // 2)]\\n" in code', 'code', code)  #1105 (line in Coconut source)
    assert "total: Shape[] -> float = sum .. map$(area)\n" in code, TYPE_CHECKING or _coconut_assert_msg('"total: Shape[] -> float = sum .. map$(area)\\n" in code', 'code', code)  #1106 (line in Coconut source)
    assert "case def insert[A]:\n    type(x: A, t: Tree[A]) -> Tree[A]\n" in code, TYPE_CHECKING or _coconut_assert_msg('"case def insert[A]:\\n    type(x: A, t: Tree[A]) -> Tree[A]\\n" in code', 'code', code)  #1107 (line in Coconut source)
    made = compiled(monkeypatch, code, "shapes")  #1108 (line in Coconut source)
    assert made["collatz"](6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]  #1109 (line in Coconut source)
    assert made["sorted"]([3, 1, 2, 1]) == [1, 2, 3]  #1110 (line in Coconut source)
    assert made["total"]([made["Circle"](1.0), made["Rect"](2.0, 3.0)]) == 9  #1111 (line in Coconut source)
    assert made["Circle"](2.0) < made["Rect"](1.0, 1.0)  #1112 (line in Coconut source)
    assert made["quicksort"]([3, 1, 2, 3]) == [1, 2, 3, 3]  #1113 (line in Coconut source)
    assert [made["describe"](m) for m in [Just(3), nothing]] == ["it's -3", "nothing"]  #1114 (line in Coconut source)
    assert made["sums"]([(1, 2), (3, 4)]) == [3, 7]  #1115 (line in Coconut source)
    assert made["power"](2, 3) == 61  #1116 (line in Coconut source)
    assert made["small"] == [1, 2, 3, 3, 3]  #1117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_translate)  #1103 (line in Coconut source)


_FUNCTIONS = """\"\"\"Things to do with numbers.\"\"\"

def primes(limit):
    \"\"\"All primes below a limit.\"\"\"
    sieve = [True for _ in []]
    for i in range(limit):
        sieve.append(i > 1)
    for i in range(2, limit):
        if sieve[i]:
            for j in range(i * i, limit, i):
                sieve[j] = False
    found = []
    for i in range(limit):
        if sieve[i]:
            found.append(i)
    return found

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def kind(n):
    if n < 0: return "negative"
    elif 0 < n < 10: return 'small "one"'
    else:
        return "big" if not n == 100 and n ** 2 // 7 > 5 else "hundred"

total = count = 0
for p in primes(30):
    total += p
    count += 1
print(total, count, gcd(48, 36), - -3)
print(kind(-1), kind(5), kind(100), kind(50))
square = lambda x: x * x
print([square(x) for x in [1, 2, 3, 4] if x % 2 == 0][1], len("abc") + 1)
for k in range(5, 0, -2):
    if k == 3: continue
    print(k)
"""  #1159 (line in Coconut source)


def test_transpile(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #1162 (line in Coconut source)
    path = tmp_path / "functions.py"  #1163 (line in Coconut source)
    path.write_text(_FUNCTIONS, encoding="utf-8")  #1164 (line in Coconut source)
    unIO(withArgs([str(path),], transpile.main()))  #1165 (line in Coconut source)
    script = capsys.readouterr().out  #1166 (line in Coconut source)
    assert "function gcd(a,b){while(b!==0)[a,b]=[b,a%b];return a}\n" in script, TYPE_CHECKING or _coconut_assert_msg('"function gcd(a,b){while(b!==0)[a,b]=[b,a%b];return a}\\n" in script', 'script', script)  #1167 (line in Coconut source)
    assert 'if(n<0){return"negative"}else if(0<n&&n<10){return"small \\"one\\""}' in script, TYPE_CHECKING or _coconut_assert_msg('\'if(n<0){return"negative"}else if(0<n&&n<10){return"small \\\\"one\\\\""}\' in script', 'script', script)  #1168 (line in Coconut source)
    if node := shutil.which("node"):  #1171 (line in Coconut source)
        (tmp_path / "functions.js").write_text(script, encoding="utf-8")  #1172 (line in Coconut source)
        exec(_FUNCTIONS, {})  # NOQA (it's just above)  #1173 (line in Coconut source)
        assert subprocess.run(  #1174 (line in Coconut source)
            [node, str(tmp_path / "functions.js")],  #1175 (line in Coconut source)
            capture_output=True,  #1176 (line in Coconut source)
            text=True,  #1177 (line in Coconut source)
            check=True  #1178 (line in Coconut source)
            ).stdout == capsys.readouterr().out  #1179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transpile)  #1162 (line in Coconut source)


def test_transpile_something_else() -> None:  #1182 (line in Coconut source)
    assert [str(raised(lambda: transpile.translated(s, "f.py"))) for s in (  #1183 (line in Coconut source)
        "x = 1\nwith x: pass", "def f(a=1): pass", "x = {y for y in z}", "x = ("  #1184 (line in Coconut source)
        )] == [  #1185 (line in Coconut source)
        "f.py: (2,1)-(2,12): can't translate with x:\n    pass",  #1186 (line in Coconut source)
        "f.py: (1,7)-(1,9): can't translate a=1",  #1187 (line in Coconut source)
        "f.py: (1,5)-(1,18): can't translate {y for y in z}",  #1188 (line in Coconut source)
        "f.py: (1,6) unexpected token: end of line"]  #1189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transpile_something_else)  #1182 (line in Coconut source)


def test_translate_something_else(  #1193 (line in Coconut source)
    tmp_path: T.Any,  #1194 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #1195 (line in Coconut source)
    ) -> None:  #1196 (line in Coconut source)
    path = tmp_path / "Main.hs"  #1197 (line in Coconut source)
    path.write_text("x = 1\n\nmain = do\n  print x\n", encoding="utf-8")  #1198 (line in Coconut source)
    problem = raised(lambda: unIO(withArgs([str(path),], translate.main())))  #1199 (line in Coconut source)
    assert str(problem).endswith("Main.hs:3:8: can't translate do print x")  #1200 (line in Coconut source)
    path.write_text("x = 1\n", encoding="utf-8")  #1201 (line in Coconut source)
    unIO(withArgs([str(path),], translate.main()))  #1202 (line in Coconut source)
    assert capsys.readouterr().out.endswith("x = 1\n")  #1203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_translate_something_else)  #1193 (line in Coconut source)


def test_heater(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #1206 (line in Coconut source)
    unIO(heater.main(["run", "90", "125", "90", "90", "90", "90"]))  #1207 (line in Coconut source)
    table = [line.split() for line in capsys.readouterr().out.splitlines()]  #1208 (line in Coconut source)
    assert table[0] == ["turn_on:", "turn_off:", "broken:"]  #1209 (line in Coconut source)
    assert [[x != "--" for x in line] for line in table[1:]] == [  #1210 (line in Coconut source)
        [True, False, False],  #1211 (line in Coconut source)
        [False, True, False],  #1212 (line in Coconut source)
        [True, False, False],  #1213 (line in Coconut source)
        *[[False, False, False],] * 2,  #1214 (line in Coconut source)
        [False, False, True]]  #1215 (line in Coconut source)
    unIO(heater.main(["prove",]))  #1217 (line in Coconut source)
    *proved, wrong = capsys.readouterr().out.splitlines()  #1218 (line in Coconut source)
    assert len(proved) == 4 and all((line.endswith(": always") for line in proved))  #1219 (line in Coconut source)
    assert wrong.startswith("always off: not in step 0 if sensor is ")  #1220 (line in Coconut source)
    unIO(heater.main(["compile", str(tmp_path)]))  #1221 (line in Coconut source)
    assert sorted((path.name for path in tmp_path.iterdir())) == [  #1222 (line in Coconut source)
        "heater.c", "heater.h", "heater_types.h"]  #1223 (line in Coconut source)
    unIO(heater.main([]))  #1225 (line in Coconut source)
    assert "turned into C" in capsys.readouterr().out  #1226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heater)  #1206 (line in Coconut source)


def test_bounds(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #1229 (line in Coconut source)
    cabal, listing = tmp_path / "mine.cabal", tmp_path / "newest.txt"  #1230 (line in Coconut source)
    cabal.write_text(  #1231 (line in Coconut source)
        """\
cabal-version: 3.0
name:          mine
version:       1
build-type:    Simple

library
    build-depends: base >=4.17 && <4.20, text ^>=1.2.3, unix

    if os(windows)
        build-depends: Win32 <2.13
""",  #1243 (line in Coconut source)
        encoding="utf-8")  #1244 (line in Coconut source)
    listing.write_text(  #1246 (line in Coconut source)
        "base-4.21.0.0\ntext-2.1.2\nunix-2.8\nWin32-2.12\n", encoding="utf-8")  #1247 (line in Coconut source)
    args = [str(cabal), str(listing)]  #1249 (line in Coconut source)
    unIO(bounds.main(args))  #1250 (line in Coconut source)
    assert capsys.readouterr().out == (  #1251 (line in Coconut source)
        "base >=4.17 && <4.20 newest is 4.21.0.0\n"  #1252 (line in Coconut source)
        + "text ^>=1.2.3        newest is 2.1.2   \n")  #1253 (line in Coconut source)
    unIO(bounds.main([*args, "--allow"]))  #1255 (line in Coconut source)
    written = capsys.readouterr().out  #1256 (line in Coconut source)
    assert "text ^>=1.2.3 || ^>=2.1," in written, TYPE_CHECKING or _coconut_assert_msg('"text ^>=1.2.3 || ^>=2.1," in written', 'written', written)  #1257 (line in Coconut source)
    assert "base >=4.17 && <4.20 || ^>=4.21," in written, TYPE_CHECKING or _coconut_assert_msg('"base >=4.17 && <4.20 || ^>=4.21," in written', 'written', written)  #1258 (line in Coconut source)
    assert "Win32 <2.13" in written, TYPE_CHECKING or _coconut_assert_msg('"Win32 <2.13" in written', 'written', written)  #1259 (line in Coconut source)
    cabal.write_text(written, encoding="utf-8")  #1260 (line in Coconut source)
    unIO(bounds.main(args))  #1261 (line in Coconut source)
    assert capsys.readouterr().out == "Everything allows the newest versions.\n"  #1262 (line in Coconut source)
    cabal.write_text("name: 7", encoding="utf-8")  #1263 (line in Coconut source)
    with pytest.raises(SystemExit):  #1264 (line in Coconut source)
        unIO(bounds.main(args))  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounds)  #1229 (line in Coconut source)


@pytest.mark.skipif(os.name == "nt", reason="it's for POSIX systems")  #1268 (line in Coconut source)
@_coconut_lazy_annotated  #1269 (line in Coconut source)
def test_shell(tmp_path: T.Any, capfd: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #1269 (line in Coconut source)
    from prelude.examples import shell  #1270 (line in Coconut source)

    monkeypatch.chdir(tmp_path)  #1272 (line in Coconut source)
    monkeypatch.setenv("WHO", "you there")  #1273 (line in Coconut source)

    def said(source: str) -> (_coconut.typing.Tuple[int, str, str]):  #1275 (line in Coconut source)
        status = unIO(shell.runSource(source, 0))  #1276 (line in Coconut source)
        out, err = capfd.readouterr()  #1277 (line in Coconut source)
        return (status, out, err)  #1278 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #1275 (line in Coconut source)


    assert said("echo hello $WHO 'and $WHO' \"$WHO!\"") == (  #1280 (line in Coconut source)
        0, "hello you there and $WHO you there!\n", "")  #1281 (line in Coconut source)
    assert said("printf 'b\\na\\nc\\n' | sort -r | head -n 2 > found; cat < found") == (  #1283 (line in Coconut source)
        0, "c\nb\n", "")  #1284 (line in Coconut source)
    assert said("echo d >> found && wc -l < found | tr -d ' '") == (0, "3\n", "")  #1286 (line in Coconut source)
    assert said("false && echo no || echo \"it was $?\"") == (0, "it was 1\n", "")  #1287 (line in Coconut source)
    assert said("mkdir new; cd new; pwd; cd nowhere") == (  #1288 (line in Coconut source)
        1,  #1289 (line in Coconut source)
        f"{os.path.realpath(tmp_path / 'new')}\n",  #1290 (line in Coconut source)
        "shell: nowhere: No such file or directory\n")  #1291 (line in Coconut source)
    assert said("export A=1; sh -c 'echo $A; exit 3'") == (3, "1\n", "")  #1293 (line in Coconut source)
    assert said("no-such-program") == (  #1294 (line in Coconut source)
        127, "", "shell: no-such-program: No such file or directory\n")  #1295 (line in Coconut source)
    assert said("sh -c 'kill -9 $$'") == (137, "", "")  #1297 (line in Coconut source)
    status, _, err = said("echo |")  #1298 (line in Coconut source)
    assert status == 2 and "unexpected end of input" in err  #1299 (line in Coconut source)
    with pytest.raises(SystemExit) as ended:  #1300 (line in Coconut source)
        unIO(shell.runSource("exit 4", 0))  #1301 (line in Coconut source)
    assert ended.value.code == 4, TYPE_CHECKING or _coconut_assert_msg('ended.value.code == 4', 'ended.value.code', ended.value.code)  #1302 (line in Coconut source)
    assert unIO(shell.runPipeline([shell.Command([], []),], 0)) == 0  #1303 (line in Coconut source)
