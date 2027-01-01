#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1be3acaa

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_scalpel.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Text.HTML.Scalpel, whose cases are mostly scalpel-core's own tests."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
import pytest  #4 (line in Coconut source)

from prelude import IO  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Nothing  #6 (line in Coconut source)
from prelude import do  #6 (line in Coconut source)
from prelude import empty  #6 (line in Coconut source)
from prelude import liftA2  #6 (line in Coconut source)
from prelude import map  #6 (line in Coconut source)
from prelude import mapM  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import sequence  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #19 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #19 (line in Coconut source)
from prelude.Control.Applicative import many  #20 (line in Coconut source)
from prelude.base.classes import liftIO  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #22 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #24 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #24 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #25 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #26 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #27 (line in Coconut source)
from prelude.Text.HTML.Scalpel import AnyAttribute  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import AnyTag  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import Config  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import ScraperT  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import TagSpec  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import anySelector  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import atDepth  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import attr  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import attrs  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import chroot  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import chroots  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import hasClass  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import html  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import htmls  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import inSerial  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import innerHTML  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import innerHTMLs  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import match  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import matches  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import notP  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import position  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import scrapeStringLike  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import scrapeT  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import scrapeURL  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import scrapeURLWithConfig  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import seekBack  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import seekNext  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import stepBack  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import stepNext  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import tagSelector  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import text  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import textSelector  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import texts  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import untilBack  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import untilNext  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import utf8Decoder  #28 (line in Coconut source)
from prelude.Text.HTML.Scalpel import _coconut_op_U40_U3d_U3d  #66 (line in Coconut source)
from prelude.Text.HTML.Scalpel import _coconut_op_U40_U3d_U7e  #66 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseTags  #67 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegex  #68 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    Got = _coconut.TypeAliasType("Got", 'ScraperT[TagSpec, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    Got = _coconut_type_alias('Got', 'ScraperT[TagSpec, T.Any, T.Any]', _coconut.globals())  #70 (line in Coconut source)



# (tags that are closed out of order)
@pytest.mark.parametrize("page, scraper, expected", [("<a>foo</a><a>bar</a>", htmls("a"), ["<a>foo</a>", "<a>bar</a>"]), ("<b><a>foo</a></b>", htmls("a"), ["<a>foo</a>",]), ("<a><a>foo</a></a>", htmls("a"), ["<a><a>foo</a></a>", "<a>foo</a>"]), ("<a>foo</a>", htmls("b"), []), ("<a>foo", htmls("a"), ["<a>",]), ('<a>foo</a><a key="value">bar</a>', htmls("a" @ ((_coconut_op_U40_U3d_U3d)("key", "value"))), ['<a key="value">bar</a>',]), ("<a><b><c>foo</c></b></a>", htmls(tagSelector("a") // "b" // "c"), ["<c>foo</c>",]), ("<c><a><b>foo</b></a></c><c><a><d><b>bar</b></d></a></c><b>baz</b>", htmls(tagSelector("a") // "b"), ["<b>foo</b>", "<b>bar</b>"]), ('<a class="a b">foo</a>', htmls("a" @ hasClass("a")), ['<a class="a b">foo</a>',]), ('<a class="a b">foo</a>', htmls("a" @ hasClass("c")), []), ('<a>foo</a><a class="a b">bar</a><a class="b">baz</a>', texts("a" @ notP(hasClass("a"))), ["foo", "baz"]), ('<a key="value">foo</a>', texts("a" @ ((_coconut_op_U40_U3d_U7e)("key", makeRegex("va(foo|bar|lu)e")))), ["foo",]), ('<a foo="other">foo</a><a bar="value">bar</a>', texts("a" @ ((_coconut_op_U40_U3d_U3d)(AnyAttribute(), "value"))), ["bar",]), ('<a foo="value">foo</a><b bar="value">bar</b>', texts(AnyTag @ ((_coconut_op_U40_U3d_U3d)(AnyAttribute(), "value"))), ["foo", "bar"]), ('<a foo="bar">1</a><a foo="foo">2</a><a bar="bar">3</a>', texts(AnyTag @ match((_coconut.operator.eq))), ["2", "3"]), ("<a>foo</a><a>bar</a>", text("a"), "foo"), ("<a>foo</a><a>bar</a>", texts("a").__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, _coconut_complex_partial(_coconut.operator.eq, {1: "foo"}, 2, ())), (list, 0, False))), [True, False]), ("<a key1=foo/><b key1=bar key2=foo /><a key1=bar key2=baz />", attr("key2", "a" @ ((_coconut_op_U40_U3d_U3d)("key1", "bar"))), "baz"), ("<a><b>foo</b></a><b>bar</b>", chroot("a", texts("b")), ["foo",]), ("<a><b>foo</b></a><a>none</a><a><b>bar</b></a>", chroots("a", text("b")), ["foo", "bar"]), ("<a><b>foo</b></a><a><c>bar</c></a>", (_coconut_op_U3c_U7c_U3e)(text(tagSelector("a") // "d"), text(tagSelector("a") // "c")), "bar"), ("<img src='foobar'>", attr("src", "img"), "foobar"), ("<a>foo</a><A>bar</A>", texts("A"), ["foo", "bar"]), ("<a B=C>foo</a>", texts("A" @ ((_coconut_op_U40_U3d_U3d)("b", "C"))), ["foo",]), ("<a B=C>foo</a>", texts("A" @ ((_coconut_op_U40_U3d_U3d)("b", "c"))), []), ("<body><div></div></body>", html("div"), "<div></div>"), ("<a>1<b>2</b>3</a>", innerHTML(anySelector), "1<b>2</b>3"), ("<a>", innerHTML(anySelector), ""), ("<a>foo</a><a>bar</a>", innerHTMLs("a"), ["foo", "bar"]), ('<div id="a"><div id="b"><div id="c"></div></div></div>', attrs("id", tagSelector("div") // "div"), ["b", "c"]), ("<a>1<b>2<c>3</c>4</b>5</a>", text(anySelector), "12345"), ("<div><p>p1</p><p>p2</p><blockquote><p>p3</p></blockquote><p>p4</p>", texts("p"), ["p1", "p2", "p3", "p4"]), ("<a><b>1</b><c><b>2</b></c></a>", texts((atDepth)(tagSelector("a") // "b", 1)), ["1",]), ("<a><b>1</b><c><b>2</b></c></a>", texts((atDepth)(tagSelector("a") // "b", 2)), ["2",]), ("<a><b class='foo'>1</b><c><b class='foo'>2</b></c></a>", texts((atDepth)(tagSelector("a") // "b" @ hasClass("foo"), 1)), ["1",]), ("<a><b><c><d>1</d></b></c></a>", texts((atDepth)(tagSelector("a") // "d", 3)), ["1",]), ("<a><b><c><d>2</d></b></c></a>", texts((atDepth)(tagSelector("b") // "d", 1)), ["2",]), ("<a><b><c><d>2</d></b></c></a>", texts(tagSelector("b") // "d"), ["2",]), ("<b><c><d>2</d></b></c>", texts(tagSelector("b") // "d"), ["2",]), ("<b><c><d>2</d></b></c>", texts(tagSelector("c") // "d"), ["2",]), ("<a><b><c><d>2</d></c></a></b>", texts((atDepth)(tagSelector("a") // "d", 2)), ["2",]), ("<a>1<b>2</a>3</b>4", texts(textSelector), ["1", "2", "3", "4"]), ("1<a>2</a>3<b>4<c>5</c>6</b>7", texts(textSelector), list("1234567")), ("1<a>2</a>3<b>4<c>5</c>6</b>7", texts((atDepth)(anySelector, 0)), ["1", "2", "3", "456", "7"]), ("<a>1</a>", matches("b"), None), ("<a>1</a>", matches("a"), ()), ("<a>1</a>", attr("href", "a"), ""), ("text", attr("href", anySelector), None)])  # NOQA (matmul)  #73 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
def test_scrape(page: str, scraper: Got, expected: T.Any) -> None:  #132 (line in Coconut source)
    found = scrapeStringLike(page, scraper)  #133 (line in Coconut source)
    assert found == (Nothing() if expected is None else Just(expected))  #134 (line in Coconut source)
    assert scrapeStringLike(page.encode(), scraper) == found  #135 (line in Coconut source)



def test_do() -> None:  #138 (line in Coconut source)
    @do  #139 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ScraperT": lambda: not TYPE_CHECKING and ScraperT, "TagSpec": lambda: not TYPE_CHECKING and TagSpec, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #140 (line in Coconut source)
    async def with_a_b() -> ScraperT[TagSpec, T.Any, str]:  #140 (line in Coconut source)
        words = await text(anySelector)  #141 (line in Coconut source)
        _ = await (pure(()) if "b" in words else empty)  #142 (line in Coconut source)
        return html(anySelector)  #143 (line in Coconut source)


    assert (  #145 (line in Coconut source)
        scrapeStringLike("<a>foo</a><a>bar</a><a>baz</a>", chroot("a", with_a_b()))  #146 (line in Coconut source)
        == Just("<a>bar</a>"))  #147 (line in Coconut source)

    @do  #150 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ScraperT": lambda: not TYPE_CHECKING and ScraperT, "TagSpec": lambda: not TYPE_CHECKING and TagSpec, "T": lambda: not TYPE_CHECKING and T, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str})  #151 (line in Coconut source)
    async def numbered() -> ScraperT[TagSpec, T.Any, (_coconut.typing.Tuple[int, str])]:  #151 (line in Coconut source)
        i = await position  #152 (line in Coconut source)
        return pure((i, await text(anySelector)))  #153 (line in Coconut source)


    page = "<article><p>A</p></article><article><p>B</p><p>C</p></article>"  #155 (line in Coconut source)
    assert scrapeStringLike(page, chroots("article", chroots("p", numbered()))) == Just(  #156 (line in Coconut source)
        [[(0, "A"),], [(0, "B"), (1, "C")]])  #157 (line in Coconut source)

    @do  #160 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ScraperT": lambda: not TYPE_CHECKING and ScraperT, "TagSpec": lambda: not TYPE_CHECKING and TagSpec, "T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str})  #161 (line in Coconut source)
    async def only_one() -> ScraperT[TagSpec, T.Any, str]:  #161 (line in Coconut source)
        _coconut_match_to_0 = await text("a")  #162 (line in Coconut source)
        _coconut_match_check_0 = False  #162 (line in Coconut source)
        if _coconut_match_to_0 == "1":  #162 (line in Coconut source)
            _coconut_match_check_0 = True  #162 (line in Coconut source)
        if _coconut_match_check_0 is False:  #162 (line in Coconut source)
            raise _coconut_MatchError('"1" = await text("a")', _coconut_match_to_0)  #162 (line in Coconut source)

        return pure("OK")  #163 (line in Coconut source)


    assert scrapeStringLike("<a>1</a>", only_one()) == Just("OK")  #165 (line in Coconut source)
    assert scrapeStringLike("<a>2</a>", only_one()) == Nothing()  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do)  #138 (line in Coconut source)


@pytest.mark.parametrize("page, scraper, expected", [("<a>1</a><b>2</b><a>3</a>", liftA2((_coconut_comma_op), stepNext(text("a")), stepNext(text("b"))), ("1", "2")), ("<a>1</a><b>2</b>", sequence([stepNext(text(anySelector)),] * 3), None), ("<a>1</a><b>2</b><a>3</a>", liftA2((_coconut_comma_op), seekNext(text("b")), seekNext(text("a"))), ("2", "3")), ("<a>1</a><b>2</b><a>3</a>", seekNext(text("c")), None), ("<a>1</a><b>2</b><c>3</c>", liftA2((_coconut_comma_op), seekNext(text("c")), seekBack(text("a"))), ("3", "1")), ("1<a foo=bar>2</a>3", many((_coconut_op_U3c_U7c_U3e)(stepNext(text((atDepth)(textSelector, 0))), stepNext(attr("foo", (atDepth)("a", 0))))), ["1", "bar", "3"]), ("<h2>A</h2><p>1</p><p>2</p><h2>B</h2><h2>C</h2><br><p>3</p>", many(liftA2((_coconut_comma_op), seekNext(text("h2")), untilNext(matches("h2"), many(seekNext(text("p")))))), [("A", ["1", "2"]), ("B", []), ("C", ["3",])]), ("<a>0</a><b>1</b><b>2</b><b>3</b><a>4</a>", (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(seekNext(matches("b")), seekNext(text("a"))), untilBack(matches("a"), many(stepBack(text("b"))))), ["3", "2", "1"])])  # NOQA (matmul)  #169 (line in Coconut source)
@_coconut_lazy_annotated  #191 (line in Coconut source)
def test_serial(page: str, scraper: T.Any, expected: T.Any) -> None:  #191 (line in Coconut source)
    found = Nothing() if expected is None else Just(expected)  #192 (line in Coconut source)
    assert scrapeStringLike(page, inSerial(scraper)) == found  #193 (line in Coconut source)
    assert (  #194 (line in Coconut source)
        scrapeStringLike(  #195 (line in Coconut source)
            f"<x>before</x><div>{page}</div>", chroot("div", inSerial(scraper)))  #196 (line in Coconut source)
        == found)  #198 (line in Coconut source)



def test_transformer() -> None:  #202 (line in Coconut source)
    seen = unIO(newIORef([]))  #203 (line in Coconut source)

    @do  #205 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ScraperT": lambda: not TYPE_CHECKING and ScraperT, "TagSpec": lambda: not TYPE_CHECKING and TagSpec, "IO": lambda: not TYPE_CHECKING and IO, "str": lambda: not TYPE_CHECKING and str})  #206 (line in Coconut source)
    async def noted() -> ScraperT[TagSpec, IO, str]:  #206 (line in Coconut source)
        found = await text(anySelector)  #207 (line in Coconut source)
        _ = await lift(modifyIORef(seen, lambda xs: [*xs, found]))  #208 (line in Coconut source)
        _ = await liftIO(modifyIORef(seen, lambda xs: [*xs, found.upper()]))  #209 (line in Coconut source)
        return pure(found)  #210 (line in Coconut source)


    tags = parseTags("<a>x</a><b></b><a>y</a>")  #212 (line in Coconut source)
    assert unIO(scrapeT(chroots("a", noted()), tags)) == Just(["x", "y"])  #213 (line in Coconut source)
    assert unIO(readIORef(seen)) == ["x", "X", "y", "Y"]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer)  #202 (line in Coconut source)


def test_large() -> None:  #217 (line in Coconut source)
    # (none of these use Python's stack for each tag, or take quadratic time)
    n = 5000  #219 (line in Coconut source)
    deep = "<div>" * n + "x" + "</div>" * n  #220 (line in Coconut source)
    assert scrapeStringLike(deep, texts(textSelector)) == Just(["x",])  #221 (line in Coconut source)
    assert scrapeStringLike(deep, texts((atDepth)(anySelector, n))) == Just(["x",])  #222 (line in Coconut source)
    wide = "<ul>" + "<li>x</li>" * n + "</ul>"  #223 (line in Coconut source)
    assert scrapeStringLike(wide, texts((atDepth)(tagSelector("ul") // "li", 1))) == Just(  #224 (line in Coconut source)
        ["x",] * n)  #225 (line in Coconut source)
    assert (  #227 (line in Coconut source)
        scrapeStringLike(wide, chroot("ul", inSerial(many(stepNext(text("li"))))))  #228 (line in Coconut source)
        == Just(["x",] * n))  #229 (line in Coconut source)
    assert (  #231 (line in Coconut source)
        scrapeStringLike("<b>1</b>" + "<i>2</i>" * n, inSerial(seekNext(text("u"))))  #232 (line in Coconut source)
        == Nothing())  #233 (line in Coconut source)
    # (each of these is closed after the next one starts)
    crossed = "<x0>" + "".join([f"<x{i + 1}>{i}</x{i}>" for i in range(500)])  #236 (line in Coconut source)
    assert scrapeStringLike(crossed, texts(textSelector)) == Just(  #237 (line in Coconut source)
        [str(i) for i in range(500)])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large)  #217 (line in Coconut source)


def test_urls() -> None:  #242 (line in Coconut source)
    page = "<p class=a>é</p>"  #243 (line in Coconut source)
    answer = lambda request: (  #244 (line in Coconut source)
        ("text/html; Charset=UTF-8", page.encode())  #245 (line in Coconut source)
        if request.rawPathInfo == b"/utf8"  #246 (line in Coconut source)
        else ("text/html", page.encode("latin-1")))  #247 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            request = respond = _coconut.typing.cast(_coconut.typing.Any, None)  #249 (line in Coconut source)
        else:  #249 (line in Coconut source)
            try: request = _coconut_lambda_locals_0['request'] if 'request' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #249 (line in Coconut source)
            except _coconut.NameError: pass  #249 (line in Coconut source)
            try: respond = _coconut_lambda_locals_0['respond'] if 'respond' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #249 (line in Coconut source)
            except _coconut.NameError: pass  #249 (line in Coconut source)
        @_coconut_tco  #249 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #249 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut.unmatched  #249 (line in Coconut source)
                _coconut_match_set_name_body = _coconut.unmatched  #249 (line in Coconut source)
                kind = _coconut.unmatched  #249 (line in Coconut source)
                body = _coconut.unmatched  #249 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #249 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((kind, body))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #249 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #249 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((kind, body))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut_match_temp_0[0]  #249 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_match_temp_0[1]  #249 (line in Coconut source)
            if _coconut_match_kwargs:  #249 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((kind, body))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #249 (line in Coconut source)
            body = _coconut_match_set_name_body  #249 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #249 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((kind, body))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", kind.encode()),], body))  #249 (line in Coconut source)

        return _coconut_lambda_0  #249 (line in Coconut source)
    app = lambda request, respond: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: request, lambda: respond, ))))(  #249 (line in Coconut source)
        answer(request))  #250 (line in Coconut source)

    @_coconut_tco  #253 (line in Coconut source)
    def scraped(port: int) -> IO[T.Any]:  #253 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(  #254 (line in Coconut source)
            lambda path: scrapeURL(  #255 (line in Coconut source)
                f"http://127.0.0.1:{port}/{path}", text("p" @ hasClass("a"))),  #256 (line in Coconut source)
            ["utf8", "latin1"])  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(scraped, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #253 (line in Coconut source)


    assert unIO(withApplication(pure(app), scraped)) == [Just("é"), Just("é")]  #261 (line in Coconut source)
    manager = unIO(newManager(defaultManagerSettings))  #262 (line in Coconut source)
    config = Config(decoder=utf8Decoder, manager=Just(manager))  #263 (line in Coconut source)
    assert unIO(withApplication(  #264 (line in Coconut source)
        pure(app),  #265 (line in Coconut source)
        lambda port: scrapeURLWithConfig(  #266 (line in Coconut source)
            config, f"http://127.0.0.1:{port}/latin1", text("p"))  #267 (line in Coconut source)
        )) == Just("\ufffd")  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urls)  #242 (line in Coconut source)
