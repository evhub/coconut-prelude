#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xddde9f69

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_vty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.Console.Terminfo and Graphics.Vty."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import json as _json  #3 (line in Coconut source)
import os as _os  #4 (line in Coconut source)
import subprocess as _subprocess  #5 (line in Coconut source)
import sys as _sys  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import Just  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import seqM  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #14 (line in Coconut source)
from prelude.Data.Maybe import isJust  #14 (line in Coconut source)
from prelude.Graphics.Vty import BLeft  #15 (line in Coconut source)
from prelude.Graphics.Vty import BRight  #15 (line in Coconut source)
from prelude.Graphics.Vty import BScrollDown  #15 (line in Coconut source)
from prelude.Graphics.Vty import ColorMode16  #15 (line in Coconut source)
from prelude.Graphics.Vty import EvGainedFocus  #15 (line in Coconut source)
from prelude.Graphics.Vty import EvKey  #15 (line in Coconut source)
from prelude.Graphics.Vty import EvLostFocus  #15 (line in Coconut source)
from prelude.Graphics.Vty import EvMouseDown  #15 (line in Coconut source)
from prelude.Graphics.Vty import EvMouseUp  #15 (line in Coconut source)
from prelude.Graphics.Vty import EvPaste  #15 (line in Coconut source)
from prelude.Graphics.Vty import Event  #15 (line in Coconut source)
from prelude.Graphics.Vty import FilledBackground  #15 (line in Coconut source)
from prelude.Graphics.Vty import FullColor  #15 (line in Coconut source)
from prelude.Graphics.Vty import Image  #15 (line in Coconut source)
from prelude.Graphics.Vty import KBS  #15 (line in Coconut source)
from prelude.Graphics.Vty import KBackTab  #15 (line in Coconut source)
from prelude.Graphics.Vty import KChar  #15 (line in Coconut source)
from prelude.Graphics.Vty import KDel  #15 (line in Coconut source)
from prelude.Graphics.Vty import KEnter  #15 (line in Coconut source)
from prelude.Graphics.Vty import KEsc  #15 (line in Coconut source)
from prelude.Graphics.Vty import KFun  #15 (line in Coconut source)
from prelude.Graphics.Vty import KHome  #15 (line in Coconut source)
from prelude.Graphics.Vty import KLeft  #15 (line in Coconut source)
from prelude.Graphics.Vty import KPageDown  #15 (line in Coconut source)
from prelude.Graphics.Vty import KUp  #15 (line in Coconut source)
from prelude.Graphics.Vty import MCtrl  #15 (line in Coconut source)
from prelude.Graphics.Vty import MMeta  #15 (line in Coconut source)
from prelude.Graphics.Vty import MShift  #15 (line in Coconut source)
from prelude.Graphics.Vty import Picture  #15 (line in Coconut source)
from prelude.Graphics.Vty import addToTop  #15 (line in Coconut source)
from prelude.Graphics.Vty import backgroundFill  #15 (line in Coconut source)
from prelude.Graphics.Vty import bold  #15 (line in Coconut source)
from prelude.Graphics.Vty import charFill  #15 (line in Coconut source)
from prelude.Graphics.Vty import crop  #15 (line in Coconut source)
from prelude.Graphics.Vty import cropLeft  #15 (line in Coconut source)
from prelude.Graphics.Vty import cropRight  #15 (line in Coconut source)
from prelude.Graphics.Vty import defAttr  #15 (line in Coconut source)
from prelude.Graphics.Vty import displayContext  #15 (line in Coconut source)
from prelude.Graphics.Vty import emptyImage  #15 (line in Coconut source)
from prelude.Graphics.Vty import green  #15 (line in Coconut source)
from prelude.Graphics.Vty import hasStyle  #15 (line in Coconut source)
from prelude.Graphics.Vty import horizCat  #15 (line in Coconut source)
from prelude.Graphics.Vty import imageHeight  #15 (line in Coconut source)
from prelude.Graphics.Vty import imageWidth  #15 (line in Coconut source)
from prelude.Graphics.Vty import italic  #15 (line in Coconut source)
from prelude.Graphics.Vty import pad  #15 (line in Coconut source)
from prelude.Graphics.Vty import picForImage  #15 (line in Coconut source)
from prelude.Graphics.Vty import picForLayers  #15 (line in Coconut source)
from prelude.Graphics.Vty import red  #15 (line in Coconut source)
from prelude.Graphics.Vty import resize  #15 (line in Coconut source)
from prelude.Graphics.Vty import safeWcswidth  #15 (line in Coconut source)
from prelude.Graphics.Vty import string  #15 (line in Coconut source)
from prelude.Graphics.Vty import styleMask  #15 (line in Coconut source)
from prelude.Graphics.Vty import translate  #15 (line in Coconut source)
from prelude.Graphics.Vty import underline  #15 (line in Coconut source)
from prelude.Graphics.Vty import vertCat  #15 (line in Coconut source)
from prelude.Graphics.Vty import wcwidth  #15 (line in Coconut source)
from prelude.Graphics.Vty import withForeColor  #15 (line in Coconut source)
from prelude.Graphics.Vty import withStyle  #15 (line in Coconut source)
from prelude.Graphics.Vty import outputPicture  #15 (line in Coconut source)
from prelude.Graphics.Vty import defaultConfig  #15 (line in Coconut source)
from prelude.Graphics.Vty import _coconut_op_U3c_U7c_U3e  #78 (line in Coconut source)
from prelude.Graphics.Vty import _coconut_op_U3c_U2d_U3e  #78 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color240 import color240CodeToRGB  #79 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color240 import rgbColorToColor240  #79 (line in Coconut source)
from prelude.Graphics.Vty.Config import runParseConfig  #83 (line in Coconut source)
from prelude.Graphics.Vty.Inline import applyStyle  #84 (line in Coconut source)
from prelude.Graphics.Vty.Inline import defaultAll  #84 (line in Coconut source)
from prelude.Graphics.Vty.Inline import foreColor  #84 (line in Coconut source)
from prelude.Graphics.Vty.Inline import putAttrChange  #84 (line in Coconut source)
from prelude.Graphics.Vty.Inline import removeStyle  #84 (line in Coconut source)
from prelude.Graphics.Vty.Output.Mock import mockTerminal  #91 (line in Coconut source)
from prelude.Graphics.Vty.PictureToSpans import displayOpsForPic  #92 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix import mkVtyWithSettings  #93 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import classify  #94 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import classifyBlock  #94 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import nothingRead  #94 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Terminfo import classifyMapForTerm  #99 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Settings import UnixSettings  #100 (line in Coconut source)
from prelude.Graphics.Vty.Span import RowEnd  #101 (line in Coconut source)
from prelude.Graphics.Vty.Span import Skip  #101 (line in Coconut source)
from prelude.Graphics.Vty.Span import TextSpan  #101 (line in Coconut source)
from prelude.System.Console.Terminfo import getCapability  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import keyUp  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import setupTerm  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import termColors  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import tiGetFlag  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import tiGetNum  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import tiGetStr  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import tParm  #102 (line in Coconut source)
from prelude.System.Console.Terminfo import withBold  #102 (line in Coconut source)


# terminfo:

_folders = ("/usr/share/terminfo", "/lib/terminfo", "/etc/terminfo")  #117 (line in Coconut source)

_known = [  #119 (line in Coconut source)
    term  #120 (line in Coconut source)
    for term in (  #121 (line in Coconut source)
        "xterm",  #122 (line in Coconut source)
        "xterm-256color",  #123 (line in Coconut source)
        "linux",  #124 (line in Coconut source)
        "screen",  #125 (line in Coconut source)
        "tmux-256color",  #126 (line in Coconut source)
        "vt100",  #127 (line in Coconut source)
        "vt220",  #128 (line in Coconut source)
        "rxvt",  #129 (line in Coconut source)
        "ansi")  #130 (line in Coconut source)
    if any((_os.path.exists(_os.path.join(folder, term[0], term)) for folder in _folders))]  #132 (line in Coconut source)

_strings = (  #135 (line in Coconut source)
    "smcup",  #136 (line in Coconut source)
    "rmcup",  #137 (line in Coconut source)
    "cup",  #138 (line in Coconut source)
    "setaf",  #139 (line in Coconut source)
    "setab",  #140 (line in Coconut source)
    "sgr",  #141 (line in Coconut source)
    "sgr0",  #142 (line in Coconut source)
    "kcuu1",  #143 (line in Coconut source)
    "clear",  #144 (line in Coconut source)
    "el",  #145 (line in Coconut source)
    "bold",  #146 (line in Coconut source)
    "acsc")  #147 (line in Coconut source)
_parameters = (  #149 (line in Coconut source)
    ("cup", (5, 7)),  #150 (line in Coconut source)
    ("setaf", (3,)),  #151 (line in Coconut source)
    ("setaf", (11,)),  #152 (line in Coconut source)
    ("setaf", (200,)),  #153 (line in Coconut source)
    ("sgr", (1, 0, 1, 0, 0, 1)))  #154 (line in Coconut source)

# curses can only set up one terminal in each process
_curses = """
import curses, json, re, sys
term, names, params = sys.argv[1], *map(json.loads, sys.argv[2:])
curses.setupterm(term, 1)
text = lambda s: None if s is None else s.decode("latin-1")
# (it leaves in how long to wait after some of it)
made = lambda name, ps: re.sub(r"\\$<[^>]*>", "", text(curses.tparm(curses.tigetstr(name) or b"", *ps)))
print(json.dumps([
    [text(curses.tigetstr(name)) for name in names],
    [curses.tigetnum("colors"), curses.tigetnum("it")],
    [curses.tigetflag("am") == 1, curses.tigetflag("bce") == 1],
    [made(name, ps) for name, ps in params],
]))
"""  #171 (line in Coconut source)


@pytest.mark.parametrize("term", _known)  #174 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
def test_terminfo_is_like_curses(term: str):  #175 (line in Coconut source)
    pytest.importorskip("curses")  #176 (line in Coconut source)
    expected = _json.loads(_subprocess.run([  #177 (line in Coconut source)
            _sys.executable,  #179 (line in Coconut source)
            "-c",  #180 (line in Coconut source)
            _curses,  #181 (line in Coconut source)
            term,  #182 (line in Coconut source)
            _json.dumps(_strings),  #183 (line in Coconut source)
            _json.dumps(_parameters)],  #184 (line in Coconut source)
        stdout=_subprocess.PIPE,  #186 (line in Coconut source)
        check=True  #187 (line in Coconut source)
        ).stdout)  #188 (line in Coconut source)
    terminal = unIO(setupTerm(term))  #189 (line in Coconut source)
    text = lambda name: fromMaybe(None, getCapability(terminal, tiGetStr(name)))  #190 (line in Coconut source)
    assert [  #191 (line in Coconut source)
        [text(name) for name in _strings], [  #192 (line in Coconut source)
            fromMaybe(-1, getCapability(terminal, tiGetNum(name)))  #194 (line in Coconut source)
            for name in ("colors", "it")], [  #195 (line in Coconut source)
            fromMaybe(False, getCapability(terminal, tiGetFlag(name)))  #198 (line in Coconut source)
            for name in ("am", "bce")],  #199 (line in Coconut source)
        [tParm(text(name) or "", *ps) for name, ps in _parameters]  #201 (line in Coconut source)
        ] == expected  #202 (line in Coconut source)



def test_terminfo():  #205 (line in Coconut source)
    terminal = unIO(setupTerm("xterm-256color"))  #206 (line in Coconut source)
    assert getCapability(terminal, termColors) == Just(256)  #207 (line in Coconut source)
    assert (isJust)(getCapability(terminal, withBold))  #208 (line in Coconut source)
    assert (isJust)(getCapability(terminal, keyUp))  #209 (line in Coconut source)
    assert getCapability(terminal, tiGetStr("nonsense")) == nothing  #210 (line in Coconut source)
    assert (  #211 (line in Coconut source)
        getCapability(terminal, tiGetStr("nonsense").__alt__(tiGetStr("bold")))  #212 (line in Coconut source)
        == Just("\x1b[1m"))  #213 (line in Coconut source)


# Colors:



def test_colors():  #220 (line in Coconut source)
    assert [rgbColorToColor240(*rgb) for rgb in [(255, 0, 0), (0, 0, 0), (255, 255, 255), (8, 8, 8)]] == [  #221 (line in Coconut source)
        180, 0, 215, 216]  #222 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            n = _coconut.typing.cast(_coconut.typing.Any, None)  #224 (line in Coconut source)
        else:  #224 (line in Coconut source)
            try: n = _coconut_lambda_locals_0['n'] if 'n' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #224 (line in Coconut source)
            except _coconut.NameError: pass  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_lambda_0 = (lambda rgb: (rgbColorToColor240(*rgb)))  #224 (line in Coconut source)
        else:  #224 (line in Coconut source)
            @_coconut_tco  #224 (line in Coconut source)
            def _coconut_lambda_0(rgb):  #224 (line in Coconut source)
                return _coconut_tail_call_of(rgbColorToColor240)(*rgb)  #224 (line in Coconut source)

        return _coconut_lambda_0  #224 (line in Coconut source)
    assert [color240CodeToRGB(n).__fmap__((((lambda rgb: (rgbColorToColor240(*rgb))) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: n, )))))) for n in range(240)] == list(  #224 (line in Coconut source)
        map(Just, range(240)))  #225 (line in Coconut source)



def test_styles():  #229 (line in Coconut source)
    attr = (withForeColor)(((withStyle)(((withStyle)(defAttr, bold)), underline)), green)  #230 (line in Coconut source)
    assert (hasStyle(styleMask(attr), bold), hasStyle(styleMask(attr), italic)) == (  #231 (line in Coconut source)
        True, False)  #232 (line in Coconut source)


# Images:



def test_widths():  #239 (line in Coconut source)
    assert [wcwidth(c) for c in "a\u0301界🎉"] == [1, 0, 2, 2]  #240 (line in Coconut source)
    assert safeWcswidth("a界") == 3  #241 (line in Coconut source)



def _lines(picture: Picture, width: int, height: int) -> T.List[str]:  #244 (line in Coconut source)
    def shown(op: T.Any) -> str:  #245 (line in Coconut source)
        _coconut_case_match_to_0 = op  #246 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #247 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #247 (line in Coconut source)
            text = _coconut.unmatched  #247 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TextSpan if TYPE_CHECKING or _coconut_type(TextSpan) is _coconut_type else _coconut_checkable(TextSpan)):  #247 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, TextSpan, 'TextSpan', 4)  # type: _coconut_matched_fields  #247 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #247 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[3]  #247 (line in Coconut source)
                _coconut_case_match_check_0 = True  #247 (line in Coconut source)
        if _coconut_case_match_check_0:  #247 (line in Coconut source)
            text = _coconut_match_set_name_text  #247 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #247 (line in Coconut source)
            return text  #247 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #248 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #248 (line in Coconut source)
                n = _coconut.unmatched  #248 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Skip if TYPE_CHECKING or _coconut_type(Skip) is _coconut_type else _coconut_checkable(Skip)):  #248 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Skip, 'Skip', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #248 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[0]  #248 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #248 (line in Coconut source)
            if _coconut_case_match_check_0:  #248 (line in Coconut source)
                n = _coconut_match_set_name_n  #248 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #248 (line in Coconut source)
                return "." * n  #248 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #249 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, RowEnd if TYPE_CHECKING or _coconut_type(RowEnd) is _coconut_type else _coconut_checkable(RowEnd)):  #249 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, RowEnd, 'RowEnd', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #249 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #249 (line in Coconut source)
                return ""  #249 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(TextSpan, 4)[0] or TextSpan) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Skip, 1)[0] or Skip) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(RowEnd, 1)[0] or RowEnd):  #246 (line in Coconut source)
                    _coconut.match_already_handled()  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #246 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #246 (line in Coconut source)

        raise _coconut_MatchError('match op:', _coconut_case_match_to_0)  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T, "str": lambda: str})  #245 (line in Coconut source)


    return [  #251 (line in Coconut source)
        "".join(map(shown, row)) for row in displayOpsForPic(picture, (width, height))]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #244 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _shown(image: Image, width: int, height: int) -> T.List[str]:  #256 (line in Coconut source)
    return _coconut_tail_call_of(_lines)(  #256 (line in Coconut source)
        picForImage(image), width, height)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #256 (line in Coconut source)


def test_images():  #261 (line in Coconut source)
    text = _coconut_partial(string, defAttr)  #262 (line in Coconut source)
    both = (_coconut_op_U3c_U7c_U3e)(text("ab"), text("c"))  #263 (line in Coconut source)
    assert (imageWidth(both), imageHeight(both)) == (3, 1)  #264 (line in Coconut source)
    assert _shown((_coconut_op_U3c_U2d_U3e)(both, text("defg")), 5, 3) == ["abc ", "defg", ""]  #265 (line in Coconut source)
    assert _shown((_coconut_op_U3c_U7c_U3e)(vertCat([text("a"), text("b")]), text("c")), 3, 2) == ["ac", "b "]  #266 (line in Coconut source)
    assert _shown(horizCat([text("a"), backgroundFill(2, 1), text("b")]), 5, 1) == [  #267 (line in Coconut source)
        "a  b",]  #268 (line in Coconut source)
    assert _shown(charFill(defAttr, "x", 2, 2), 3, 3) == ["xx", "xx", ""]  #270 (line in Coconut source)
    assert imageWidth(emptyImage) == 0  #271 (line in Coconut source)
    assert _shown(pad(1, 1, 0, 0, text("a")), 3, 2) == ["  ", " a"]  #272 (line in Coconut source)
    assert _shown(translate(2, 0, text("a")), 3, 1) == ["  a",]  #273 (line in Coconut source)



def test_cropping():  #276 (line in Coconut source)
    image = (_coconut_op_U3c_U2d_U3e)(string(defAttr, "hello"), string(defAttr, "world"))  #277 (line in Coconut source)
    assert _shown(cropRight(3, image), 9, 2) == ["hel", "wor"]  #278 (line in Coconut source)
    assert _shown(cropLeft(3, image), 9, 2) == ["llo", "rld"]  #279 (line in Coconut source)
    assert _shown(crop(2, 1, image), 9, 2) == ["he", ""]  #280 (line in Coconut source)
    assert _shown(cropRight(2, string(defAttr, "a界b")), 9, 1) == ["a…",]  #281 (line in Coconut source)
    assert _shown(cropLeft(2, string(defAttr, "a界b")), 9, 1) == ["…b",]  #282 (line in Coconut source)
    big = resize(7, 3, image)  #283 (line in Coconut source)
    assert (imageWidth(big), imageHeight(big)) == (7, 3)  #284 (line in Coconut source)
    # what doesn't fit on the screen isn't shown
    assert _shown(image, 3, 1) == ["hel",]  #286 (line in Coconut source)



def test_layers():  #289 (line in Coconut source)
    front = translate(2, 0, string(defAttr, "XX"))  #290 (line in Coconut source)
    back = (_coconut_op_U3c_U2d_U3e)(string(defAttr, "-----"), string(defAttr, "====="))  #291 (line in Coconut source)
    assert _lines(picForLayers([front, back]), 6, 2) == ["--XX-", "====="]  #292 (line in Coconut source)
    assert _lines(addToTop(picForImage(back), front), 6, 2) == ["--XX-", "====="]  #293 (line in Coconut source)
    filled = picForImage(string(defAttr, "a"))._replace(  #294 (line in Coconut source)
        picBackground=FilledBackground(".", defAttr))  #295 (line in Coconut source)
    assert _lines(filled, 3, 2) == ["a..", "..."]  #297 (line in Coconut source)


# Output:



@_coconut_tco  #303 (line in Coconut source)
def _mock(picture: Picture) -> bytes:  #303 (line in Coconut source)
    written, output = unIO(mockTerminal((5, 2)))  #304 (line in Coconut source)
    context = unIO(displayContext(output, (5, 2)))  #305 (line in Coconut source)
    unIO(outputPicture(context, picture))  #306 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readIORef(written))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mock)  #303 (line in Coconut source)


def test_output():  #310 (line in Coconut source)
    # (as vty's own tests have it: hide the cursor, then each of the lines)
    assert _mock(picForImage(string(defAttr, "abcde"))) == b"HMDAabcdeMDDE"  #312 (line in Coconut source)


# Input:



@_coconut_tco  #318 (line in Coconut source)
def _events(*blocks: bytes) -> T.List[Event]:  #318 (line in Coconut source)
    table = classifyMapForTerm("xterm", unIO(setupTerm("xterm")))  #319 (line in Coconut source)

    @_coconut_tco  #321 (line in Coconut source)
    def go(  #321 (line in Coconut source)
        before: T.Any,  #322 (line in Coconut source)
        rest: T.Tuple[bytes, ...],  #323 (line in Coconut source)
        done: T.List[Event]  #324 (line in Coconut source)
        ) -> T.List[Event]:  #325 (line in Coconut source)
        while True:  #321 (line in Coconut source)
            if not rest:  #326 (line in Coconut source)
                return done  #327 (line in Coconut source)
            events, after = classifyBlock(classify(table), before, rest[0])  #328 (line in Coconut source)
            try:  #329 (line in Coconut source)
                _coconut_tre_check_0 = go is _coconut_recursive_func_0  #329 (line in Coconut source)
            except _coconut.NameError:  #329 (line in Coconut source)
                _coconut_tre_check_0 = False  #329 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #329 (line in Coconut source)
                (before, rest, done,) = (after, rest[1:], done + list(events),)  #329 (line in Coconut source)
                continue  #329 (line in Coconut source)
            else:  #329 (line in Coconut source)
                return _coconut_tail_call_of(go)(after, rest[1:], done + list(events))  #329 (line in Coconut source)
            return None  #321 (line in Coconut source)

    _coconut_recursive_func_0 = go  #321 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T,  #321 (line in Coconut source)
        "bytes": lambda: bytes, "Event": lambda: Event})  #323 (line in Coconut source)


    return _coconut_tail_call_of(go)(nothingRead, blocks, [])  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events)  #318 (line in Coconut source)


def test_keys():  #334 (line in Coconut source)
    assert _events(b"a", b"\xc3\xa9", b"\n", b"\t", b"\x7f") == [  #335 (line in Coconut source)
        EvKey(KChar("a"), ()),  #336 (line in Coconut source)
        EvKey(KChar("é"), ()),  #337 (line in Coconut source)
        EvKey(KEnter(), ()),  #338 (line in Coconut source)
        EvKey(KChar("\t"), ()),  #339 (line in Coconut source)
        EvKey(KBS(), ())]  #340 (line in Coconut source)
    assert _events(b"\x01", b"\x1bx") == [  #342 (line in Coconut source)
        EvKey(KChar("a"), (MCtrl(),)), EvKey(KChar("x"), (MMeta(),))]  #343 (line in Coconut source)
    assert _events(b"\x1b[A", b"\x1bOA", b"\x1b[1;5D", b"\x1b[Z", b"\x1b[3~", b"\x1b[6~", b"\x1b[H") == [  #345 (line in Coconut source)
        EvKey(KUp(), ()),  #346 (line in Coconut source)
        EvKey(KUp(), ()),  #347 (line in Coconut source)
        EvKey(KLeft(), (MCtrl(),)),  #348 (line in Coconut source)
        EvKey(KBackTab(), ()),  #349 (line in Coconut source)
        EvKey(KDel(), ()),  #350 (line in Coconut source)
        EvKey(KPageDown(), ()), EvKey(KHome(), ())]  #351 (line in Coconut source)
    assert _events(b"\x1bOP", b"\x1b[15~") == [EvKey(KFun(1), ()), EvKey(KFun(5), ())]  #353 (line in Coconut source)
    # several can come at once, and one in several parts
    assert _events(b"ab\x1b[Ac") == [  #355 (line in Coconut source)
        EvKey(KChar("a"), ()),  #356 (line in Coconut source)
        EvKey(KChar("b"), ()),  #357 (line in Coconut source)
        EvKey(KUp(), ()),  #358 (line in Coconut source)
        EvKey(KChar("c"), ())]  #359 (line in Coconut source)
    assert _events(b"\xe7\x95", b"\x8c") == [EvKey(KChar("界"), ()),]  #361 (line in Coconut source)



def test_escape_by_itself():  #364 (line in Coconut source)
    assert _events(b"\x1b") == [EvKey(KEsc(), ()),]  #365 (line in Coconut source)



def test_mouse():  #368 (line in Coconut source)
    assert _events(b"\x1b[<0;3;4M", b"\x1b[<0;3;4m", b"\x1b[<65;1;1M", b"\x1b[<18;1;2M") == [  #369 (line in Coconut source)
        EvMouseDown(2, 3, BLeft(), ()),  #370 (line in Coconut source)
        EvMouseUp(2, 3, Just(BLeft())),  #371 (line in Coconut source)
        EvMouseDown(0, 0, BScrollDown(), ()),  #372 (line in Coconut source)
        EvMouseDown(0, 1, BRight(), (MCtrl(),))]  #373 (line in Coconut source)
    assert _events(b"\x1b[M #$", b"\x1b[M##$") == [  #375 (line in Coconut source)
        EvMouseDown(2, 3, BLeft(), ()), EvMouseUp(2, 3, nothing)]  #376 (line in Coconut source)



def test_pastes_and_focus():  #380 (line in Coconut source)
    assert _events(b"\x1b[200~some\ntext\x1b[201~z") == [  #381 (line in Coconut source)
        EvPaste(b"some\ntext"), EvKey(KChar("z"), ())]  #382 (line in Coconut source)
    assert _events(b"\x1b[200~in ", b"three ", b"parts\x1b[20", b"1~") == [  #384 (line in Coconut source)
        EvPaste(b"in three parts"),]  #385 (line in Coconut source)
    assert _events(b"\x1b[I\x1b[O") == [EvGainedFocus(), EvLostFocus()]  #387 (line in Coconut source)


# Settings:



def test_config():  #393 (line in Coconut source)
    config = runParseConfig("vtyrc", b"""\
map _       "\\ESC[B"    KUp   []
map "xterm" "\\ESC[D"    KLeft [MShift]
this is not anything
colorMode "FullColor"
debugLog "/tmp/log"
""")  #400 (line in Coconut source)
    assert config.configInputMap == (  #401 (line in Coconut source)
        (nothing, b"\x1b[B", EvKey(KUp(), ())),  #402 (line in Coconut source)
        (Just("xterm"), b"\x1b[D", EvKey(KLeft(), (MShift(),))))  #403 (line in Coconut source)
    assert (config.configPreferredColorMode, config.configDebugLog) == (  #405 (line in Coconut source)
        Just(FullColor()), Just("/tmp/log"))  #406 (line in Coconut source)


# A whole terminal:



@_coconut_tco  #413 (line in Coconut source)
def _read(fd: int, until: bytes, before: bytes=b"") -> bytes:  #413 (line in Coconut source)
    while True:  #413 (line in Coconut source)
        if until in before:  #414 (line in Coconut source)
            return before  #415 (line in Coconut source)
        try:  #416 (line in Coconut source)
            _coconut_tre_check_0 = _read is _coconut_recursive_func_1  #416 (line in Coconut source)
        except _coconut.NameError:  #416 (line in Coconut source)
            _coconut_tre_check_0 = False  #416 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #416 (line in Coconut source)
            (fd, until, before,) = (fd, until, before + _os.read(fd, 65536),)  #416 (line in Coconut source)
            continue  #416 (line in Coconut source)
        else:  #416 (line in Coconut source)
            return _coconut_tail_call_of(_read)(fd, until, before + _os.read(fd, 65536))  #416 (line in Coconut source)
        return None  #413 (line in Coconut source)


_coconut_recursive_func_1 = _read  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #413 (line in Coconut source)


@pytest.mark.skipif(  #419 (line in Coconut source)
    not hasattr(_os, "openpty"), reason="there are no pseudoterminals here")  #420 (line in Coconut source)
def test_vty():  #422 (line in Coconut source)
    import fcntl  #423 (line in Coconut source)
    import struct  #424 (line in Coconut source)
    import termios  #425 (line in Coconut source)
    outside, inside = _os.openpty()  #426 (line in Coconut source)
    fcntl.ioctl(inside, termios.TIOCSWINSZ, struct.pack("HHHH", 4, 20, 0, 0))  #427 (line in Coconut source)

    def settings() -> T.List[T.Any]:  #429 (line in Coconut source)
        iflag, oflag, cflag, lflag, *rest = termios.tcgetattr(inside)  #430 (line in Coconut source)
        # (PENDIN says that there's input to go through again, which a Mac sets by itself)
        return [iflag, oflag, cflag, lflag & ~getattr(termios, "PENDIN", 0), *rest]  #432 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(settings, None, lambda: {"T": lambda: T})  #429 (line in Coconut source)


    before = settings()  #434 (line in Coconut source)
    config = defaultConfig._replace(configPreferredColorMode=Just(ColorMode16()))  #435 (line in Coconut source)
    vty = unIO(mkVtyWithSettings(config, UnixSettings(inside, inside, "xterm")))  #436 (line in Coconut source)
    try:  #437 (line in Coconut source)
        assert unIO(vty.outputIface.displayBounds) == (20, 4)  #438 (line in Coconut source)
        image = (_coconut_op_U3c_U2d_U3e)(string((withForeColor)(defAttr, red), "stop"), string(  #439 (line in Coconut source)
            (withStyle)  #440 (line in Coconut source)
            (  #439 (line in Coconut source)
            defAttr, bold), "go"))  #440 (line in Coconut source)
        unIO(vty.update(picForImage(image)))  #442 (line in Coconut source)
        first = _read(outside, b"go")  #443 (line in Coconut source)
        assert b"\x1b[31mstop" in first and b"\x1b[?1049h" in first  #444 (line in Coconut source)
        # only what has changed is written
        unIO(  #446 (line in Coconut source)
            vty.update(  #447 (line in Coconut source)
                picForImage((_coconut_op_U3c_U2d_U3e)(  #448 (line in Coconut source)
                    string((withForeColor)(defAttr, red), "stop"),  #449 (line in Coconut source)
                    string(defAttr, "went")))))  #450 (line in Coconut source)
        second = _read(outside, b"went")  #454 (line in Coconut source)
        assert b"stop" not in second, TYPE_CHECKING or _coconut_assert_msg('b"stop" not in second', 'second', second)  #455 (line in Coconut source)
        _os.write(outside, b"q\x1b[A")  #456 (line in Coconut source)
        assert [unIO(vty.nextEvent), unIO(vty.nextEvent)] == [  #457 (line in Coconut source)
            EvKey(KChar("q"), ()), EvKey(KUp(), ())]  #458 (line in Coconut source)
        assert unIO(vty.nextEventNonblocking) == nothing  #460 (line in Coconut source)
        assert not unIO(vty.isShutdown)  #461 (line in Coconut source)
    finally:  #462 (line in Coconut source)
        unIO(vty.shutdown)  #463 (line in Coconut source)
    assert unIO(vty.isShutdown)  #464 (line in Coconut source)
    assert settings() == before  #465 (line in Coconut source)
    assert b"\x1b[?1049l" in _read(outside, b"\x1b[?1049l")  #466 (line in Coconut source)
    _os.close(inside)  #467 (line in Coconut source)
    _os.close(outside)  #468 (line in Coconut source)



def test_inline():  #471 (line in Coconut source)
    written, output = unIO(mockTerminal((5, 2)))  #472 (line in Coconut source)
    unIO(putAttrChange(output, (seqM)(foreColor(red), applyStyle(bold))))  #473 (line in Coconut source)
    # (the first change starts from what's known: the default)
    assert unIO(readIORef(written)) == b"DA"  #475 (line in Coconut source)
    unIO(putAttrChange(output, defaultAll))  #476 (line in Coconut source)
    assert unIO(readIORef(written)) == b"A"  #477 (line in Coconut source)
    with pytest.raises(Exception, match="Cannot removeStyle"):  #478 (line in Coconut source)
        unIO(putAttrChange(output, removeStyle(bold)))  #479 (line in Coconut source)
    unIO(putAttrChange(output, (seqM)(applyStyle(bold), removeStyle(bold))))  #480 (line in Coconut source)
