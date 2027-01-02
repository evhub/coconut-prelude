#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd5d37787

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_text_colour.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Text.Colour, a port of safe-coloured-text and the packages around it."""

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



import io as _io  #3 (line in Coconut source)
import struct as _struct  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from contextlib import redirect_stdout  #9 (line in Coconut source)

from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Colour")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Text.Colour import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Text.Colour.Capabilities.FromEnv import getTerminalCapabilitiesFromEnv  #14 (line in Coconut source)
from prelude.Text.Colour.Chunk import chunkWidth  #15 (line in Coconut source)
from prelude.Text.Colour.Chunk import plainChunk  #15 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import CarriageReturn  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import OscHyperlink  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import OscOther  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import OscSequence  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import OtherCsiSequence  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import parseAnsiChunks  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import parseAnsiTokens  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import PlainText  #16 (line in Coconut source)
from prelude.Text.Colour.Chunk.Parsing import SgrSequence  #16 (line in Coconut source)
from prelude.Text.Colour.Code import Black  #27 (line in Coconut source)
from prelude.Text.Colour.Code import Dull  #27 (line in Coconut source)
from prelude.Text.Colour.Code import NormalIntensity  #27 (line in Coconut source)
from prelude.Text.Colour.Code import Red  #27 (line in Coconut source)
from prelude.Text.Colour.Code import terminalColourFromIndex  #27 (line in Coconut source)
from prelude.Text.Colour.Layout import Bicolour  #34 (line in Coconut source)
from prelude.Text.Colour.Layout import layoutAsTable  #34 (line in Coconut source)
from prelude.Text.Colour.Layout import renderTable  #34 (line in Coconut source)
from prelude.Text.Colour.Layout import SingleColour  #34 (line in Coconut source)
from prelude.Text.Colour.Layout import Table  #34 (line in Coconut source)
from prelude.Text.Colour.Term import putChunksLocale  #41 (line in Coconut source)
from prelude.Text.Colour.Term import putChunksUtf8  #41 (line in Coconut source)

ALL = With24BitColours()  #43 (line in Coconut source)


def test_chunks():  #46 (line in Coconut source)
    cases = [  #47 (line in Coconut source)
        ("plain", "plain"),  #48 (line in Coconut source)
        (chunk("plain"), "plain"),  #49 (line in Coconut source)
        (fore(red, "x"), "\x1b[31mx\x1b[m"),  #50 (line in Coconut source)
        (back(brightBlue, "x"), "\x1b[104mx\x1b[m"),  #51 (line in Coconut source)
        (fore(red, back(green, "x")), "\x1b[31;42mx\x1b[m"),  #52 (line in Coconut source)
        (bold(underline("x")), "\x1b[4;1mx\x1b[m"),  #53 (line in Coconut source)
        (faint(italic("x")), "\x1b[3;2mx\x1b[m"),  #54 (line in Coconut source)
        (strikethrough(concealed(overlined("x"))), "\x1b[9;8;53mx\x1b[m"),  #55 (line in Coconut source)
        (slowBlinking(doubleUnderline("x")), "\x1b[21;5mx\x1b[m"),  #56 (line in Coconut source)
        (rapidBlinking(noUnderline("x")), "\x1b[24;6mx\x1b[m"),  #57 (line in Coconut source)
        (noBlinking(swapForegroundBackground("x")), "\x1b[7;25mx\x1b[m"),  #58 (line in Coconut source)
        (fore(colour256(200), "x"), "\x1b[38;5;200mx\x1b[m"),  #59 (line in Coconut source)
        (back(colourRGB(1, 2, 3), "x"), "\x1b[48;2;1;2;3mx\x1b[m"), (  #60 (line in Coconut source)
            hyperlink("https://example.com", "x"),  #62 (line in Coconut source)
            "\x1b]8;;https://example.com\x1b\\\x1b[mx\x1b[m\x1b]8;;\x1b\\")]  #63 (line in Coconut source)
    assert [renderChunkText(ALL, c) for c, _ in cases] == [s for _, s in cases]  #66 (line in Coconut source)



def test_capabilities():  #69 (line in Coconut source)
    chunks = [fore(red, "a"), fore(colour256(9), "b"), fore(colourRGB(1, 2, 3), "c")]  #70 (line in Coconut source)
    assert [renderChunksText(tc, chunks) for tc in (  #71 (line in Coconut source)
        WithoutColours(), With8Colours(), With8BitColours(), ALL  #72 (line in Coconut source)
        )] == [  #73 (line in Coconut source)
        "abc",  #74 (line in Coconut source)
        "\x1b[31ma\x1b[mbc",  #75 (line in Coconut source)
        "\x1b[31ma\x1b[m\x1b[38;5;9mb\x1b[mc",  #76 (line in Coconut source)
        "\x1b[31ma\x1b[m\x1b[38;5;9mb\x1b[m\x1b[38;2;1;2;3mc\x1b[m"]  #77 (line in Coconut source)
    assert plainChunk(With8Colours(), chunks[1]) and not plainChunk(ALL, chunks[1])  #79 (line in Coconut source)



def test_lines_and_words():  #82 (line in Coconut source)
    assert renderChunksText(ALL, unlinesChunks([["a", "b"], ["c",]])) == "ab\nc\n"  #83 (line in Coconut source)
    assert renderChunksUtf8BS(ALL, unwordsChunks([["a", "b"], ["é",]])) == "ab é".encode()  #84 (line in Coconut source)
    assert chunkWidth(bold("four")) == 4  #85 (line in Coconut source)



def _terminfo(folder, **colours):  #88 (line in Coconut source)
    """Entries for terminals with these numbers of colours (of which systems have different ones)."""  #89 (line in Coconut source)

    def entry(name, n):  #91 (line in Coconut source)
        names = name.encode() + b"\0"  #92 (line in Coconut source)
        numbers = [-1,] * 13 + [n,]  #93 (line in Coconut source)
        return _struct.pack("<6h", 0o432, len(names), 0, len(numbers), 0, 0) + names + (  #94 (line in Coconut source)
            b"\0" * (len(names) % 2)  #95 (line in Coconut source)
            ) + _struct.pack(f"<{len(numbers)}h", *numbers)  #96 (line in Coconut source)


    consume(  #98 (line in Coconut source)
        (ident((folder / first / name), side_effect=(  #99 (line in Coconut source)
            lambda path: (path.parent.mkdir(exist_ok=True), path.write_bytes(entry(name, n)))))  #100 (line in Coconut source)
        for name, n in colours.items()  #102 (line in Coconut source)
        for first in (name[0], f"{ord(name[0]):x}")))  #103 (line in Coconut source)



@pytest.mark.parametrize("env, expected", [  #107 (line in Coconut source)
    ({"TERM": "many"}, With8BitColours()),  #108 (line in Coconut source)
    ({"TERM": "few"}, With8Colours()),  #109 (line in Coconut source)
    ({"TERM": "none"}, WithoutColours()),  #110 (line in Coconut source)
    ({"TERM": "there-is-no-such-terminal"}, WithoutColours()),  #111 (line in Coconut source)
    ({"TERM": "few", "COLORTERM": "truecolor"}, With24BitColours()),  #112 (line in Coconut source)
    ({"TERM": "many", "NO_COLOR": "1"}, WithoutColours())])  #113 (line in Coconut source)
def test_capabilities_of_the_environment(monkeypatch, tmp_path, env, expected):  #115 (line in Coconut source)
    _terminfo(tmp_path, many=256, few=8, none=-1)  #116 (line in Coconut source)
    monkeypatch.setenv("TERMINFO", str(tmp_path))  #117 (line in Coconut source)
    consume(  #118 (line in Coconut source)
        (monkeypatch.delenv(name, raising=False) for name in ("NO_COLOR", "COLORTERM")))  #119 (line in Coconut source)
    consume((monkeypatch.setenv(name, x) for name, x in env.items()))  #121 (line in Coconut source)
    assert unIO(getTerminalCapabilitiesFromEnv()) == expected  #122 (line in Coconut source)



class _Output(_io.TextIOWrapper):  #125 (line in Coconut source)
    """A terminal, or not."""  #126 (line in Coconut source)

    def __init__(self, terminal):  #128 (line in Coconut source)
        super().__init__(_io.BytesIO(), encoding="utf-8", newline="")  #129 (line in Coconut source)
        self.terminal = terminal  # NOQA (a test's stand-in)  #130 (line in Coconut source)


    def isatty(self):  #132 (line in Coconut source)
        return self.terminal  #132 (line in Coconut source)



def _printed(terminal, io):  #135 (line in Coconut source)
    out = _Output(terminal)  #136 (line in Coconut source)
    with redirect_stdout(out):  #137 (line in Coconut source)
        unIO(io)  #138 (line in Coconut source)
    out.flush()  #139 (line in Coconut source)
    return T.cast(T.Any, out.buffer).getvalue().decode()  #140 (line in Coconut source)



def test_printing(monkeypatch):  #143 (line in Coconut source)
    consume(  #144 (line in Coconut source)
        (monkeypatch.setenv(name, x)  #145 (line in Coconut source)
        for name, x in {"TERM": "xterm", "COLORTERM": "24bit"}.items()))  #146 (line in Coconut source)
    monkeypatch.delenv("NO_COLOR", raising=False)  #148 (line in Coconut source)
    line = [fore(red, "é"), "\n"]  #149 (line in Coconut source)
    assert _printed(False, putChunksLocale(line)) == "é\n"  #150 (line in Coconut source)
    assert _printed(False, putChunksUtf8(line)) == "é\n"  #151 (line in Coconut source)
    assert _printed(False, putChunksUtf8With(ALL, line)) == "\x1b[31mé\x1b[m\n"  #152 (line in Coconut source)
    assert _printed(False, putChunksLocaleWith(ALL, line)) == "\x1b[31mé\x1b[m\n"  #153 (line in Coconut source)



def test_tables():  #156 (line in Coconut source)
    rows = [[[bold("a"),], ["long",]], [["abc",], [fore(red, "x"), "y"]], [["last",],]]  #157 (line in Coconut source)
    assert renderChunksText(WithoutColours(), [  #158 (line in Coconut source)
        c._replace(style=noStyle) for c in layoutAsTable(rows)  #159 (line in Coconut source)
        ]) == "a    long\nabc  xy  \nlast     \n"  #160 (line in Coconut source)
    assert layoutAsTable([]) == []  #161 (line in Coconut source)



def test_table_backgrounds():  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def lines_of(background):  #165 (line in Coconut source)
        return _coconut_tail_call_of(renderChunksText(  #165 (line in Coconut source)
            ALL,  #166 (line in Coconut source)
            renderTable(Table([[["a",], [back(red, "b"),]], [["c",], ["d",]]], "|", background))  #167 (line in Coconut source)
            ).replace("\x1b", "").splitlines)()  #168 (line in Coconut source)


    plain = lines_of(None)  #170 (line in Coconut source)
    assert plain[1] == "c|d", TYPE_CHECKING or _coconut_assert_msg('plain[1] == "c|d"', 'plain[1]', plain[1])  #171 (line in Coconut source)
    assert "[44m" not in plain[0], TYPE_CHECKING or _coconut_assert_msg('"[44m" not in plain[0]', 'plain[0]', plain[0])  #172 (line in Coconut source)
    one = lines_of(SingleColour(blue))  #173 (line in Coconut source)
    assert "[44ma" in one[0] and "[41mb" in one[0] and "[44md" in one[1]  #174 (line in Coconut source)
    two = lines_of(Bicolour(None, blue))  #175 (line in Coconut source)
    assert "[44m" not in two[0] and "[44mc" in two[1]  #176 (line in Coconut source)



def test_tokens():  #179 (line in Coconut source)
    text = "a\x1b[1;31mb\x1b[2Jc\x1b]8;id=1;http://x\x1b\\d\x1b]0;title\x07\r\x1b[x\x1b"  #180 (line in Coconut source)
    assert parseAnsiTokens(text) == [  #181 (line in Coconut source)
        PlainText("a"),  #182 (line in Coconut source)
        SgrSequence([1, 31]),  #183 (line in Coconut source)
        PlainText("b"),  #184 (line in Coconut source)
        OtherCsiSequence(),  #185 (line in Coconut source)
        PlainText("c"),  #186 (line in Coconut source)
        OscSequence(OscHyperlink("id=1", "http://x")),  #187 (line in Coconut source)
        PlainText("d"),  #188 (line in Coconut source)
        OscSequence(OscOther(0, "title")),  #189 (line in Coconut source)
        CarriageReturn(),  #190 (line in Coconut source)
        OtherCsiSequence(),  #191 (line in Coconut source)
        PlainText("\x1b")]  #192 (line in Coconut source)



def test_parsing_chunks():  #196 (line in Coconut source)
    assert parseAnsiChunks(noStyle, "a \x1b[31mred\x1b[m word") == (  #197 (line in Coconut source)
        noStyle, [chunk("a "), fore(red, "red"), chunk(" word")])  #198 (line in Coconut source)
    style, chunks = parseAnsiChunks(noStyle, "\x1b[1mb\x1b[22mn\rnext")  #200 (line in Coconut source)
    assert style == ChunkStyle(consoleIntensity=NormalIntensity())  #201 (line in Coconut source)
    assert [c.text for c in chunks] == ["b", "n", "\n", "next"]  #202 (line in Coconut source)
    # what one piece of output ends with goes on in the next
    later, _ = parseAnsiChunks(noStyle, "\x1b[38;5;7m")  #204 (line in Coconut source)
    assert parseAnsiChunks(later, "x")[1] == [fore(colour256(7), "x"),]  #205 (line in Coconut source)
    assert parseAnsiChunks(later, "\x1b[39mx")[1] == [chunk("x"),]  #206 (line in Coconut source)



STYLES = [  #209 (line in Coconut source)
    bold, faint, italic, strikethrough, swapForegroundBackground, concealed, overlined,  #210 (line in Coconut source)
    underline, doubleUnderline, noUnderline, slowBlinking, rapidBlinking, noBlinking,  #211 (line in Coconut source)
    _coconut_partial(fore, red),  #212 (line in Coconut source)
    _coconut_partial(fore, brightCyan),  #213 (line in Coconut source)
    _coconut_partial(back, white),  #214 (line in Coconut source)
    _coconut_partial(back, brightBlack),  #215 (line in Coconut source)
    _coconut_partial(fore, colour256(77)),  #216 (line in Coconut source)
    _coconut_partial(back, colourRGB(7, 8, 9)), _coconut_partial(hyperlink, "http://example.com/a?b=c")]  #217 (line in Coconut source)


def test_parsing_what_was_rendered():  #221 (line in Coconut source)
    def there_and_back(numbers: _coconut.typing.Sequence[int]) -> bool:  #222 (line in Coconut source)
        chunks = [  #223 (line in Coconut source)
            STYLES[n % len(STYLES)](STYLES[n // 7 % len(STYLES)](f"t{n}"))  #224 (line in Coconut source)
            for n in numbers]  #225 (line in Coconut source)
        return parseAnsiChunks(noStyle, renderChunksText(ALL, chunks)) == (  #227 (line in Coconut source)
            noStyle,  #228 (line in Coconut source)
            chunks)  #229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(there_and_back, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "bool": lambda: bool})  #222 (line in Coconut source)


    assertProperty(there_and_back)  #232 (line in Coconut source)



def test_the_colours_of_a_terminal():  #235 (line in Coconut source)
    assert terminalColourFromIndex(1) == Red()  #236 (line in Coconut source)
    assert terminalColourFromIndex(8) is None  #237 (line in Coconut source)
    assert black == Colour8(Dull(), Black())  #238 (line in Coconut source)
