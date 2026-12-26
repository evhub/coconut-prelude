#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6491dad

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_lucid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prelude.Lucid, many of them from the lucid package's own."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import os  #3 (line in Coconut source)
import tempfile  #4 (line in Coconut source)

if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import lift  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import foldMap  #10 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Monad import forM_  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #14 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #15 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #16 (line in Coconut source)
from prelude.Control.Monad.State import get  #16 (line in Coconut source)
from prelude.Control.Monad.State import modify  #16 (line in Coconut source)
from prelude.Control.Monad.State import put  #16 (line in Coconut source)
from prelude.Control.Monad.State import runState  #16 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #17 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #17 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Lucid")  # type: ignore  # NOQA  #19 (line in Coconut source)
from prelude.Lucid import *  # type: ignore  # NOQA  #19 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA  #19 (line in Coconut source)
from prelude.Lucid.Bootstrap import container_  #20 (line in Coconut source)
from prelude.Lucid.Bootstrap import span3_  #20 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    Rendered = _coconut.TypeAliasType("Rendered", '(_coconut.typing.Tuple[T.Any, str])')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Rendered = _coconut_type_alias('Rendered', '(_coconut.typing.Tuple[T.Any, str])', _coconut.globals())  #23 (line in Coconut source)



def _wrong(cases: T.List[Rendered]) -> _coconut.typing.Sequence[T.Any]:  #26 (line in Coconut source)
    return [(renderText(html), text) for html, text in cases if renderText(html) != text]  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong)  #26 (line in Coconut source)


def test_text() -> None:  #30 (line in Coconut source)
    assert _wrong([  #31 (line in Coconut source)
            ("foo", "foo"),  #33 (line in Coconut source)
            (toHtml("'<>\"&"), "&#39;&lt;&gt;&quot;&amp;"),  #34 (line in Coconut source)
            (toHtmlRaw("<b>1</b>"), "<b>1</b>"),  #35 (line in Coconut source)
            (toHtml("fóo ♫".encode()), "fóo ♫"),  #36 (line in Coconut source)
            (toHtmlRaw(b"<i>"), "<i>"),  #37 (line in Coconut source)
            (mempty, "")]  #38 (line in Coconut source)
        ) == []  #40 (line in Coconut source)
    assert (  #41 (line in Coconut source)
        "Show" not in str(raised(lambda: toHtml(3)))  #42 (line in Coconut source)
        and (isinstance)(raised(lambda: p_(None)), TypeError))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #30 (line in Coconut source)


def test_elements() -> None:  #47 (line in Coconut source)
    assert _wrong([  #48 (line in Coconut source)
            (p_("foo"), "<p>foo</p>"),  #50 (line in Coconut source)
            (p_("'<>"), "<p>&#39;&lt;&gt;</p>"),  #51 (line in Coconut source)
            (p_(p_("Hello!")), "<p><p>Hello!</p></p>"),  #52 (line in Coconut source)
            (p_(), "<p></p>"),  #53 (line in Coconut source)
            (p_(p_("")), "<p><p></p></p>"),  #54 (line in Coconut source)
            (p_(style_("")), "<p><style></style></p>"),  #55 (line in Coconut source)
            (p_(input_()), "<p><input></p>"),  #56 (line in Coconut source)
            (makeXmlElementNoEnd("p"), "<p/>"),  #57 (line in Coconut source)
            (br_([]), "<br>"),  #58 (line in Coconut source)
            (input_([type_("text"),]), '<input type="text">'), (  #59 (line in Coconut source)
                script_("alert('Hello, World!')"),  #61 (line in Coconut source)
                "<script>alert('Hello, World!')</script>"),  #62 (line in Coconut source)
            (script_([src_("a.js"),], ""), '<script src="a.js"></script>'), (  #64 (line in Coconut source)
                style_([style_("inception"),], "a > b"),  #66 (line in Coconut source)
                '<style style="inception">a > b</style>'),  #67 (line in Coconut source)
            (ul_(*map(li_, "abc")), "<ul><li>a</li><li>b</li><li>c</li></ul>"),  #69 (line in Coconut source)
            (ul_(foldMap(li_, ["a", "b"])), "<ul><li>a</li><li>b</li></ul>"),  #70 (line in Coconut source)
            (p_("1 < 2, ", em_("always"), "!"), "<p>1 &lt; 2, <em>always</em>!</p>"),  #71 (line in Coconut source)
            (doctypehtml_(body_("x")), "<!DOCTYPE HTML><html><body>x</body></html>"), (  #72 (line in Coconut source)
                term("my-element", [term("my-attr", "1"),], "x"),  #74 (line in Coconut source)
                '<my-element my-attr="1">x</my-element>')]  #75 (line in Coconut source)
        ) == []  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_elements)  #47 (line in Coconut source)


def test_attributes() -> None:  #81 (line in Coconut source)
    assert _wrong([  #82 (line in Coconut source)
            (p_([class_("foo"),], "foo"), '<p class="foo">foo</p>'),  #84 (line in Coconut source)
            (p_([class_("foo<>"),], "'<>"), '<p class="foo&lt;&gt;">&#39;&lt;&gt;</p>'),  #85 (line in Coconut source)
            (p_([class_("foo"), id_("zot")], "foo"), '<p class="foo" id="zot">foo</p>'), (  #86 (line in Coconut source)
                p_([class_("foo"), style_("attrib")], style_("")),  #88 (line in Coconut source)
                '<p class="foo" style="attrib"><style></style></p>'), (  #89 (line in Coconut source)
                p_([data_("zot", "foo"), checked_], "Go!"),  #92 (line in Coconut source)
                '<p data-zot="foo" checked>Go!</p>'), (  #93 (line in Coconut source)
                a_([title_("<Home>"),], title_("Home")),  #96 (line in Coconut source)
                '<a title="&lt;Home&gt;"><title>Home</title></a>'),  #97 (line in Coconut source)
            (p_([classes_(["a", "b"]),]), '<p class="a b"></p>'),  #99 (line in Coconut source)
            (with_(p_, [class_("foo"),])("foo"), '<p class="foo">foo</p>'),  #100 (line in Coconut source)
            (with_(p_("foo"), [class_("foo"),]), '<p class="foo">foo</p>'), (  #101 (line in Coconut source)
                with_(with_(p_, [class_("foo"),]), [class_("bar"),])("foo"),  #103 (line in Coconut source)
                '<p class="foobar">foo</p>'), (  #104 (line in Coconut source)
                with_(input_([type_("text"),]), [class_("zot"),]),  #107 (line in Coconut source)
                '<input type="text" class="zot">'), (  #108 (line in Coconut source)
                with_(p_("a").__mappend__("b").__mappend__(p_("c")), [id_("x"),]),  #111 (line in Coconut source)
                '<p id="x">a</p>b<p id="x">c</p>'),  #112 (line in Coconut source)
            (with_(p_(em_("a")), [id_("x"),]), '<p id="x"><em>a</em></p>'),  #114 (line in Coconut source)
            (container_("Foo!"), '<div class=" container ">Foo!</div>'),  #115 (line in Coconut source)
            (container_([class_("bar"), id_("zot")], span3_("Foo!")),  #116 (line in Coconut source)
                '<div class=" container bar" id="zot"><div class=" span3 ">Foo!</div></div>')]  #117 (line in Coconut source)
        ) == []  #119 (line in Coconut source)
    assert "isn't an attribute" in str(raised(lambda: ul_([li_(em_("a")),])))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attributes)  #81 (line in Coconut source)


@do  #123 (line in Coconut source)
async def _table(rows: T.List[T.List[int]]) -> Html[int]:  #124 (line in Coconut source)
    await tr_(th_("n"))  #125 (line in Coconut source)
    await forM_(rows, lambda row: tr_(*(td_(show(x)) for x in row)))  #126 (line in Coconut source)
    return pure(len(rows))  #127 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #123 (line in Coconut source)


def test_monad() -> None:  #130 (line in Coconut source)
    assert renderText(table_(_table([[1, 2], [3,]]))) == (  #131 (line in Coconut source)
        "<table><tr><th>n</th></tr><tr><td>1</td><td>2</td></tr><tr><td>3</td></tr></table>")  #132 (line in Coconut source)
    assert evalHtmlT(table_(_table([[1,], [2,]]))) == pure(2)  #134 (line in Coconut source)
    assert (  #135 (line in Coconut source)
        show(p_("x")) == "<p>x</p>" == repr(p_("x"))  #136 (line in Coconut source)
        and renderBS(p_("é")) == "<p>é</p>".encode())  #137 (line in Coconut source)
    size = 20000  #139 (line in Coconut source)
    assert len(renderText(forM_(range(size), lambda _: br_()))) == 4 * size  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        len(renderText(reduce(lambda inner, _: b_(inner), range(size), toHtml(""))))  #142 (line in Coconut source)
        == 7 * size)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monad)  #130 (line in Coconut source)


@do  #147 (line in Coconut source)
async def _numbered() -> HtmlT[T.Any, Unit]:  #148 (line in Coconut source)
    x = await get  #149 (line in Coconut source)
    await put(x + 1)  #150 (line in Coconut source)
    return li_(show(x))  #151 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #147 (line in Coconut source)


def test_transformer() -> None:  #154 (line in Coconut source)
    expected = "<ul>" + "".join((f"<li>{i}</li>" for i in range(1, 4))) + "</ul>"  #155 (line in Coconut source)
    page = ul_(replicateM_(3, _numbered()))  #156 (line in Coconut source)
    assert renderText(evalState(commuteHtmlT(page), 1)) == expected  #157 (line in Coconut source)
    assert runState(renderTextT(page), 1) == (expected, 4)  #158 (line in Coconut source)
    assert runReader(renderTextT(local(_coconut_partial((_coconut.operator.add), 1), (bind)(asks(show), p_))), 1) == "<p>2</p>"  #159 (line in Coconut source)
    assert runWriter(renderTextT(b_((bind)(lift(tell(["log",])), (lambda _: i_("x")))))) == (  #160 (line in Coconut source)
        "<b><i>x</i></b>", ["log",])  #161 (line in Coconut source)

    @do  #164 (line in Coconut source)
    async def relaxed() -> HtmlT[T.Any, Unit]:  #165 (line in Coconut source)
        await modify(_coconut_partial((_coconut.operator.add), 1))  #166 (line in Coconut source)
        return relaxHtmlT(p_("x"))  #167 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(relaxed, None, lambda: {"HtmlT": lambda: HtmlT, "T": lambda: T, "Unit": lambda: Unit})  #164 (line in Coconut source)


    assert runState(renderTextT(relaxed()), 1) == ("<p>x</p>", 2)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer)  #154 (line in Coconut source)


def test_io() -> None:  #172 (line in Coconut source)
    @do  #173 (line in Coconut source)
    async def page(ref: T.Any) -> HtmlT[T.Any, Unit]:  #174 (line in Coconut source)
        await p_("before")  #175 (line in Coconut source)
        await lift(modifyIORef(ref, _coconut_partial((_coconut.operator.add), 1)))  #176 (line in Coconut source)
        n = await lift(readIORef(ref))  #177 (line in Coconut source)
        return with_(p_, [id_("n"),])(show(n))  #178 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(page, None, lambda: {"T": lambda: T, "HtmlT": lambda: HtmlT, "Unit": lambda: Unit})  #173 (line in Coconut source)


    ref = unsafePerformIO(newIORef(1))  #180 (line in Coconut source)
    assert unsafePerformIO(renderBST(page(ref))) == b'<p>before</p><p id="n">2</p>'  #181 (line in Coconut source)
    assert (  #182 (line in Coconut source)
        unsafePerformIO(renderTextT(with_(page(ref), [class_("x"),])))  #183 (line in Coconut source)
        == '<p class="x">before</p><p id="n" class="x">3</p>')  #184 (line in Coconut source)
    with tempfile.TemporaryDirectory() as folder:  #186 (line in Coconut source)
        path = os.path.join(folder, "out.html")  #187 (line in Coconut source)
        unsafePerformIO(renderToFile(path, p_("saved")))  #188 (line in Coconut source)
        with open(path) as file:  #189 (line in Coconut source)
            assert file.read() == "<p>saved</p>"  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_io)  #172 (line in Coconut source)
