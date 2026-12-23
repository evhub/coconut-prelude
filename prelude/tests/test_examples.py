#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a7b79f0

# Compiled with Coconut version 3.4.0-post_dev32
# This file was compiled from ../../prelude-source/tests/test_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the example programs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev32', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import either  #9 (line in Coconut source)
from prelude import error  #9 (line in Coconut source)
from prelude import mapM  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude.Graphics.Vty import KDown  #10 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #10 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #14 (line in Coconut source)
from prelude.examples import bank  #15 (line in Coconut source)
from prelude.examples import board  #15 (line in Coconut source)
from prelude.examples import chat  #15 (line in Coconut source)
from prelude.examples import checks  #15 (line in Coconut source)
from prelude.examples import jobs  #15 (line in Coconut source)
from prelude.examples import language  #15 (line in Coconut source)
from prelude.examples import library  #15 (line in Coconut source)
from prelude.examples import links  #15 (line in Coconut source)
from prelude.examples import site  #15 (line in Coconut source)
from prelude.examples import todo  #15 (line in Coconut source)
from prelude.examples.report import main as report_main  #16 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #17 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #19 (line in Coconut source)
from prelude.System.Environment import withArgs  #20 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #21 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #21 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #22 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #22 (line in Coconut source)
from prelude.Network.WebSockets import runClient  #22 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #22 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #22 (line in Coconut source)
import prelude.Test.Hspec.Wai as W  #23 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #24 (line in Coconut source)
from prelude.tests.brick_helpers import press  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)
from prelude.tests.shake_helpers import build  #27 (line in Coconut source)
from prelude.tests.shake_helpers import read  #27 (line in Coconut source)
from prelude.tests.shake_helpers import write  #27 (line in Coconut source)


def test_language() -> None:  #30 (line in Coconut source)
    programs = [  #31 (line in Coconut source)
        "1 + 2 * 3",  #32 (line in Coconut source)
        "(\\x y -> x - y) 5 3",  #33 (line in Coconut source)
        "let twice = \\f x -> f (f x) in twice (\\x -> x * x) 3",  #34 (line in Coconut source)
        "if 1 == 2 then 3 else 4",  #35 (line in Coconut source)
        "nope", "3 4", "let in = 3 in 4", "1 +"]  #36 (line in Coconut source)
    assert [language.report(source) for source in programs] == [  #38 (line in Coconut source)
        "= 7, in 5 steps", "= 2, in 9 steps", "= 81, in 19 steps", "= 4, in 5 steps",  #39 (line in Coconut source)
        "no variable nope", "3 isn't a function",  #40 (line in Coconut source)
        "input:1:7:\n  |\n1 | let in = 3 in 4\n  |       ^\nkeyword in cannot be a variable\n",  #41 (line in Coconut source)
        "input:1:4:\n  |\n1 | 1 +\n  |    ^\nunexpected end of input\nexpecting '(', integer, or variable\n"]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language)  #30 (line in Coconut source)


def test_language_lines(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:  #46 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("double = \\x -> x * 2\n\ndouble 4\nit == 8\nnope\n"))  #47 (line in Coconut source)
    unIO(language.interactive)  #48 (line in Coconut source)
    assert capsys.readouterr().out == (  #49 (line in Coconut source)
        "> double = a function, in 1 steps\n> > it = 8, in 6 steps\n> it = 1, in 3 steps\n> no variable nope\n> ")  #50 (line in Coconut source)
    found = evalState(language.names("i"), {"it": 1, "x": 2})  #52 (line in Coconut source)
    assert [completion.replacement for completion in found] == ["if", "in", "it"]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_language_lines)  #46 (line in Coconut source)


def test_jobs() -> None:  #56 (line in Coconut source)
    reports, log, finished = unIO(jobs.run_all(  #57 (line in Coconut source)
        [jobs.Job("a", 1), jobs.Job("b", 60000), jobs.Job("c", 1, fails=True), jobs.Job("d", 2)], limit=1000))  #58 (line in Coconut source)
    assert reports == ["a took 1 ms", "b ran out of time", "c failed: c went wrong", "d took 2 ms"]  #60 (line in Coconut source)
    assert sorted(log) == ["a: started", "b: started", "c: started", "d: started"]  #61 (line in Coconut source)
    assert finished == 2, _coconut_assert_msg('finished == 2', 'finished', finished)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jobs)  #56 (line in Coconut source)


def test_bank() -> None:  #65 (line in Coconut source)
    assert unIO(bank.simulate(4, 5)) == [10, 0, 0, 0]  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bank)  #65 (line in Coconut source)


def test_report(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #69 (line in Coconut source)
    sales = tmp_path / "sales.csv"  #70 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,2.5\nR&D,Tea,10\nNorth,Milk,3\n")  #71 (line in Coconut source)
    unIO(withArgs([str(sales), "--title", "Q1"], report_main))  #72 (line in Coconut source)
    page = capsys.readouterr().out  #73 (line in Coconut source)
    assert "<title>Q1</title>" in page and "<td>R&amp;D</td><td>10.00</td></tr><tr><td>North</td><td>5.50</td>" in page  #74 (line in Coconut source)
    unIO(withArgs([str(sales), "-o", str(tmp_path / "out.html")], report_main))  #75 (line in Coconut source)
    assert "<h1>Report</h1>" in (tmp_path / "out.html").read_text()  #76 (line in Coconut source)
    sales.write_text("region,product,amount\nNorth,Tea,lots\n")  #77 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withArgs([str(sales),], report_main))), SystemExit)  #78 (line in Coconut source)
    assert "expected Double" in capsys.readouterr().err  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_report)  #69 (line in Coconut source)


def test_checks(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #82 (line in Coconut source)
    flag = tmp_path / "flag"  #83 (line in Coconut source)
    commands = ["echo hello there", f"test -e {flag}"]  #84 (line in Coconut source)
    run = checks.main(str(tmp_path / "checks.db"), commands)  #85 (line in Coconut source)
    unIO(run)  #86 (line in Coconut source)
    first = capsys.readouterr()  #87 (line in Coconut source)
    assert first.out == f"ok   echo hello there\nFAIL test -e {flag}\n", _coconut_assert_msg('first.out == f"ok   echo hello there\\nFAIL test -e {flag}\\n"', 'first.out', first.out)  #88 (line in Coconut source)
# once, and then three more times
    assert first.err.count("[Warn] test -e") == 4 and first.err.count("[Info]") == 2  #90 (line in Coconut source)
    flag.touch()  #91 (line in Coconut source)
    unIO(run)  #92 (line in Coconut source)
    assert f"ok   test -e {flag} (fixed since 20" in capsys.readouterr().out  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checks)  #82 (line in Coconut source)


@pytest.mark.parametrize("request_, response", [  #96 (line in Coconut source)
    (W.get("/"), W.ResponseMatcher(200, [("Content-Type", "text/html; charset=utf-8"),], W.MatchBody(lambda _, body: (  #97 (line in Coconut source)
        nothing if b'<li><a href=\"/1\">https://example.com/?a&amp;b</a> (1 visits)</li>' in body else Just("no link"))))),  #98 (line in Coconut source)
    (W.get("/1"), W.ResponseMatcher(302, [("Location", "https://example.com/?a&b"),])),  #100 (line in Coconut source)
    (W.get("/2"), W.ResponseMatcher(404, [], "<h1>404 Not Found</h1>There's no such link.")),  #101 (line in Coconut source)
    (W.get("/links"), W.jsonBody([{"id": 1, "url": "https://example.com/?a&b", "visits": 1},])), (  #102 (line in Coconut source)
        W.post("/links", '{"url": "http://b"}'),  #104 (line in Coconut source)
        W.ResponseMatcher(201, [], W.jsonBody({"id": 2, "url": "http://b", "visits": 0}))),  #105 (line in Coconut source)
    (W.post("/links", '{"url": "javascript:alert(1)"}'), 400),  #107 (line in Coconut source)
    (W.postHtmlForm("/", [("url", "http://b"),]), W.ResponseMatcher(302, [("Location", "/"),]))])  #108 (line in Coconut source)
def test_links(request_: T.Any, response: T.Any) -> None:  #110 (line in Coconut source)
    prepared = (seqM)(W.postHtmlForm("/", [("url", "https://example.com/?a&b"),]), W.get("/1"))  #111 (line in Coconut source)
    checked = (seqM)(prepared, ((W.shouldRespondWith)(request_, response)))  #112 (line in Coconut source)
    assert unIO(withConnection(":memory:", lambda conn: (bind)(links.application(conn), _coconut_partial(W.runWaiSession, checked)))) == ()  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #96 (line in Coconut source)


def test_todo() -> None:  #116 (line in Coconut source)
    commands = [  #117 (line in Coconut source)
        ["add", "Write a server"],  #118 (line in Coconut source)
        ["add", "Write a client"],  #119 (line in Coconut source)
        ["done", "1"],  #120 (line in Coconut source)
        ["list",],  #121 (line in Coconut source)
        ["list", "all"],  #122 (line in Coconut source)
        ["done", "7"],  #123 (line in Coconut source)
        ["what",]]  #124 (line in Coconut source)
    answers = unIO(withApplication(  #126 (line in Coconut source)
        todo.newStore.__fmap__(todo.app), lambda port: mapM(lambda args: todo.ask(args, port), commands)))  #127 (line in Coconut source)
    assert answers[:5] == [  #129 (line in Coconut source)
        "1. [ ] Write a server", "2. [ ] Write a client", "Done", "2. [ ] Write a client",  #130 (line in Coconut source)
        "1. [x] Write a server\n2. [ ] Write a client"]  #131 (line in Coconut source)
    assert "404" in answers[5], _coconut_assert_msg('"404" in answers[5]', 'answers[5]', answers[5])  #133 (line in Coconut source)
    assert answers[6].startswith("Usage")  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_todo)  #116 (line in Coconut source)


@do  #137 (line in Coconut source)
async def _chatting(port: int) -> IO[T.List[str]]:  #138 (line in Coconut source)
    receive = _coconut_partial(receiveData, str)  #139 (line in Coconut source)

    @do  #141 (line in Coconut source)
    async def ann(a: Connection) -> IO[T.List[str]]:  #142 (line in Coconut source)
        await sendTextData(a, "ann")  #143 (line in Coconut source)
        here = [await receive(a), await receive(a)]  #144 (line in Coconut source)

        @do  #146 (line in Coconut source)
        async def with_bob(b: Connection) -> IO[T.List[str]]:  #147 (line in Coconut source)
            await sendTextData(b, "ann")  #148 (line in Coconut source)
            taken = await receive(b)  #149 (line in Coconut source)
            await sendTextData(b, "bob")  #150 (line in Coconut source)
            seen = [await receive(b), await receive(b)]  #151 (line in Coconut source)
            joined = await receive(a)  #152 (line in Coconut source)
            await sendTextData(a, "hi")  #153 (line in Coconut source)
            return pure([taken, *seen, joined, await receive(b), await receive(a)])  #154 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_bob, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #146 (line in Coconut source)


        met = await runClient("127.0.0.1", port, "/", with_bob)  #156 (line in Coconut source)
        return pure([*here, *met, await receive(a)])  #157 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ann, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #141 (line in Coconut source)


    return runClient("127.0.0.1", port, "/", ann)  #159 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chatting)  #137 (line in Coconut source)


def test_chat() -> None:  #162 (line in Coconut source)
    port, sock = unIO(openFreePort())  #163 (line in Coconut source)
    sock.close()  #164 (line in Coconut source)
    room = unIO(chat.newRoom)  #165 (line in Coconut source)
    said = unIO(  #166 (line in Coconut source)
        withAsync(runServer("127.0.0.1", port, _coconut_partial(chat.app, room)), lambda _: (seqM)(threadDelay(200000), _chatting(port))))  #167 (line in Coconut source)
    assert said == [  #169 (line in Coconut source)
        "Here: ann",  #170 (line in Coconut source)
        "ann joined",  #171 (line in Coconut source)
        "There's already a ann here",  #172 (line in Coconut source)
        "Here: ann, bob",  #173 (line in Coconut source)
        "bob joined",  #174 (line in Coconut source)
        "bob joined",  #175 (line in Coconut source)
        "ann: hi",  #176 (line in Coconut source)
        "ann: hi", "bob left"]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chat)  #162 (line in Coconut source)


def test_site(tmp_path: T.Any, monkeypatch: pytest.MonkeyPatch) -> None:  #181 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #182 (line in Coconut source)
    write("template.html", "<title>{{title}}</title>{{{body}}}")  #183 (line in Coconut source)
    write("style.css", "body { margin: 2em; }")  #184 (line in Coconut source)
    write("pages/one.md", "# First\n\n*Hello*, \"you\"\n\nx < y\n")  #185 (line in Coconut source)
    write("pages/two.md", "# Second & last\nBye\n")  #186 (line in Coconut source)

    def built(*args: str) -> T.Set[str]:  #188 (line in Coconut source)
        """Which pages it wrote."""  #189 (line in Coconut source)
        before = {name: os.stat("public/" + name).st_mtime_ns for name in _public()}  #190 (line in Coconut source)
        build(site.rules(), "--lint", "-j3", *args)  #191 (line in Coconut source)
        return {name for name in _public() if before.get(name) != os.stat("public/" + name).st_mtime_ns}  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(built, None, lambda: {"str": lambda: str, "T": lambda: T})  #188 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def _public() -> T.List[str]:  #194 (line in Coconut source)
        if os.path.exists("public"):  #194 (line in Coconut source)
            return _coconut_tail_call_of(os.listdir)("public")  #194 (line in Coconut source)
        return []  #194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_public, None, lambda: {"T": lambda: T, "str": lambda: str})  #194 (line in Coconut source)


    assert built() == {"index.html", "one.html", "two.html", "style.css"}  #196 (line in Coconut source)
    assert read("public/one.html") == "<title>First</title><p><em>Hello</em>, “you”</p>\n<p>x &lt; y</p>\n"  #197 (line in Coconut source)
    assert read("public/index.html") == (  #198 (line in Coconut source)
        '<title>Notes</title><ul><li><a href="one.html">First</a></li>'  #199 (line in Coconut source)
        + '<li><a href="two.html">Second &amp; last</a></li></ul>')  #200 (line in Coconut source)
    write("pages/one.md", "# First\n\nHello again\n")  #202 (line in Coconut source)
    first = built()  #203 (line in Coconut source)
    write("pages/one.md", "# Changed\n\nHello again\n")  #204 (line in Coconut source)
    second = built()  #205 (line in Coconut source)
    write("template.html", "<h1>{{title}}</h1>{{{body}}}")  #206 (line in Coconut source)
    third = built()  #207 (line in Coconut source)
    write("pages/three.md", "# Third")  #208 (line in Coconut source)
    assert [first, second, third, built(), built()] == [  #209 (line in Coconut source)
        {"one.html"},  #210 (line in Coconut source)
        {"one.html", "index.html"},  #211 (line in Coconut source)
        {"one.html", "two.html", "index.html"},  #212 (line in Coconut source)
        {"three.html", "index.html"},  #213 (line in Coconut source)
        set()]  #214 (line in Coconut source)
    build(site.rules(), "clean")  #216 (line in Coconut source)
    assert not os.path.exists("public/one.html")  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_site)  #181 (line in Coconut source)


def test_board() -> None:  #220 (line in Coconut source)
    app = (either)(error, ident, board.boardApp([]))  #221 (line in Coconut source)
    start = board.newBoard({"To do": ["write", "test"], "Done": ["plan",]})  #222 (line in Coconut source)
    end = press(app, start, KDown(), ">", ">", "a", *"rest", KEnter(), "\t", "a", *"no", KEsc(), "?", "d", "q")  #223 (line in Coconut source)
    assert board.tasksOf(end) == {"To do": ["write", "rest"], "Doing": [], "Done": ["plan", "test"]}  #224 (line in Coconut source)
    deleted = press(app, start, "d", "d", "q", size=(60, 8))  #225 (line in Coconut source)
    assert board.tasksOf(deleted)["To do"] == []  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board)  #220 (line in Coconut source)


def test_board_keys(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #229 (line in Coconut source)
    (tmp_path / "keys.ini").write_text("[keys]\nquit = C-x, a\n")  #230 (line in Coconut source)
    main = withArgs([str(tmp_path / "tasks.json"), str(tmp_path / "keys.ini")], board.main())  #231 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(main)), SystemExit)  #232 (line in Coconut source)
    assert "These keys do several things: a" in capsys.readouterr().err  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_board_keys)  #229 (line in Coconut source)


def test_library(tmp_path: T.Any, capsys: pytest.CaptureFixture[str]) -> None:  #236 (line in Coconut source)
    database = str(tmp_path / "library.db")  #237 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def said(*args: str) -> T.List[str]:  #239 (line in Coconut source)
        """What a command writes, or its error."""  #240 (line in Coconut source)
        raised(lambda: unIO(withArgs([database, *args], library.main)))  #241 (line in Coconut source)
        out, err = capsys.readouterr()  #242 (line in Coconut source)
        return _coconut_tail_call_of((out + err).splitlines)()  #243 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"str": lambda: str, "T": lambda: T})  #239 (line in Coconut source)


    assert [said("add", "Emma", "Jane Austen"), said("add", "Dracula", "Bram Stoker")] == [[], []]  #245 (line in Coconut source)
    assert said("add", "Emma", "Someone") == ["there's already a book called Emma",]  #246 (line in Coconut source)
    assert [line[:4] for line in said("lend", "Emma", "Ann")] == ["due ",]  #247 (line in Coconut source)
    assert said("lend", "Emma", "Bob") == ["Emma is already lent to Ann",]  #248 (line in Coconut source)
    assert said("lend", "Ulysses", "Bob") == ["there's no book called Ulysses",]  #249 (line in Coconut source)
    listed = said("books")  #250 (line in Coconut source)
    assert listed[0] == "Dracula (Bram Stoker), lent 0 times", _coconut_assert_msg('listed[0] == "Dracula (Bram Stoker), lent 0 times"', 'listed[0]', listed[0])  #251 (line in Coconut source)
    assert listed[1].startswith("Emma (Jane Austen), lent 1 times, due ")  #252 (line in Coconut source)
    assert said("late") == []  #253 (line in Coconut source)
    assert [said("return", "Emma"), said("return", "Emma")] == [[], ["Emma isn't lent to anyone",]]  #254 (line in Coconut source)
    assert said("books")[1] == "Emma (Jane Austen), lent 1 times"  #255 (line in Coconut source)
    long_ago = unIO(runSqlite(database, library.lend("Emma", "Bob", fromGregorian(2020, 1, 31))))  #256 (line in Coconut source)
    assert (long_ago, said("late")) == (Right(()), ["Bob: Emma, due 2020-01-31",])  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_library)  #236 (line in Coconut source)
