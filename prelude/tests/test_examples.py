#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x35959828

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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

import pytest  #8 (line in Coconut source)

from prelude import IO  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import bind  #10 (line in Coconut source)
from prelude import either  #10 (line in Coconut source)
from prelude import error  #10 (line in Coconut source)
from prelude import mapM  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import seqM  #10 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #11 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #11 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #15 (line in Coconut source)
from prelude.examples import bank  #16 (line in Coconut source)
from prelude.examples import board  #16 (line in Coconut source)
from prelude.examples import chat  #16 (line in Coconut source)
from prelude.examples import checks  #16 (line in Coconut source)
from prelude.examples import drawing  #16 (line in Coconut source)
from prelude.examples import jobs  #16 (line in Coconut source)
from prelude.examples import language  #16 (line in Coconut source)
from prelude.examples import library  #16 (line in Coconut source)
from prelude.examples import links  #16 (line in Coconut source)
from prelude.examples import site  #16 (line in Coconut source)
from prelude.examples import todo  #16 (line in Coconut source)
from prelude.examples.report import main as report_main  #17 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #18 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #20 (line in Coconut source)
from prelude.System.Environment import withArgs  #21 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #22 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #22 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #23 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #23 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #23 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #23 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #23 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #24 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #25 (line in Coconut source)
from prelude.tests.brick_helpers import press  #26 (line in Coconut source)
from prelude.tests.helpers import raised  #27 (line in Coconut source)
from prelude.tests.shake_helpers import build  #28 (line in Coconut source)
from prelude.tests.shake_helpers import read  #28 (line in Coconut source)
from prelude.tests.shake_helpers import write  #28 (line in Coconut source)


def test_language() -> None:  #31 (line in Coconut source)
    programs = [  #32 (line in Coconut source)
        "1 + 2 * 3",  #33 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #34 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #35 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #36 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #37 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #39 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #40 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #41 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #42 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #31 (line in Coconut source)


def test_language_lines(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:  #47 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #48 (line in Coconut source)
    unIO(language.interactive)  #49 (line in Coconut source)
    assert capsys.readouterr().out == (  #50 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #51 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #53 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #47 (line in Coconut source)


def test_jobs() -> None:  #57 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all(  #58 (line in Coconut source)
        [jobs.Job("a", 1), jobs.Job("b", 60000), jobs.Job("c", 1, fails=True), jobs.Job("d", 2)], limit=1000))  #59 (line in Coconut source)
    assert reports == ["a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #61 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #62 (line in Coconut source)
    assert finished == 2, _coconut_assert_msg('finished == 2', 'finished', finished)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #57 (line in Coconut source)


def test_bank() -> None:  #66 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #66 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #70 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #71 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #72 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #73 (line in Coconut source)
    page = capsys.readouterr().out  #74 (line in Coconut source)
    assert "<title>Q1</title>" in page and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page  #75 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #76 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text()  #77 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #78 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit)  #79 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #70 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #83 (line in Coconut source)
    flag = tmp_path / "flag"  #84 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #85 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #86 (line in Coconut source)
    unIO(run)  #87 (line in Coconut source)
    first = capsys.readouterr()  #88 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #89 (line in Coconut source)
# once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #91 (line in Coconut source)
    flag.touch()  #92 (line in Coconut source)
    unIO(run)  #93 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #83 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #97 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #98 (line in Coconut source)
        nothing if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body else Just("no link"))))),  #99 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])),  #101 (line in Coconut source)
    (W.get("/2"), W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")),  #102 (line in Coconut source)
    (W.get("/links"), W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #103 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #105 (line in Coconut source)
        W.ResponseMatcher(201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #106 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400),  #108 (line in Coconut source)
    (W.postHtmlForm("/", [("url", "http://b"),]), W.ResponseMatcher(302, [("Location", "/"),]))])  #109 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #111 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get("/1"))  #112 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #113 (line in Coconut source)
    assert unIO(withConnection(":memory:", lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked)))) == ()  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #97 (line in Coconut source)


def test_todo() -> None:  #117 (line in Coconut source)
    commands = [  #118 (line in Coconut source)
        ["add", "Write a server"],  #119 (line in Coconut source)
        ["add", "Write a client"],  #120 (line in Coconut source)
        ["done", "1"],  #121 (line in Coconut source)
        ["list",],  #122 (line in Coconut source)
        ["list", "all"],  #123 (line in Coconut source)
        ["done", "7"],  #124 (line in Coconut source)
        ["what",]]  #125 (line in Coconut source)
    answers = unIO(withApplication(  #127 (line in Coconut source)
        todo.newStore.__fmap__(todo.app), lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #128 (line in Coconut source)
    assert answers[:5] == [  #130 (line in Coconut source)
        "1. [ ] Write a server", "2. [ ] Write a client", "Done", "2. [ ] Write a client",  #131 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #132 (line in Coconut source)
    assert "404" in answers[5], _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #134 (line in Coconut source)
    assert answers[6].startswith("Usage")  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #117 (line in Coconut source)


@do  #138 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #139 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #140 (line in Coconut source)

    @do  #142 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #143 (line in Coconut source)
        await sendTextData(a, "ann")  #144 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #145 (line in Coconut source)

        @do  #147 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #148 (line in Coconut source)
            await sendTextData(b, "ann")  #149 (line in Coconut source)
            taken = await receive(b)  #150 (line in Coconut source)
            await sendTextData(b, "bob")  #151 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #152 (line in Coconut source)
            joined = await receive(a)  #153 (line in Coconut source)
            await sendTextData(a, "hi")  #154 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #155 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bob, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #147 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #157 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #158 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ann, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #142 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #160 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chatting)  #138 (line in Coconut source)


def test_chat() -> None:  #163 (line in Coconut source)
    port, sock = unIO(openFreePort())  #164 (line in Coconut source)
    sock.close()  #165 (line in Coconut source)
    room = unIO(chat.newRoom)  #166 (line in Coconut source)
    said = unIO(  #167 (line in Coconut source)
        withAsync(runServer("127.0.0.1", port, _coconut_partial(chat.app, room)), lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #168 (line in Coconut source)
    assert said == [  #170 (line in Coconut source)
        "Here: ann",  #171 (line in Coconut source)
        "ann joined",  #172 (line in Coconut source)
        "There's already a ann here",  #173 (line in Coconut source)
        "Here: ann, bob",  #174 (line in Coconut source)
        "bob joined",  #175 (line in Coconut source)
        "bob joined",  #176 (line in Coconut source)
        "ann: hi",  #177 (line in Coconut source)
        "ann: hi", "bob left"]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #163 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #182 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #183 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #184 (line in Coconut source)
    write("style.css", "body { margin: 2em; }")  #185 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #186 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #187 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #189 (line in Coconut source)
        """Which pages it wrote."""  #190 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #191 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #192 (line in Coconut source)
        return {name for name in _public() if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #193 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #189 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def _public() -> T.List[str]:  #195 (line in Coconut source)
        if os.path.exists("public"):  #195 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #195 (line in Coconut source)
        return []  #195 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #195 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #197 (line in Coconut source)
    assert read("public/one.html") == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n"  #198 (line in Coconut source)
    assert read("public/index.html") == (  #199 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #200 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #201 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #203 (line in Coconut source)
    first = built()  #204 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #205 (line in Coconut source)
    second = built()  #206 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #207 (line in Coconut source)
    third = built()  #208 (line in Coconut source)
    write("pages/three.md", "# Third")  #209 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #210 (line in Coconut source)
        {"one.html"},  #211 (line in Coconut source)
        {"one.html", "index.html"},  #212 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #213 (line in Coconut source)
        {"three.html", "index.html"},  #214 (line in Coconut source)
        set()]  #215 (line in Coconut source)
    build(site.rules(), "clean")  #217 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #182 (line in Coconut source)


def test_board() -> None:  #221 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #222 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #223 (line in Coconut source)
    end = press(app, start, KDown(), ">", ">", "a", *"rest", KEnter(), "\t", "a", *"no", KEsc(), "?", "d", "q")  #224 (line in Coconut source)
    assert board.tasksOf(end) == {"To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #225 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #226 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #221 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #230 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #231 (line in Coconut source)
    main = withArgs([str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #232 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #233 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #230 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #237 (line in Coconut source)
    database = str(tmp_path / "library.db")  #238 (line in Coconut source)

    @_coconut_tco  #240 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #240 (line in Coconut source)
        """What a command writes, or its error."""  #241 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #242 (line in Coconut source)
        out, err = capsys.readouterr()  #243 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #244 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #240 (line in Coconut source)


    assert [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")] == [[], []]  #246 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #247 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #248 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #249 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #250 (line in Coconut source)
    listed = said("books")  #251 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #252 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #253 (line in Coconut source)
    assert said("late") == []  #254 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [[], ["Emma isn't lent to anyone",]]  #255 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #256 (line in Coconut source)
    long_ago = unIO(runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #257 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #237 (line in Coconut source)


def test_drawing(tmp_path: T.Any) -> None:  #261 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def drawn(name: str) -> str:  #262 (line in Coconut source)
        path = tmp_path / f"{name}.svg"  #263 (line in Coconut source)
        unIO(withArgs(["-o", str(path), "-w", "300", "-S", name], drawing.main))  #264 (line in Coconut source)
        return _coconut_tail_call_of(path.read_text)()  #265 (line in Coconut source)

# 11 nodes, each of which but the first has an arrow to it (a shaft, a head, and their joint)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"str": lambda: str})  #262 (line in Coconut source)


    tree = drawn("tree")  #268 (line in Coconut source)
    assert tree.count("<text") == 11 and tree.count("<path") == 11 + 10 * 3 and ">5 2 8 1 9 3<" in tree  #269 (line in Coconut source)
# 3 sides, whose lines are divided into 4, 4 times
    assert len(re.findall(" [lhv] ", drawn("snowflake"))) + 1 == 3 * 4**4  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #261 (line in Coconut source)
