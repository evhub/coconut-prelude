#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbab84f93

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
from prelude.examples import imports  #28 (line in Coconut source)
from prelude.examples import jobs  #28 (line in Coconut source)
from prelude.examples import language  #28 (line in Coconut source)
from prelude.examples import library  #28 (line in Coconut source)
from prelude.examples import links  #28 (line in Coconut source)
from prelude.examples import logo  #28 (line in Coconut source)
from prelude.examples import orders  #28 (line in Coconut source)
from prelude.examples import pendulum  #28 (line in Coconut source)
from prelude.examples import recipes  #28 (line in Coconut source)
from prelude.examples import site  #28 (line in Coconut source)
from prelude.examples import snake  #28 (line in Coconut source)
from prelude.examples import sudoku  #28 (line in Coconut source)
from prelude.examples import tasks  #28 (line in Coconut source)
from prelude.examples import theater  #28 (line in Coconut source)
from prelude.examples import todo  #28 (line in Coconut source)
from prelude.examples import translate  #28 (line in Coconut source)
from prelude.examples import weather  #28 (line in Coconut source)
from prelude.Codec.Xlsx import simpleCellFormula  #61 (line in Coconut source)
from prelude.Codec.Xlsx import toXlsx  #61 (line in Coconut source)
from prelude.Language.Haskell.Exts import defaultParseMode  #62 (line in Coconut source)
from prelude.Euterpea import renderSF  #63 (line in Coconut source)
from prelude.Graphics.Gloss.Export import pictureToImage  #64 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Down  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import EventKey  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeyLeft  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeySpace  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import KeyUp  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Modifiers  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import Special  #65 (line in Coconut source)
from prelude.Graphics.Gloss.Interface.Pure.Game import white  #65 (line in Coconut source)
from prelude.examples.report import main as report_main  #68 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #69 (line in Coconut source)
from prelude.Data.Time import showGregorian  #69 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #70 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #71 (line in Coconut source)
from prelude.FRP.Yampa import deltaEncode  #72 (line in Coconut source)
from prelude.FRP.Yampa import embed  #72 (line in Coconut source)
from prelude.System.Environment import withArgs  #73 (line in Coconut source)
from prelude.Data.Aeson import encode  #74 (line in Coconut source)
from prelude.Network.GRPC.Client import nonStreaming  #75 (line in Coconut source)
from prelude.Network.GRPC.Client import serverStreaming  #75 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcException  #76 (line in Coconut source)
from prelude.Network.GRPC.Common import defaultHTTP2Settings  #76 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import collect  #77 (line in Coconut source)
from prelude.Network.GRPC.Server import forkServer  #78 (line in Coconut source)
from prelude.Network.GRPC.Server import getServerPort  #78 (line in Coconut source)
from prelude.Network.HTTP.Simple import httpBS  #79 (line in Coconut source)
from prelude.Network.HTTP.Simple import parseRequest_  #79 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #80 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #80 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #84 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #84 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #84 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #84 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #84 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #91 (line in Coconut source)
from prelude.Data.SafeCopy import safeGet  #92 (line in Coconut source)
from prelude.Data.SafeCopy import safePut  #92 (line in Coconut source)
from prelude.Data.Serialize.Get import runGet  #93 (line in Coconut source)
from prelude.Data.Serialize.Put import runPut  #94 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #95 (line in Coconut source)
from prelude.Proto3.Suite.DotProto import parseProto  #96 (line in Coconut source)
from prelude.tests.brick_helpers import press  #97 (line in Coconut source)
from prelude.tests.helpers import compiled  #98 (line in Coconut source)
from prelude.tests.helpers import raised  #98 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #99 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #99 (line in Coconut source)
from prelude.tests.shake_helpers import build  #100 (line in Coconut source)
from prelude.tests.shake_helpers import read  #100 (line in Coconut source)
from prelude.tests.shake_helpers import write  #100 (line in Coconut source)


def test_language() -> None:  #103 (line in Coconut source)
    programs = [  #104 (line in Coconut source)
        "1 + 2 * 3",  #105 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #106 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #107 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #108 (line in Coconut source)
        "nope", "3 4", "1 + (\\x -> x)", "let in = 3 in 4", "1 +"]  #109 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #111 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #112 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #113 (line in Coconut source)
        "a function isn't a number",  #114 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #115 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #103 (line in Coconut source)


def test_language_lines(  #120 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #121 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #122 (line in Coconut source)
    ) -> None:  #123 (line in Coconut source)
    monkeypatch.setattr(  #124 (line in Coconut source)
        "sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #125 (line in Coconut source)
    unIO(language.interactive)  #127 (line in Coconut source)
    assert capsys.readouterr().out == (  #128 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #129 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #131 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #120 (line in Coconut source)


def test_jobs() -> None:  #135 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all([  #136 (line in Coconut source)
            jobs.Job("a", 1),  #138 (line in Coconut source)
            jobs.Job("b", 60000),  #139 (line in Coconut source)
            jobs.Job("c", 1, fails=True),  #140 (line in Coconut source)
            jobs.Job("d", 2)],  #141 (line in Coconut source)
        limit=1000))  #143 (line in Coconut source)
    assert reports == [  #145 (line in Coconut source)
        "a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #146 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #148 (line in Coconut source)
    assert finished == 2, TYPE_CHECKING or _coconut_assert_msg('finished == 2', 'finished', finished)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #135 (line in Coconut source)


def test_bank() -> None:  #152 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #152 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #156 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #157 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #158 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #159 (line in Coconut source)
    page = capsys.readouterr().out  #160 (line in Coconut source)
    assert (  #161 (line in Coconut source)
        "<title>Q1</title>" in page  #162 (line in Coconut source)
        and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page)  #163 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #165 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text("utf-8")  #166 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #167 (line in Coconut source)
    assert ((_coconut.isinstance)(  #168 (line in Coconut source)
        raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit))  #169 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #156 (line in Coconut source)


def test_weather(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #174 (line in Coconut source)
    days = tmp_path / "weather.csv"  #175 (line in Coconut source)
    days.write_text(  #176 (line in Coconut source)
        "day,low,high,rain\n"  #177 (line in Coconut source)
        + "".join([f"2025-03-{d:02},{d / 2},{d + 3},{d % 4}\n" for d in range(1, 29)]))  #178 (line in Coconut source)
    drawn = tmp_path / "weather.svg"  #180 (line in Coconut source)
    unIO(withArgs([str(days), "-o", str(drawn)], weather.main))  #181 (line in Coconut source)
    texts = re.findall(r"<text[^>]*>([^<]*)<", drawn.read_text("utf-8"))  #182 (line in Coconut source)
    assert {"Temperature", "Rain", "each day", "mean of the week", "°C", "mm"} <= {  #183 (line in Coconut source)
        *texts}  #184 (line in Coconut source)
    assert "Mar-25" in texts or "2025" in texts, texts  #186 (line in Coconut source)
    days.write_text("day,low\n2025-03-01,3\n")  #187 (line in Coconut source)
    assert ((_coconut.isinstance)(  #188 (line in Coconut source)
        raised(lambda: unIO(withArgs([str(days),], weather.main))), SystemExit))  #189 (line in Coconut source)
    assert "high" in capsys.readouterr().err  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weather)  #174 (line in Coconut source)


def test_canon(tmp_path: T.Any) -> None:  #194 (line in Coconut source)
    path = tmp_path / "canon.mid"  #195 (line in Coconut source)
    unIO(canon.write(str(path), 1))  #196 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(str(path)))  #197 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #198 (line in Coconut source)
        _coconut_match_set_name_tracks = _coconut.unmatched  #198 (line in Coconut source)
        tracks = _coconut.unmatched  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #198 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #198 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi if TYPE_CHECKING or _coconut_type(Midi) is _coconut_type else _coconut_checkable(Midi)):  #198 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #198 (line in Coconut source)
                    _coconut_match_set_name_tracks = _coconut_match_temp_2[2]  #198 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_0:  #198 (line in Coconut source)
        tracks = _coconut_match_set_name_tracks  #198 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
        notes = [  #199 (line in Coconut source)
            [(m.channel, m.key) for _, m in track if (isinstance)(m, NoteOn)]  #200 (line in Coconut source)
            for track in tracks]  #201 (line in Coconut source)
        assert [len(track) for track in notes] == [32,] * 4  #203 (line in Coconut source)
        assert [track[0][1] for track in notes] == [72, 60, 60, 48]  #204 (line in Coconut source)
        assert len({channel for track in notes for channel, _ in track}) == 4  #205 (line in Coconut source)
    else:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #206 (line in Coconut source)
        other = _coconut_case_match_to_0  #206 (line in Coconut source)
        assert False, other  #207 (line in Coconut source)
    # as sound, it's louder once there's more than one voice
    duration, sound = renderSF(canon.canon(1), canon.players)  #209 (line in Coconut source)
    assert duration == pytest.approx(22.4)  #210 (line in Coconut source)
    heard = [*islice(sound.run(2000.0, repeat(())), 20000),]  #211 (line in Coconut source)
    assert 0.1 < max(heard[:1000]) < 0.3 < max(heard[10000:20000]) < 1  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canon)  #194 (line in Coconut source)


def test_pendulum(capsys: pytest.CaptureFixture[str]) -> None:  #215 (line in Coconut source)
    unIO(  #216 (line in Coconut source)
        withArgs(  #217 (line in Coconut source)
            ["25 cm, 10.05 s", "0.5 m, 14.2 s", "1000 mm, 0.3345 min"], pendulum.main()))  #218 (line in Coconut source)
    said = re.fullmatch(  #221 (line in Coconut source)
        r"g is (\S+) m/s\^2, give or take (\S+)\n", capsys.readouterr().out)  #222 (line in Coconut source)
    assert said is not None, TYPE_CHECKING or _coconut_assert_msg('said is not None', 'said', said)  #224 (line in Coconut source)
    assert float(said[1]) == pytest.approx(9.8, abs=0.3) and 0.01 < float(said[2]) < 0.5  #225 (line in Coconut source)
    assert ((_coconut.isinstance)(  #226 (line in Coconut source)
        raised(lambda: unIO(withArgs(["25 s, 10 cm",], pendulum.main()))),  #227 (line in Coconut source)
        SystemExit))  #228 (line in Coconut source)
    assert "unexpected \"s,\"" in capsys.readouterr().err  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pendulum)  #215 (line in Coconut source)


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
"""  #252 (line in Coconut source)


def test_fleet(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #255 (line in Coconut source)
    path = tmp_path / "fleet.dhall"  #256 (line in Coconut source)
    path.write_text(FLEET)  #257 (line in Coconut source)
    unIO(fleet.main(["Production", str(path)]))  #258 (line in Coconut source)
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
""".lstrip()  #275 (line in Coconut source)
    path.write_text(FLEET.replace('[ "db" ]', '[ "cache" ]'))  #276 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #277 (line in Coconut source)
    assert capsys.readouterr().err == "web needs cache, which isn't there\n"  #278 (line in Coconut source)
    path.write_text(FLEET.replace("replicas = 1\n", 'replicas = "1"\n'))  #279 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Staging", str(path)]))), SystemExit)  #280 (line in Coconut source)
    assert (  #281 (line in Coconut source)
        "List elements should all have the same type\n\n{ replicas : - Text"  #282 (line in Coconut source)
        in capsys.readouterr().err)  #283 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(fleet.main(["Testing", str(path)]))), SystemExit)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fleet)  #255 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #288 (line in Coconut source)
    flag = tmp_path / "flag"  #289 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #290 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #291 (line in Coconut source)
    unIO(run)  #292 (line in Coconut source)
    first = capsys.readouterr()  #293 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", TYPE_CHECKING or _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #294 (line in Coconut source)
    # once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #296 (line in Coconut source)
    flag.touch()  #297 (line in Coconut source)
    unIO(run)  #298 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #288 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #302 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #303 (line in Coconut source)
        nothing  #304 (line in Coconut source)
        if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body  #305 (line in Coconut source)
        else Just("no link"))))),  #306 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])), (  #308 (line in Coconut source)
        W.get("/2"),  #310 (line in Coconut source)
        W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")), (  #311 (line in Coconut source)
        W.get("/links"),  #314 (line in Coconut source)
        W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #315 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #318 (line in Coconut source)
        W.ResponseMatcher(  #319 (line in Coconut source)
            201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #320 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400), (  #323 (line in Coconut source)
        W.postHtmlForm("/", [("url", "http://b"),]),  #325 (line in Coconut source)
        W.ResponseMatcher(302, [("Location", "/"),]))])  #326 (line in Coconut source)
@_coconut_lazy_annotated  #329 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #329 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get(  #330 (line in Coconut source)
        "/1"))  #331 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #333 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        unIO(  #335 (line in Coconut source)
            withConnection(  #336 (line in Coconut source)
                ":memory:",  #337 (line in Coconut source)
                lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked))))  #338 (line in Coconut source)
        == ())  #341 (line in Coconut source)



@_coconut_tco  #345 (line in Coconut source)
def _seen(directory: str, session: T.Any) -> str:  #345 (line in Coconut source)
    """What the guestbook's page is after some requests."""  #346 (line in Coconut source)
    return _coconut_tail_call_of(unIO(guestbook.withGuestbook(directory, lambda acid:  #347 (line in Coconut source)
        ((bind)(guestbook.application(acid), _coconut_partial(W.runWaiSession, (seqM)(session, W.get("/"))))  #348 (line in Coconut source)
        ))).simpleBody.decode)()  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen)  #345 (line in Coconut source)


def test_expenses(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #352 (line in Coconut source)
    lines = [  #353 (line in Coconut source)
        "day,who,what,amount", "2027-01-03,Ann,Train,90", "2027-01-03,Bo,Lunch,24.50",  #354 (line in Coconut source)
        "2027-01-04,Cleo,Hotel,210", "2027-01-05,Ann,Skis,60.5"]  #355 (line in Coconut source)
    (tmp_path / "trip.csv").write_text("\n".join(lines), encoding="utf-8")  #357 (line in Coconut source)
    csv, xlsx = str(tmp_path / "trip.csv"), str(tmp_path / "trip.xlsx")  #358 (line in Coconut source)
    unIO(withArgs([csv, xlsx], expenses.main()))  #359 (line in Coconut source)
    unIO(withArgs([xlsx,], expenses.main()))  #360 (line in Coconut source)
    assert capsys.readouterr().out == "Bo pays Cleo 81.67\nBo pays Ann 22.16\n"  #361 (line in Coconut source)
    book = toXlsx((tmp_path / "trip.xlsx").read_bytes())  #362 (line in Coconut source)
    assert [  #363 (line in Coconut source)
        f"{showGregorian(x.day)},{x.who},{x.what},{x.amount:g}"  #364 (line in Coconut source)
        for x in expenses.expenses_from(book)  #365 (line in Coconut source)
        ] == ["2027-01-03,Ann,Train,90", "2027-01-03,Bo,Lunch,24.5", *lines[3:]]  #366 (line in Coconut source)
    assert book.sheets[1][1].cells[3, 2].formula == simpleCellFormula(  #367 (line in Coconut source)
        "SUMIF(Expenses!B:B,A3,Expenses!D:D)")  #368 (line in Coconut source)
    assert expenses.expenses_in(b"day,who,what,amount\nsoon,a,b,1") == Left(  #370 (line in Coconut source)
        "'soon' isn't a day, such as 2027-01-31")  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expenses)  #352 (line in Coconut source)


def test_guestbook(tmp_path: T.Any) -> None:  #375 (line in Coconut source)
    signing = lambda message, week: W.postHtmlForm("/", [  #376 (line in Coconut source)
        ("guest.name", "Ann"), ("guest.town", "Oslo"), ("guest.message", message),  #377 (line in Coconut source)
        ("guest.week", week)])  #378 (line in Coconut source)
    directory = str(tmp_path / "book")  #380 (line in Coconut source)
    first = _seen(directory, signing("I <3 it", "guest.week.2"))  #381 (line in Coconut source)
    assert "<blockquote><p>I &lt;3 it</p><cite>Ann, Oslo</cite></blockquote>" in first, TYPE_CHECKING or _coconut_assert_msg('"<blockquote><p>I &lt;3 it</p><cite>Ann, Oslo</cite></blockquote>" in first', 'first', first)  #382 (line in Coconut source)
    assert "digestive-functors-error" not in first, TYPE_CHECKING or _coconut_assert_msg('"digestive-functors-error" not in first', 'first', first)  #383 (line in Coconut source)
    wrong = (bind)(signing("Sell <b>pills</b>", "guest.week.0"),  #384 (line in Coconut source)
        (lambda r: pure(r.simpleBody.decode())))  #385 (line in Coconut source)
    refused = unIO(guestbook.withGuestbook(directory, lambda acid:  #387 (line in Coconut source)
        ((bind)(guestbook.application(acid), _coconut_partial(W.runWaiSession, wrong)))))  #388 (line in Coconut source)
    assert "Count again." in refused and "Sell &lt;b&gt;pills" in refused  #390 (line in Coconut source)
    again = _seen(directory, W.get("/"))  #391 (line in Coconut source)
    assert again.count("<blockquote>") == 1 and "Ann, Oslo" in again  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_guestbook)  #375 (line in Coconut source)


def test_old_guestbook_entries() -> None:  #395 (line in Coconut source)
    old = safePut(guestbook.Entry_v1("Ann", "Hi"))  #396 (line in Coconut source)
    assert runGet(safeGet(guestbook.Entry), runPut(old)) == Right(  #397 (line in Coconut source)
        guestbook.Entry("Ann", nothing, "Hi"))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_old_guestbook_entries)  #395 (line in Coconut source)


def test_todo() -> None:  #402 (line in Coconut source)
    commands = [  #403 (line in Coconut source)
        ["add", "Write a server"],  #404 (line in Coconut source)
        ["add", "Write a client"],  #405 (line in Coconut source)
        ["done", "1"],  #406 (line in Coconut source)
        ["list",],  #407 (line in Coconut source)
        ["list", "all"],  #408 (line in Coconut source)
        ["done", "7"],  #409 (line in Coconut source)
        ["what",]]  #410 (line in Coconut source)
    answers = unIO(withApplication(  #412 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #413 (line in Coconut source)
        lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #414 (line in Coconut source)
    assert answers[:5] == [  #416 (line in Coconut source)
        "1. [ ] Write a server",  #417 (line in Coconut source)
        "2. [ ] Write a client",  #418 (line in Coconut source)
        "Done",  #419 (line in Coconut source)
        "2. [ ] Write a client",  #420 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #421 (line in Coconut source)
    assert "404" in answers[5], TYPE_CHECKING or _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #423 (line in Coconut source)
    assert answers[6].startswith("Usage")  #424 (line in Coconut source)
    assert list(todo.document.paths) == ["/items", "/items/{id}"]  #425 (line in Coconut source)
    assert unIO(withApplication(  #426 (line in Coconut source)
        todo.newStore.__fmap__(todo.app),  #427 (line in Coconut source)
        lambda port: httpBS(parseRequest_(f"http://localhost:{port}/openapi.json"))  #428 (line in Coconut source)
        )).responseBody == encode(todo.document)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #402 (line in Coconut source)


@do  #432 (line in Coconut source)
@_coconut_lazy_annotated  #433 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #433 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #434 (line in Coconut source)

    @do  #436 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #437 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #437 (line in Coconut source)
        await sendTextData(a, "ann")  #438 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #439 (line in Coconut source)

        @do  #441 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #442 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #442 (line in Coconut source)
            await sendTextData(b, "ann")  #443 (line in Coconut source)
            taken = await receive(b)  #444 (line in Coconut source)
            await sendTextData(b, "bob")  #445 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #446 (line in Coconut source)
            joined = await receive(a)  #447 (line in Coconut source)
            await sendTextData(a, "hi")  #448 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #449 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #451 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #452 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #454 (line in Coconut source)



def test_chat() -> None:  #457 (line in Coconut source)
    port, sock = unIO(openFreePort())  #458 (line in Coconut source)
    sock.close()  #459 (line in Coconut source)
    room = unIO(chat.newRoom)  #460 (line in Coconut source)
    said = unIO(  #461 (line in Coconut source)
        withAsync(  #462 (line in Coconut source)
            runServer("127.0.0.1", port, _coconut_partial(chat.app, room)),  #463 (line in Coconut source)
            lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #464 (line in Coconut source)
    assert said == [  #467 (line in Coconut source)
        "Here: ann",  #468 (line in Coconut source)
        "ann joined",  #469 (line in Coconut source)
        "There's already a ann here",  #470 (line in Coconut source)
        "Here: ann, bob",  #471 (line in Coconut source)
        "bob joined",  #472 (line in Coconut source)
        "bob joined",  #473 (line in Coconut source)
        "ann: hi",  #474 (line in Coconut source)
        "ann: hi", "bob left"]  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #457 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #479 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #480 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #481 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #482 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #483 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #485 (line in Coconut source)
        """Which pages it wrote."""  #486 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #487 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #488 (line in Coconut source)
        return {  #489 (line in Coconut source)
            name  #490 (line in Coconut source)
            for name in _public()  #491 (line in Coconut source)
            if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #492 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #485 (line in Coconut source)


    @_coconut_tco  #495 (line in Coconut source)
    def _public() -> T.List[str]:  #495 (line in Coconut source)
        if os.path.exists("public"):  #496 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #496 (line in Coconut source)
        return []  #496 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #495 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #499 (line in Coconut source)
    assert (  #500 (line in Coconut source)
        read("public/one.html")  #501 (line in Coconut source)
        == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n")  #502 (line in Coconut source)
    assert read("public/index.html") == (  #504 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #505 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #506 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #508 (line in Coconut source)
    first = built()  #509 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #510 (line in Coconut source)
    second = built()  #511 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #512 (line in Coconut source)
    third = built()  #513 (line in Coconut source)
    write("pages/three.md", "# Third")  #514 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #515 (line in Coconut source)
        {"one.html"},  #516 (line in Coconut source)
        {"one.html", "index.html"},  #517 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #518 (line in Coconut source)
        {"three.html", "index.html"},  #519 (line in Coconut source)
        set()]  #520 (line in Coconut source)
    build(site.rules(), "clean")  #522 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #479 (line in Coconut source)


def test_board() -> None:  #526 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #527 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #528 (line in Coconut source)
    end = press(  #529 (line in Coconut source)
        app,  #530 (line in Coconut source)
        start,  #531 (line in Coconut source)
        KDown(),  #532 (line in Coconut source)
        ">",  #533 (line in Coconut source)
        ">",  #534 (line in Coconut source)
        "a",  #535 (line in Coconut source)
        *"rest",  #536 (line in Coconut source)
        KEnter(),  #537 (line in Coconut source)
        "\t",  #538 (line in Coconut source)
        "a",  #539 (line in Coconut source)
        *"no",  #540 (line in Coconut source)
        KEsc(),  #541 (line in Coconut source)
        "?",  #542 (line in Coconut source)
        "d",  #543 (line in Coconut source)
        "q")  #544 (line in Coconut source)
    assert board.tasksOf(end) == {  #546 (line in Coconut source)
        "To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #547 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #549 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #526 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #553 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #554 (line in Coconut source)
    main = withArgs(  #555 (line in Coconut source)
        [str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #556 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(main)), SystemExit)  #558 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #553 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #562 (line in Coconut source)
    database = str(tmp_path / "library.db")  #563 (line in Coconut source)

    @_coconut_tco  #565 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #565 (line in Coconut source)
        """What a command writes, or its error."""  #566 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #567 (line in Coconut source)
        out, err = capsys.readouterr()  #568 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #569 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #565 (line in Coconut source)


    assert (  #571 (line in Coconut source)
        [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")]  #572 (line in Coconut source)
        == [[], []])  #573 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #575 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #576 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #577 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #578 (line in Coconut source)
    listed = said("books")  #579 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", TYPE_CHECKING or _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #580 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #581 (line in Coconut source)
    assert said("late") == []  #582 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [  #583 (line in Coconut source)
        [], ["Emma isn't lent to anyone",]]  #584 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #586 (line in Coconut source)
    long_ago = unIO(  #587 (line in Coconut source)
        runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #588 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #562 (line in Coconut source)


@pytest.mark.skipif(not can_run, reason="there's no PostgreSQL server")  #593 (line in Coconut source)
@_coconut_lazy_annotated  #594 (line in Coconut source)
def test_tasks(capsys: pytest.CaptureFixture[str]) -> None:  #594 (line in Coconut source)
    with PostgresServer() as server:  #595 (line in Coconut source)
        @_coconut_tco  #596 (line in Coconut source)
        def said(*args: str) -> T.List[str]:  #596 (line in Coconut source)
            unIO(withArgs([server.connstr, *args], tasks.main))  #597 (line in Coconut source)
            return _coconut_tail_call_of(capsys.readouterr().out.splitlines)()  #598 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #596 (line in Coconut source)


        consume(  #600 (line in Coconut source)
            (said("add", "total", encode({"numbers": [1, n]}).decode()) for n in range(20)))  #601 (line in Coconut source)
        said("add", "greet", '{"name": "Ann"}')  #603 (line in Coconut source)
        said("add", "total", '{"name": "Bob"}')  #604 (line in Coconut source)
        assert said("about", "name") == [  #605 (line in Coconut source)
            'greet {"name":"Ann"}: waiting', 'total {"name":"Bob"}: waiting']  #606 (line in Coconut source)
        # (one task fails, and is tried three times)
        assert said("work", "4") == ["did 24 tasks",]  #609 (line in Coconut source)
        listed = said("list")  #610 (line in Coconut source)
        assert listed[:20] == [  #611 (line in Coconut source)
            f'total {{"numbers":[1,{n}]}}: {n + 1}' for n in range(20)]  #612 (line in Coconut source)
        assert listed[20:] == [  #614 (line in Coconut source)
            'greet {"name":"Ann"}: "Hello, Ann!"', 'total {"name":"Bob"}: failed 3 times']  #615 (line in Coconut source)



def test_blog(capsys: pytest.CaptureFixture[str]) -> None:  #619 (line in Coconut source)
    unIO(blog.main)  #620 (line in Coconut source)
    page, stats = capsys.readouterr()  #621 (line in Coconut source)
    assert "<h2>Applicative functors</h2>" in page and "<h2>Sourdough</h2>" not in page  #622 (line in Coconut source)
    assert "<li>Folding (4)</li>" in page and "<li>haskell (3)</li>" in page  #623 (line in Coconut source)
    # everything that's needed is fetched in three rounds, and nothing is fetched twice
    rounds = stats.splitlines()  #625 (line in Coconut source)
    assert [line.split(" - ")[1].split(" (")[0] for line in rounds] == [  #626 (line in Coconut source)
        "BlogReq: 1 fetches", "BlogReq: 10 fetches", "BlogReq: 3 fetches"]  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blog)  #619 (line in Coconut source)


def test_bouncing(tmp_path: T.Any) -> None:  #631 (line in Coconut source)
    pictures = list(bouncing.frames(0.4, 8))  #632 (line in Coconut source)
    assert (  #633 (line in Coconut source)
        len(pictures) == 10  #634 (line in Coconut source)
        and {(img.imageWidth, img.imageHeight) for img in pictures} == {(32, 24)})  #635 (line in Coconut source)
    # each ball is in every picture
    assert all((set(bouncing.COLORS) < set(pixels(img)) for img in pictures))  #638 (line in Coconut source)
    path = tmp_path / "balls.gif"  #639 (line in Coconut source)
    _coconut_case_match_to_1 = writeGifAnimation(str(path), 4, LoopingForever(), pictures)  #640 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #641 (line in Coconut source)
    if TYPE_CHECKING:  #641 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #641 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #641 (line in Coconut source)
        problem = _coconut.unmatched  #641 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #641 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #641 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #641 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #641 (line in Coconut source)
            _coconut_case_match_check_1 = True  #641 (line in Coconut source)
    if _coconut_case_match_check_1:  #641 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #641 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #641 (line in Coconut source)
        pytest.fail(problem)  #642 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #643 (line in Coconut source)
        if TYPE_CHECKING:  #643 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #643 (line in Coconut source)
            _coconut_match_set_name_writes = _coconut.unmatched  #643 (line in Coconut source)
            writes = _coconut.unmatched  #643 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #643 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #643 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #643 (line in Coconut source)
                _coconut_match_set_name_writes = _coconut_match_temp_4[0]  #643 (line in Coconut source)
                _coconut_case_match_check_1 = True  #643 (line in Coconut source)
        if _coconut_case_match_check_1:  #643 (line in Coconut source)
            writes = _coconut_match_set_name_writes  #643 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #643 (line in Coconut source)
            unIO(writes)  #644 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #640 (line in Coconut source)
        if TYPE_CHECKING:  #640 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #640 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #640 (line in Coconut source)
                _coconut.match_already_handled()  #640 (line in Coconut source)
            else:  #640 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #640 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #640 (line in Coconut source)

    assert decodeGifImages(path.read_bytes()) == Right(pictures)  #645 (line in Coconut source)
    # a ball lands lower each time, and then lies there
    heights = list(embed(bouncing.bouncing(1.0, 0.0), deltaEncode(0.01, [(),] * 1000)))  #647 (line in Coconut source)
    assert heights[0] == 1 and max(heights[200:]) < 0.5 and heights[-1] == 0  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bouncing)  #631 (line in Coconut source)


def test_snake(tmp_path: T.Any) -> None:  #651 (line in Coconut source)
    games = snake.played(seed=1, moves=150)  #652 (line in Coconut source)
    assert len(games) == 150 and len(games[-1].snake) > 8  #653 (line in Coconut source)
    assert all((len(set(x.snake)) == len(x.snake) for x in games))  #654 (line in Coconut source)
    # it can't turn back, and the wall ends the game
    start = games[0]._replace(  #656 (line in Coconut source)
        food=(-9, -9), way=(1, 0), next_way=(1, 0), snake=[(0, 0), (-1, 0)])  #657 (line in Coconut source)

    @_coconut_tco  #660 (line in Coconut source)
    def pressed(key: T.Any, game: T.Any) -> T.Any:  #660 (line in Coconut source)
        return _coconut_tail_call_of(snake.handle)(EventKey(Special(key), Down(), Modifiers(), (0, 0)), game)  #661 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pressed, None, lambda: {"T": lambda: T})  #660 (line in Coconut source)


    assert pressed(KeyLeft(), start) == start  #663 (line in Coconut source)
    up = _coconut_iter_getitem(iterate(_coconut_partial(snake.step, 0), pressed(KeyUp(), start)), 12)  #664 (line in Coconut source)
    assert up.isOver and up.snake == [(0, 10), (0, 9)]  #665 (line in Coconut source)
    assert (  #666 (line in Coconut source)
        len(pressed(KeySpace(), up).snake) == 3 and pressed(KeySpace(), start) == start)  #667 (line in Coconut source)
    img = pictureToImage((480, 500), white, snake.drawn(up))  #669 (line in Coconut source)
    assert pixelAt(img, 240, 50)[:3] == (128, 128, 128)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_snake)  #651 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #673 (line in Coconut source)
    @_coconut_tco  #674 (line in Coconut source)
    def drawn(name: str) -> str:  #674 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #675 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #676 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)("utf-8")  #677 (line in Coconut source)

    # 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #674 (line in Coconut source)


    tree = drawn("tree")  #680 (line in Coconut source)
    assert (  #681 (line in Coconut source)
        tree.count("<text") == 11  #682 (line in Coconut source)
        and tree.count("<path") == 11 + 10 * 3  #683 (line in Coconut source)
        and ">5 2 8 1 9 3<" in tree)  #684 (line in Coconut source)
    # 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #673 (line in Coconut source)


def test_essays(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #690 (line in Coconut source)
    (tmp_path / "2024-05-01-on-tea.md").write_text(  #691 (line in Coconut source)
        "---\ntitle: On tea\ntags: drinks, good habits\n---\nIt's *hot*.\n\n<!--more-->\n\nVery.\n")  #692 (line in Coconut source)
    (tmp_path / "2024-06-02-on-rain.md").write_text(  #694 (line in Coconut source)
        "---\ntitle: On rain\n---\nIt's wet. See [tea](/2024-05-01-on-tea.html).\n")  #695 (line in Coconut source)

    def said(*args: str) -> str:  #698 (line in Coconut source)
        ended = raised(lambda: unIO(withArgs([str(tmp_path), *args], essays.main)))  #699 (line in Coconut source)
        out = capsys.readouterr().out  #700 (line in Coconut source)
        assert (_coconut.isinstance)(ended, SystemExit) and ended.code in (0, None), out  #701 (line in Coconut source)
        return out  #702 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str})  #698 (line in Coconut source)


    made = lambda name: (tmp_path / "_site" / name).read_text("utf-8")  #704 (line in Coconut source)
    said("build")  #705 (line in Coconut source)
    assert "<p>It’s <em>hot</em>.</p>" in made("2024-05-01-on-tea.html")  #706 (line in Coconut source)
    assert 'May 1, 2024, about <a title="' in made("2024-05-01-on-tea.html")  #707 (line in Coconut source)
    assert '<p class="about">June 2, 2024</p>' in made("2024-06-02-on-rain.html")  #708 (line in Coconut source)
    index = made("index.html")  #709 (line in Coconut source)
    assert (  #710 (line in Coconut source)
        index.index("On rain") < index.index("On tea") < index.index("good habits (1)"))  #711 (line in Coconut source)
    topic = made("topics/good-habits.html")  #713 (line in Coconut source)
    assert (  #714 (line in Coconut source)
        '<a href="../2024-05-01-on-tea.html">On tea</a>' in topic  #715 (line in Coconut source)
        and "On rain" not in topic)  #716 (line in Coconut source)
    assert "hot" in made("feed.xml") and "Very" not in made("feed.xml")  #718 (line in Coconut source)
    assert "max-width" in made("style.css")  #719 (line in Coconut source)
    said("check", "--internal-links")  #720 (line in Coconut source)
    assert "updated" not in said("build")  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_essays)  #690 (line in Coconut source)


def test_imports(tmp_path: T.Any) -> None:  #724 (line in Coconut source)
    package = tmp_path / "shop"  #725 (line in Coconut source)
    (package / "pages").mkdir(parents=True)  #726 (line in Coconut source)
    codes = {  #727 (line in Coconut source)
        "__init__.py": "from .pages import home\n",  #728 (line in Coconut source)
        "money.py": "import json\n",  #729 (line in Coconut source)
        "stock.py": "from shop.money import price\n",  #730 (line in Coconut source)
        "pages/__init__.py": "",  #731 (line in Coconut source)
        "pages/home.py": "from .. import stock\nfrom ..money import price\n"}  #732 (line in Coconut source)
    consume(((package / name).write_text(code) for name, code in codes.items()))  #734 (line in Coconut source)
    output = tmp_path / "shop.gv"  #735 (line in Coconut source)
    unIO(withArgs([str(package), str(output)], imports.main()))  #736 (line in Coconut source)
    edges = [  #737 (line in Coconut source)
        line.strip().split(" [")[0]  #738 (line in Coconut source)
        for line in output.read_text("utf-8").splitlines()  #739 (line in Coconut source)
        if "->" in line]  #740 (line in Coconut source)
    assert edges == [  #742 (line in Coconut source)
        "shop -> \"shop.pages.home\";",  #743 (line in Coconut source)
        "\"shop.pages.home\" -> \"shop.stock\";",  #744 (line in Coconut source)
        "\"shop.stock\" -> \"shop.money\";"]  #745 (line in Coconut source)
    assert "subgraph \"cluster_shop.pages\"" in output.read_text("utf-8")  #747 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(withArgs([], imports.main()))), SystemExit)  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_imports)  #724 (line in Coconut source)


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
"""  #761 (line in Coconut source)


def test_sudoku(tmp_path, capsys) -> None:  #764 (line in Coconut source)
    puzzle = tmp_path / "puzzle.txt"  #765 (line in Coconut source)
    puzzle.write_text(_SUDOKU)  #766 (line in Coconut source)
    unIO(withArgs([str(puzzle),], sudoku.main()))  #767 (line in Coconut source)
    drawn = capsys.readouterr().out  #768 (line in Coconut source)
    assert drawn.startswith("5 3 4 | 6 7 8 | 9 1 2\n") and "only solution" not in drawn  #769 (line in Coconut source)
    solved = sudoku.parse(drawn)  #770 (line in Coconut source)
    digits = set(range(1, 10))  #771 (line in Coconut source)
    assert solved is not None and all((set(row) == digits for row in solved))  #772 (line in Coconut source)
    assert all((set(column) == digits for column in zip(*solved)))  #773 (line in Coconut source)
    assert all(  #774 (line in Coconut source)
        (a in (0, b) for row, given in zip(solved, ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (sudoku.parse(_SUDOKU),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(sudoku.parse(_SUDOKU))))  #775 (line in Coconut source)
        for b, a in zip(row, given)))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudoku)  #764 (line in Coconut source)


_ORDERS = """day,region,product,price,amount
2026-01-02,north,tea,4.5,3
2026-01-02,south,coffee,,2
2026-01-03,south,coffee,6,1
2026-01-03,north,cake,3.25,10
2026-01-04,south,tea,5,4
2026-01-05,east,coffee,7,8
"""  #787 (line in Coconut source)


def test_orders(tmp_path, capsys) -> None:  #790 (line in Coconut source)
    path = tmp_path / "orders.csv"  #791 (line in Coconut source)
    path.write_text(_ORDERS)  #792 (line in Coconut source)
    unIO(withArgs([str(path),], orders.main()))  #793 (line in Coconut source)
    drawn = capsys.readouterr().out  #794 (line in Coconut source)
    # (the coffee without a price costs 6.5, between the others)
    assert "coffee  | 11   | 75.00  | 53%" in drawn, TYPE_CHECKING or _coconut_assert_msg('"coffee  | 11   | 75.00  | 53%" in drawn', 'drawn', drawn)  #796 (line in Coconut source)
    assert "north  | cake    | 32.50" in drawn and "sum(earned) by product" in drawn  #797 (line in Coconut source)
    path.write_text("day,region\n2026-01-02,north\n")  #798 (line in Coconut source)
    assert raised(lambda: unIO(withArgs([str(path),], orders.main()))) is not None  #799 (line in Coconut source)
    assert "no column for amount, price, product" in capsys.readouterr().err  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_orders)  #790 (line in Coconut source)


def test_sudokus_that_arent() -> None:  #803 (line in Coconut source)
    assert sudoku.parse("123") is None  #804 (line in Coconut source)
    empty = [[0,] * 9 for _ in range(9)]  #805 (line in Coconut source)
    assert "This isn't the only solution" in unIO(sudoku.report(empty))  #806 (line in Coconut source)
    twice = [[1, 1] + [0,] * 7,] + empty[1:]  #807 (line in Coconut source)
    assert unIO(sudoku.report(twice)) == "There's no solution.\n"  #808 (line in Coconut source)


# A worker whose first text is its last:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sudokus_that_arent)  #803 (line in Coconut source)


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
"""  #824 (line in Coconut source)


@pytest.mark.parametrize("dying", [0, 1, 2])  #827 (line in Coconut source)
@_coconut_lazy_annotated  #828 (line in Coconut source)
def test_counting(dying: int) -> None:  #828 (line in Coconut source)
    texts = ["a b", "b c", "c d e", "a", ""] * 3  #829 (line in Coconut source)
    started: T.List[T.Any] = []  #830 (line in Coconut source)

    def start(there: T.Any) -> T.Any:  #832 (line in Coconut source)
        address = there.nodeAddress.endPointAddressToByteString.decode()  #833 (line in Coconut source)
        started.append(subprocess.Popen([sys.executable, "-c", _DYING, address] if len(started) < dying else [sys.executable, "-m", "prelude.examples.counting", "--worker", address]))  # NOQA (what the test records)  #834 (line in Coconut source)
        return started  #838 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T})  #832 (line in Coconut source)


    counts = unIO(counting.with_node(counting.master(  #840 (line in Coconut source)
        dying + 1, texts, lambda there: IO(lambda: start(there)))))  #841 (line in Coconut source)
    assert counts == {"a": 6, "b": 6, "c": 6, "d": 3, "e": 3}  #843 (line in Coconut source)
    assert sorted((program.wait(timeout=60) for program in started)) == [0,] + [1,] * dying  #844 (line in Coconut source)



def test_theater() -> None:  #847 (line in Coconut source)
    names = ["Ada", "Alan", "Grace", "Kurt", "Emmy", "Haskell"]  #848 (line in Coconut source)
    papers, repairs = unIO(theater.on_a_node(theater.evening(5, names)))  #849 (line in Coconut source)
    tickets = [paper for paper in papers if paper.startswith("[")]  #850 (line in Coconut source)
    assert sorted((paper.rstrip(" ]")[-1] for paper in tickets)) == [*"12345",]  #851 (line in Coconut source)
    assert sum((paper.endswith("goes home: sold out") for paper in papers)) == 1  #852 (line in Coconut source)
    # (two tickets each time)
    assert repairs == 2, TYPE_CHECKING or _coconut_assert_msg('repairs == 2', 'repairs', repairs)  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_theater)  #847 (line in Coconut source)


def test_recipes() -> None:  #857 (line in Coconut source)
    @_coconut_tco  #858 (line in Coconut source)
    def seen(path: str) -> str:  #858 (line in Coconut source)
        return _coconut_tail_call_of(unIO(  #858 (line in Coconut source)
            (bind)(recipes.application(), _coconut_partial(W.runWaiSession, W.get(path)))  #859 (line in Coconut source)
            ).simpleBody.decode)()  #860 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen, None, lambda: {"str": lambda: str})  #858 (line in Coconut source)


    assert '<li><a href="/recipe/pancakes/2">Pancakes</a>' in seen("/")  #862 (line in Coconut source)
    page = seen("/recipe/pancakes/4")  #863 (line in Coconut source)
    assert '<td class="amount">300 g</td>' in page and "(or &lt; 3)" in page  #864 (line in Coconut source)
    assert '<a class="chosen" href="/recipe/pancakes/4">4</a>' in page, TYPE_CHECKING or _coconut_assert_msg('\'<a class="chosen" href="/recipe/pancakes/4">4</a>\' in page', 'page', page)  #865 (line in Coconut source)
    assert '<link rel="stylesheet" href="/style.css">' in page, TYPE_CHECKING or _coconut_assert_msg('\'<link rel="stylesheet" href="/style.css">\' in page', 'page', page)  #866 (line in Coconut source)
    assert seen("/recipe/pizza/4") == seen("/recipe/soup/0") == seen("/nothing")  #867 (line in Coconut source)
    style = seen("/style.css")  #868 (line in Coconut source)
    assert "nav a.chosen,p a.chosen{font-weight:bold}" in style, TYPE_CHECKING or _coconut_assert_msg('"nav a.chosen,p a.chosen{font-weight:bold}" in style', 'style', style)  #869 (line in Coconut source)
    assert "nav a,p a{padding:0 0.5em;border:1px solid #000;border-radius:4px}" in style, TYPE_CHECKING or _coconut_assert_msg('"nav a,p a{padding:0 0.5em;border:1px solid #000;border-radius:4px}" in style', 'style', style)  #870 (line in Coconut source)
    assert 'classList.toggle("done")' in seen("/script.js")  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recipes)  #857 (line in Coconut source)


def test_logo(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #874 (line in Coconut source)
    squares = logo.draw(  #875 (line in Coconut source)
        "repeat 4 [forward 10 right 90]  penup forward 5 pendown color red back 2")  #876 (line in Coconut source)
    assert (isinstance)(squares, Right) and len(squares.x) == 5  #878 (line in Coconut source)
    assert [line.color for line in squares.x] == ["black",] * 4 + ["red",]  #879 (line in Coconut source)
    last = squares.x[-1]  #880 (line in Coconut source)
    assert (*last.start, *last.end) == pytest.approx((5, 0, 3, 0))  #881 (line in Coconut source)
    assert [  #882 (line in Coconut source)
        logo.draw(text).x  #883 (line in Coconut source)
        for text in ("hop", "forward :x", "right 1 / 0", "to f :x end f")  #884 (line in Coconut source)
        ] == [  #885 (line in Coconut source)
        "there's no procedure hop",  #886 (line in Coconut source)
        "there's no :x here",  #887 (line in Coconut source)
        "division by zero",  #888 (line in Coconut source)
        "f takes 1 arguments, not 0"]  #889 (line in Coconut source)
    source, target = tmp_path / "tree.logo", tmp_path / "tree.svg"  #891 (line in Coconut source)
    source.write_text(  #892 (line in Coconut source)
        (("" if (__coconut_none_coalesce_0__ := logo.__doc__) is None else __coconut_none_coalesce_0__)).split("for example,")[1].split("There are")[0],  #893 (line in Coconut source)
        encoding="utf-8")  #894 (line in Coconut source)
    unIO(logo.convert(str(source), str(target)))  #896 (line in Coconut source)
    assert capsys.readouterr().out == f"{target}: 2046 lines\n"  #897 (line in Coconut source)
    assert target.read_text(encoding="utf-8").count('stroke="green"') == 2046  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logo)  #874 (line in Coconut source)


def test_auction() -> None:  #901 (line in Coconut source)
    @do  #902 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #903 (line in Coconut source)
    async def sale(conn: T.Any) -> IO[T.Any]:  #903 (line in Coconut source)
        ask = _coconut_partial(nonStreaming, conn)  #904 (line in Coconut source)
        await ask(auction.sell, auction.Sale("clock", 0.5))  #905 (line in Coconut source)
        watcher = await async_(serverStreaming(  #906 (line in Coconut source)
            conn, auction.watch, auction.Thing("clock"), collect))  #907 (line in Coconut source)
        for_sale = _coconut_partial(auction.Offer, "clock")  #909 (line in Coconut source)
        results = await mapM(lambda offer: try_(ask(auction.bid, offer), GrpcException), [  #910 (line in Coconut source)
            for_sale("Ann", 5),  #911 (line in Coconut source)
            for_sale("Bo", 5),  #912 (line in Coconut source)
            for_sale("Bo", 7),  #913 (line in Coconut source)
            auction.Offer("vase", "Bo", 1)])  #914 (line in Coconut source)
        seen = await wait(watcher)  #916 (line in Coconut source)
        late = await try_(ask(auction.bid, for_sale("Ann", 9)), GrpcException)  #917 (line in Coconut source)
        return pure((results, seen, late))  #918 (line in Coconut source)


    @do  #920 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #921 (line in Coconut source)
    async def running(server: T.Any) -> IO[T.Any]:  #921 (line in Coconut source)
        port = await getServerPort(server)  #922 (line in Coconut source)
        return auction.ask(sale, port)  #923 (line in Coconut source)


    results, seen, late = unIO(auction.auction().__bind__(  #925 (line in Coconut source)
        lambda made: forkServer(defaultHTTP2Settings, auction.on_port(0), made, running)))  #926 (line in Coconut source)
    lot = _coconut_partial(auction.Lot, "clock")  #928 (line in Coconut source)
    message = (  #929 (line in Coconut source)
        lambda result: result.x.grpcErrorMessage.x if (isinstance)(result, Left) else result.x)  #930 (line in Coconut source)
    assert [message(result) for result in (*results, late)] == [  #932 (line in Coconut source)
        lot("Ann", 5),  #933 (line in Coconut source)
        "Ann bids 5 already",  #934 (line in Coconut source)
        lot("Bo", 7),  #935 (line in Coconut source)
        "nobody sells vase",  #936 (line in Coconut source)
        "Bo got it"]  #937 (line in Coconut source)
    # (whoever watches can miss some of the bids, but not the last)
    assert seen[-1] == lot("Bo", 7, True) and len(seen) == len(frozenset(seen))  #940 (line in Coconut source)
    assert auction.described(seen[-1]) == "clock: 7 from Bo, sold"  #941 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auction)  #901 (line in Coconut source)


def test_auction_proto_file() -> None:  #944 (line in Coconut source)
    parsed = parseProto(auction.proto_file())  #945 (line in Coconut source)
    assert (isinstance)(parsed, Right)  #946 (line in Coconut source)
    assert "  rpc Watch (Thing) returns (stream Lot);\n" in auction.proto_file()  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auction_proto_file)  #944 (line in Coconut source)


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
"""  #1008 (line in Coconut source)


def test_translate(monkeypatch: pytest.MonkeyPatch) -> None:  #1011 (line in Coconut source)
    code = translate.translated(defaultParseMode, SHAPES)  #1012 (line in Coconut source)
    assert "    case(n if even(n)) = [n, *collatz(n // 2)]\n" in code, TYPE_CHECKING or _coconut_assert_msg('"    case(n if even(n)) = [n, *collatz(n // 2)]\\n" in code', 'code', code)  #1013 (line in Coconut source)
    assert "total: Shape[] -> float = sum .. map$(area)\n" in code, TYPE_CHECKING or _coconut_assert_msg('"total: Shape[] -> float = sum .. map$(area)\\n" in code', 'code', code)  #1014 (line in Coconut source)
    assert "case def insert[A]:\n    type(x: A, t: Tree[A]) -> Tree[A]\n" in code, TYPE_CHECKING or _coconut_assert_msg('"case def insert[A]:\\n    type(x: A, t: Tree[A]) -> Tree[A]\\n" in code', 'code', code)  #1015 (line in Coconut source)
    made = compiled(monkeypatch, code, "shapes")  #1016 (line in Coconut source)
    assert made["collatz"](6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]  #1017 (line in Coconut source)
    assert made["sorted"]([3, 1, 2, 1]) == [1, 2, 3]  #1018 (line in Coconut source)
    assert made["total"]([made["Circle"](1.0), made["Rect"](2.0, 3.0)]) == 9  #1019 (line in Coconut source)
    assert made["Circle"](2.0) < made["Rect"](1.0, 1.0)  #1020 (line in Coconut source)
    assert made["quicksort"]([3, 1, 2, 3]) == [1, 2, 3, 3]  #1021 (line in Coconut source)
    assert [made["describe"](m) for m in [Just(3), nothing]] == ["it's -3", "nothing"]  #1022 (line in Coconut source)
    assert made["sums"]([(1, 2), (3, 4)]) == [3, 7]  #1023 (line in Coconut source)
    assert made["power"](2, 3) == 61  #1024 (line in Coconut source)
    assert made["small"] == [1, 2, 3, 3, 3]  #1025 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_translate)  #1011 (line in Coconut source)


def test_translate_something_else(  #1028 (line in Coconut source)
    tmp_path: T.Any,  #1029 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #1030 (line in Coconut source)
    ) -> None:  #1031 (line in Coconut source)
    path = tmp_path / "Main.hs"  #1032 (line in Coconut source)
    path.write_text("x = 1\n\nmain = do\n  print x\n", encoding="utf-8")  #1033 (line in Coconut source)
    problem = raised(lambda: unIO(withArgs([str(path),], translate.main())))  #1034 (line in Coconut source)
    assert str(problem).endswith("Main.hs:3:8: can't translate do print x")  #1035 (line in Coconut source)
    path.write_text("x = 1\n", encoding="utf-8")  #1036 (line in Coconut source)
    unIO(withArgs([str(path),], translate.main()))  #1037 (line in Coconut source)
    assert capsys.readouterr().out.endswith("x = 1\n")  #1038 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_translate_something_else)  #1028 (line in Coconut source)
