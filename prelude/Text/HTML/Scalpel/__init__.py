#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7fcdc2c8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/HTML/Scalpel/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.Scalpel (the scalpel package): getting values out of web pages.

A selector says which parts of a page to look at, and a scraper what to get from them:

    @do
    async def comment() -> ScraperT[TagSpec, T.Any, Comment]:
        author = await text("span" @ hasClass("author"))
        words = await text("div" @ hasClass("text")) <|> attr("src", "img")
        return Comment(author, words)

    scrapeURL("http://example.com/article.html", chroots("div" @ hasClass("comment"), comment()))
    # IO (Maybe [Comment]), without the comments that comment() fails for

`"div" @ hasClass("text")` is a div of this class, and `"ul" @ hasClass("menu") // "li"` is any
li somewhere in such a ul. attrs, htmls, texts, and chroots are about every match, and attr,
html, text, and chroot about the first one. A scraper that looks for something that isn't there
fails, so `<|>`, optional, many, and guard do what they do for parsers. inSerial is for what's
beside something rather than in it:

    # each heading, and the paragraphs up to the next one
    inSerial(many(liftA2((,), seekNext(text("h2")), untilNext(matches("h2"), many(seekNext(text("p")))))))

scrapeStringLike is for a page that you already have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)

from prelude.base.classes import bind  #29 (line in Coconut source)
from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.base.types import maybe  #31 (line in Coconut source)
import prelude.Network.HTTP.Client as HTTP  #32 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import getGlobalManager  #33 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #34 (line in Coconut source)
from prelude.Text.HTML.TagSoup import Tag  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseTags  #35 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import Scraper  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import ScraperT  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import asScraperT  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import attr  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import attrs  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import chroot  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import chroots  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import html  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import htmls  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import innerHTML  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import innerHTMLs  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import matches  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import position  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import scrape  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import scrapeStringLike  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import scrapeStringLikeT  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import scrapeT  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import text  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import texts  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import AnyAttribute  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import AnyTag  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import AttributeName  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import AttributePredicate  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import Selector  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import anySelector  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import atDepth  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import hasClass  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import match  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import notP  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import tagSelector  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import textSelector  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import TagSpec  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import toSelector  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import _coconut_op_U40_U3d_U3d  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import _coconut_op_U40_U3d_U7e  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import SerialScraper  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import SerialScraperT  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import Siblings  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import inSerial  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import seekBack  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import seekNext  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import stepBack  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import stepNext  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import untilBack  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Serial import untilNext  # NOQA (re-exported)  #74 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    URL = _coconut.TypeAliasType("URL", 'str')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    URL = _coconut_type_alias('URL', 'str', _coconut.globals())  #88 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    Decoder = _coconut.TypeAliasType("Decoder", '_coconut.typing.Callable[[HTTP.Response[bytes]], str]')  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    Decoder = _coconut_type_alias('Decoder', '_coconut.typing.Callable[[HTTP.Response[bytes]], str]', _coconut.globals())  #89 (line in Coconut source)



@_coconut_tco  #92 (line in Coconut source)
def defaultDecoder(response: HTTP.Response[bytes]) -> str:  #92 (line in Coconut source)
    """
    defaultDecoder :: StringLike str => Decoder str
    -- as UTF-8 if the response says that it is, and otherwise as Latin-1
    """  #96 (line in Coconut source)
    _coconut_where_kinds_0 = [  #102 (line in Coconut source)
        value.decode("latin-1").lower()  #103 (line in Coconut source)
        for name, value in response.responseHeaders if name == hContentType]  #104 (line in Coconut source)


    if any(("charset=utf-8" in kind for kind in _coconut_where_kinds_0)):  #99 (line in Coconut source)
        return _coconut_tail_call_of(utf8Decoder)(response)  #98 (line in Coconut source)
    return _coconut_tail_call_of(iso88591Decoder)(response)  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultDecoder)  #92 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def utf8Decoder(response: HTTP.Response[bytes]) -> str:  #108 (line in Coconut source)
    """
    utf8Decoder :: StringLike str => Decoder str
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(response.responseBody.decode)("utf-8", "replace")  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8Decoder)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def iso88591Decoder(response: HTTP.Response[bytes]) -> str:  #115 (line in Coconut source)
    """
    iso88591Decoder :: StringLike str => Decoder str
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(response.responseBody.decode)("latin-1")  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso88591Decoder)  #115 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("decoder", 'Decoder'), ("manager", 'Maybe[HTTP.Manager]')])):  #122 (line in Coconut source)
    """
    data Config str = Config {decoder :: Decoder str, manager :: Maybe Manager}
    -- how to get text out of a response, and the manager of the connections
    --  to use, if it isn't the global one
    """  #127 (line in Coconut source)


    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('decoder', 'manager')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        decoder: Decoder  #122 (line in Coconut source)
        manager: Maybe[HTTP.Manager]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoder, manager,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    def __new__(cls, decoder: Decoder=defaultDecoder, manager: Maybe[HTTP.Manager]=Nothing()):  #122 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decoder, manager))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #122 (line in Coconut source)
        _field_defaults = {"decoder": __new__.__defaults__[0], "manager": __new__.__defaults__[1]}  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoder', 'manager'))  #122 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def fetchTagsWithConfig(config: Config, url: URL) -> IO[T.List[Tag[str]]]:  #130 (line in Coconut source)
    """
    fetchTagsWithConfig :: StringLike str => Config str -> URL -> IO [Tag str]
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(config.decoder, (parseTags, 0, False)),  #134 (line in Coconut source)
        (bind)(  #136 (line in Coconut source)
        maybe(getGlobalManager, IO.__pure__, config.manager),  #135 (line in Coconut source)
        (lambda manager: HTTP.httpLbs(HTTP.parseRequest_(url), manager))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetchTagsWithConfig)  #130 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def fetchTags(url: URL) -> IO[T.List[Tag[str]]]:  #141 (line in Coconut source)
    """
    fetchTags :: StringLike str => URL -> IO [Tag str]
    -- the tags of the page at a URL
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(fetchTagsWithConfig)(Config(), url)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetchTags)  #141 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def scrapeURLWithConfig(  #149 (line in Coconut source)
    config: Config,  #150 (line in Coconut source)
    url: URL,  #151 (line in Coconut source)
    scraper: ScraperT[TagSpec, T.Any, _coconut_typevar_A_0]  #152 (line in Coconut source)
    ) -> IO[Maybe[_coconut_typevar_A_0]]:  #153 (line in Coconut source)
    """
    scrapeURLWithConfig :: StringLike str => Config str -> URL -> Scraper str a -> IO (Maybe a)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(scrape, scraper), fetchTagsWithConfig(config, url))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrapeURLWithConfig)  #149 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def scrapeURL(url: URL, scraper: ScraperT[TagSpec, T.Any, _coconut_typevar_A_1]) -> IO[Maybe[_coconut_typevar_A_1]]:  #160 (line in Coconut source)
    """
    scrapeURL :: StringLike str => URL -> Scraper str a -> IO (Maybe a)
    -- gets a page, and what a scraper gets out of it
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(scrapeURLWithConfig)(Config(), url, scraper)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrapeURL)  #160 (line in Coconut source)


__all__ = [  #168 (line in Coconut source)
    "URL",  #169 (line in Coconut source)
    "Decoder",  #170 (line in Coconut source)
    "defaultDecoder",  #171 (line in Coconut source)
    "utf8Decoder",  #172 (line in Coconut source)
    "iso88591Decoder",  #173 (line in Coconut source)
    "Config",  #174 (line in Coconut source)
    "fetchTagsWithConfig",  #175 (line in Coconut source)
    "fetchTags",  #176 (line in Coconut source)
    "scrapeURLWithConfig",  #177 (line in Coconut source)
    "scrapeURL",  #178 (line in Coconut source)
    "TagSpec",  #179 (line in Coconut source)
    "Siblings",  #180 (line in Coconut source)
    "Scraper",  #181 (line in Coconut source)
    "ScraperT",  #182 (line in Coconut source)
    "asScraperT",  #183 (line in Coconut source)
    "attr",  #184 (line in Coconut source)
    "attrs",  #185 (line in Coconut source)
    "chroot",  #186 (line in Coconut source)
    "chroots",  #187 (line in Coconut source)
    "html",  #188 (line in Coconut source)
    "htmls",  #189 (line in Coconut source)
    "innerHTML",  #190 (line in Coconut source)
    "innerHTMLs",  #191 (line in Coconut source)
    "matches",  #192 (line in Coconut source)
    "position",  #193 (line in Coconut source)
    "scrape",  #194 (line in Coconut source)
    "scrapeStringLike",  #195 (line in Coconut source)
    "scrapeStringLikeT",  #196 (line in Coconut source)
    "scrapeT",  #197 (line in Coconut source)
    "text",  #198 (line in Coconut source)
    "texts",  #199 (line in Coconut source)
    "AnyAttribute",  #200 (line in Coconut source)
    "AnyTag",  #201 (line in Coconut source)
    "AttributeName",  #202 (line in Coconut source)
    "AttributePredicate",  #203 (line in Coconut source)
    "Selector",  #204 (line in Coconut source)
    "anySelector",  #205 (line in Coconut source)
    "atDepth",  #206 (line in Coconut source)
    "hasClass",  #207 (line in Coconut source)
    "match",  #208 (line in Coconut source)
    "notP",  #209 (line in Coconut source)
    "tagSelector",  #210 (line in Coconut source)
    "textSelector",  #211 (line in Coconut source)
    "toSelector",  #212 (line in Coconut source)
    "SerialScraper",  #213 (line in Coconut source)
    "SerialScraperT",  #214 (line in Coconut source)
    "inSerial",  #215 (line in Coconut source)
    "seekBack",  #216 (line in Coconut source)
    "seekNext",  #217 (line in Coconut source)
    "stepBack",  #218 (line in Coconut source)
    "stepNext",  #219 (line in Coconut source)
    "untilBack",  #220 (line in Coconut source)
    "untilNext", "_coconut_op_U40_U3d_U3d", "_coconut_op_U40_U3d_U7e"]  #221 (line in Coconut source)
