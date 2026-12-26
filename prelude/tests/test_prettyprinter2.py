#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6031a5c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_prettyprinter2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of Prettyprinter: layoutSmart, stream and tree renderers, terminal styles, and text."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import prelude.Prettyprinter as P  #5 (line in Coconut source)
import prelude.Prettyprinter.Render.Terminal as Term  #6 (line in Coconut source)
import prelude.Prettyprinter.Render.Util.SimpleDocTree as Tree  #7 (line in Coconut source)
import prelude.Prettyprinter.Render.Util.StackMachine as Stack  #8 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import mappend  #9 (line in Coconut source)
from prelude.Control.Monad.State import modify  #10 (line in Coconut source)
from prelude.Control.Monad.State import execState  #10 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #11 (line in Coconut source)
from prelude.Prettyprinter.Symbols.Unicode import d6699quotes  #12 (line in Coconut source)
from prelude.Prettyprinter.Symbols.Unicode import bullet  #12 (line in Coconut source)
from prelude.Prettyprinter.Util import reflow  #13 (line in Coconut source)
from prelude.Prettyprinter.Util import words  #13 (line in Coconut source)
from prelude.Prettyprinter.Util import putDocW  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def at_width(n: int, doc: T.Any, layout: T.Any=P.layoutPretty) -> str:  #16 (line in Coconut source)
    return _coconut_tail_call_of(P.renderString)(layout(P.LayoutOptions(P.AvailablePerLine(n, 1.0)), doc))  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at_width)  #16 (line in Coconut source)


def fun(x: T.Any) -> P.Doc:  #20 (line in Coconut source)
    return P.hang(2, P.hcat(["fun(", P.softline_, x])) + ")"  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fun)  #20 (line in Coconut source)


def test_layout_smart() -> None:  #23 (line in Coconut source)
    doc = fun(fun(fun(fun(fun(P.align(P.list(["abcdef", "ghijklm"])))))))  #24 (line in Coconut source)
    assert at_width(26, doc) == """fun(fun(fun(fun(fun(
                  [ abcdef
                  , ghijklm ])))))"""  #27 (line in Coconut source)
    assert at_width(26, doc, P.layoutSmart) == """fun(
  fun(
    fun(
      fun(
        fun(
          [ abcdef
          , ghijklm ])))))"""  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_layout_smart)  #23 (line in Coconut source)


def test_layout_smart_agrees_when_all_fits() -> None:  #37 (line in Coconut source)
    items = P.align(P.list([P.pretty("x" * (i % 9)) for i in range(300)]))  #38 (line in Coconut source)
    assert at_width(80, items, P.layoutSmart) == at_width(80, items)  #39 (line in Coconut source)
    nested = reduce(  #40 (line in Coconut source)
        lambda doc, _: P.group(P.hang(1, P.vsep(["a", doc]))), range(200), P.pretty("end"))  #41 (line in Coconut source)
    assert at_width(40, nested, P.layoutSmart).splitlines()[-1].strip().endswith("end")  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_layout_smart_agrees_when_all_fits)  #37 (line in Coconut source)


def test_fuse() -> None:  #46 (line in Coconut source)
    doc = P.hcat(["a", "b", P.nest(2, P.hcat(["c", "d", P.line, "e"]))])  #47 (line in Coconut source)
    deep = P.fuse(P.Deep(), doc)  #48 (line in Coconut source)
    assert str(deep) == str(doc) == "abcd\n  e"  #49 (line in Coconut source)
    assert P.layoutPretty(P.defaultLayoutOptions, deep) == (  #50 (line in Coconut source)
        P.SText("ab"), P.SText("cd"), P.SLine(2), P.SText("e"))  #51 (line in Coconut source)
    assert P.fuse(P.Shallow(), P.hcat(["a",] * 20000)) == P.pretty("a" * 20000)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fuse)  #46 (line in Coconut source)


annotated = ((_coconut_op_U3c_U2b_U3e)(  #56 (line in Coconut source)
    P.pretty("hello"), P.annotate("b", P.hcat(["wor", P.annotate("i", "ld")])) + "!"))  #57 (line in Coconut source)
stream = P.layoutPretty(P.defaultLayoutOptions, annotated)  #59 (line in Coconut source)


def test_stream_annotations() -> None:  #62 (line in Coconut source)
    assert P.unAnnotateS(stream) == P.layoutPretty(  #63 (line in Coconut source)
        P.defaultLayoutOptions, P.unAnnotate(annotated))  #64 (line in Coconut source)
    assert P.reAnnotateS(str.upper, stream) == P.layoutPretty(  #66 (line in Coconut source)
        P.defaultLayoutOptions, P.reAnnotate(str.upper, annotated))  #67 (line in Coconut source)
    only_i = P.alterAnnotationsS(lambda a: Just(a) if a == "i" else nothing, stream)  #69 (line in Coconut source)
    assert (  #70 (line in Coconut source)
        Stack.renderSimplyDecorated(ident, const("<"), const(">"), only_i)  #71 (line in Coconut source)
        == "hello wor<ld>!")  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stream_annotations)  #62 (line in Coconut source)


def test_remove_trailing_whitespace() -> None:  #76 (line in Coconut source)
    doc = P.vsep(["a  ", P.hcat(["b", " ", " "]), P.annotate("x", "c  "), "d"])  #77 (line in Coconut source)
    trimmed = P.removeTrailingWhitespace(P.layoutPretty(P.defaultLayoutOptions, doc))  #78 (line in Coconut source)
    assert P.renderString(trimmed) == "a\nb\nc  \nd"  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_remove_trailing_whitespace)  #76 (line in Coconut source)


def test_decorated() -> None:  #82 (line in Coconut source)
    assert (  #83 (line in Coconut source)
        Stack.renderSimplyDecorated(ident, lambda a: f"<{a}>", lambda a: f"</{a}>", stream)  #84 (line in Coconut source)
        == "hello <b>wor<i>ld</i></b>!")  #85 (line in Coconut source)
    tree = Tree.treeForm(stream)  #87 (line in Coconut source)
    html = lambda tag, inside: f"<{tag}>{inside}</{tag}>"  #88 (line in Coconut source)
    assert Tree.renderSimplyDecorated(ident, html, tree) == "hello <b>wor<i>ld</i></b>!"  #89 (line in Coconut source)
    assert (  #90 (line in Coconut source)
        Tree.renderSimplyDecorated(ident, html, Tree.unAnnotateST(tree))  #91 (line in Coconut source)
        == "hello world!")  #92 (line in Coconut source)
    twice = Tree.alterAnnotationsST(lambda a: [a, "u"], tree)  #94 (line in Coconut source)
    assert (  #95 (line in Coconut source)
        Tree.renderSimplyDecorated(ident, html, twice)  #96 (line in Coconut source)
        == "hello <b><u>wor<i><u>ld</u></i></u></b>!")  #97 (line in Coconut source)
    assert Tree.treeForm(()) == Tree.STEmpty()  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decorated)  #82 (line in Coconut source)


def test_decorated_with_effects() -> None:  #102 (line in Coconut source)
    tick = (lambda _: modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #103 (line in Coconut source)
    assert execState(Stack.renderSimplyDecoratedA(tick, tick, tick, stream), 0) == len(  #104 (line in Coconut source)
        stream)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decorated_with_effects)  #102 (line in Coconut source)


def test_terminal() -> None:  #109 (line in Coconut source)
    style = (mappend)(Term.color(Term.Red()), Term.bold)  #110 (line in Coconut source)
    doc = P.annotate(style, P.hcat(["a", P.annotate(Term.underlined, "b"), "c"])) + "d"  #111 (line in Coconut source)
    rendered = Term.renderStrict(P.layoutPretty(P.defaultLayoutOptions, doc))  #112 (line in Coconut source)
    assert rendered == "\x1b[0;1;91ma\x1b[0;4;1;91mb\x1b[0;1;91mc\x1b[0md", TYPE_CHECKING or _coconut_assert_msg('rendered == "\\x1b[0;1;91ma\\x1b[0;4;1;91mb\\x1b[0;1;91mc\\x1b[0md"', 'rendered', rendered)  #113 (line in Coconut source)
    assert (mappend)(Term.color(Term.Red()), Term.colorDull(Term.Blue())) == Term.color(  #114 (line in Coconut source)
        Term.Red())  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_terminal)  #109 (line in Coconut source)


def test_text(capsys: T.Any) -> None:  #119 (line in Coconut source)
    lorem = "Lorem ipsum dolor sit amet, consectetur adipisicing elit"  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        at_width(20, reflow(lorem))  #122 (line in Coconut source)
        == "Lorem ipsum dolor\nsit amet,\nconsectetur\nadipisicing elit")  #123 (line in Coconut source)
    assert str(P.tupled(words("a b"))) == "(a, b)"  #125 (line in Coconut source)
    unIO(putDocW(5, reflow("ab cd ef")))  #126 (line in Coconut source)
    assert capsys.readouterr().out == "ab cd\nef"  #127 (line in Coconut source)
    assert str((_coconut_op_U3c_U2b_U3e)(bullet, d6699quotes("x"))) == "• “x”"  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #119 (line in Coconut source)
