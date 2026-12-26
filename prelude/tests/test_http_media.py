#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92bdc8c0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_http_media.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.HTTP.Media: its own test suite's properties, and the examples of RFC 9110."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import fmap  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import maybe  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude.Data.String import fromString  #6 (line in Coconut source)
from prelude.Network.HTTP.Media import Charset  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import Quality  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import addParameter  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import charset  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import encoding  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import getParameter  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import hasParameter  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import language  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import mapAccept  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import mapAcceptLanguage  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import mapContentMedia  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import matchAccept  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import matchContent  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import matches  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import mediaType  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import minQuality  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import maxQuality  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import matchQuality  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import mkMediaType  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import moreSpecificThan  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import parseAccept  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import parseQuality  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import quality  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import _quality_of  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import renderHeader  #7 (line in Coconut source)
from prelude.Network.HTTP.Media import toParts  #7 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #36 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #36 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #36 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #36 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #36 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #36 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #36 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #36 (line in Coconut source)
from prelude.base.do_notation import do  #46 (line in Coconut source)
from prelude.tests.helpers import raised  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def m(s: str) -> MediaType:  #50 (line in Coconut source)
    return _coconut_tail_call_of(mediaType)(s)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(m)  #50 (line in Coconut source)


def test_media_types():  #53 (line in Coconut source)
    html = mkMediaType("text", "html")  #54 (line in Coconut source)
    utf8 = addParameter(html, "charset", "utf-8")  #55 (line in Coconut source)
    assert utf8 == m("text/html; charset=utf-8") == m("Text/HTML;Charset=UTF-8")  #56 (line in Coconut source)
    assert utf8 == fromString("text/html;charset=utf-8", MediaType) != html  #57 (line in Coconut source)
    assert (renderHeader(utf8), str(utf8)) == (  #58 (line in Coconut source)
        b"text/html;charset=utf-8", "text/html;charset=utf-8")  #59 (line in Coconut source)
    assert ((hasParameter)(utf8, "charset"), (hasParameter)(utf8, "x")) == (True, False)  #61 (line in Coconut source)
    assert fmap(((lambda _coconut_obj: _coconut_obj.original) if TYPE_CHECKING else _coconut.operator.attrgetter("original")), (getParameter)(utf8, "Charset")) == Just(b"utf-8")  #62 (line in Coconut source)
    assert (getParameter)(utf8, "x") == nothing  #63 (line in Coconut source)
    bad = ["", "text", "text/", "/html", "*/html", "text/html;x"]  #64 (line in Coconut source)
    assert [parseAccept(MediaType, s.encode()) for s in bad] == [nothing,] * len(bad)  #65 (line in Coconut source)
    assert [type(raised(lambda: m(s))) for s in bad] == [ValueError,] * len(bad)  #66 (line in Coconut source)
    assert type(raised(lambda: mkMediaType("te xt", "html"))) is ValueError  #67 (line in Coconut source)



def test_matching():  #70 (line in Coconut source)
    html, utf8, anyText, anything = (  #71 (line in Coconut source)
        m("text/html"), m("text/html;charset=utf-8"), m("text/*"), m("*/*"))  #72 (line in Coconut source)
    order = [utf8, html, anyText, anything]  #74 (line in Coconut source)
    assert [[(matches)(x, y) for y in order] for x in order[:2]] == [  #75 (line in Coconut source)
        [True,] * 4, [False, True, True, True]]  #76 (line in Coconut source)
    assert [[(moreSpecificThan)(x, y) for y in order] for x in order] == [  #78 (line in Coconut source)
        [False, True, True, True],  #79 (line in Coconut source)
        [False, False, True, True],  #80 (line in Coconut source)
        [False, False, True, True],  #81 (line in Coconut source)
        [False, False, False, True]]  #82 (line in Coconut source)



def test_accept():  #86 (line in Coconut source)
    kinds = [m(s) for s in ["text/html", "application/json", "image/png"]]  #87 (line in Coconut source)
    accept = _coconut_partial(matchAccept, kinds)  #88 (line in Coconut source)
    assert accept("text/*;q=0.5, application/json") == Just(kinds[1])  #89 (line in Coconut source)
    assert accept("*/*") == accept("image/png, text/html") == Just(kinds[0])  #90 (line in Coconut source)
    assert accept("text/*, text/html;q=0.1, image/png;q=0.2") == Just(kinds[2])  #91 (line in Coconut source)
    assert accept("*/*, text/html;q=0, application/json;q=0") == Just(kinds[2])  #92 (line in Coconut source)
    assert (  #93 (line in Coconut source)
        accept("text/plain")  #94 (line in Coconut source)
        == accept("nonsense")  #95 (line in Coconut source)
        == accept("text/html;q=2")  #96 (line in Coconut source)
        == matchAccept([], "*/*")  #97 (line in Coconut source)
        == nothing)  #98 (line in Coconut source)
    # (parameters after the quality are the header's own)
    assert accept("text/html;level=1;q=0.4;ext=2, image/*;q=0.3") == Just(kinds[2])  #101 (line in Coconut source)
    assert accept("text/html;q=0.4;ext=2, image/*;q=0.3") == Just(kinds[0])  #102 (line in Coconut source)
    assert mapAccept([(kinds[0], 1), (kinds[1], 2)], "application/*") == Just(2)  #103 (line in Coconut source)
    # what a browser sends, and an empty item
    browser = "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8,"  #105 (line in Coconut source)
    assert accept(browser) == Just(kinds[0])  #106 (line in Coconut source)
    assert matchAccept(kinds[1:], browser) == Just(kinds[1])  #107 (line in Coconut source)



def test_rfc_9110_example():  #110 (line in Coconut source)
    accepted = "text/*;q=0.3, text/plain;q=0.7, text/plain;format=flowed, text/plain;format=fixed;q=0.4, */*;q=0.5"  #111 (line in Coconut source)
    cases = [  #112 (line in Coconut source)
        ("text/plain;format=flowed", 1000),  #113 (line in Coconut source)
        ("text/plain", 700),  #114 (line in Coconut source)
        ("text/html", 300),  #115 (line in Coconut source)
        ("image/jpeg", 500),  #116 (line in Coconut source)
        ("text/plain;format=fixed", 400), ("text/html;level=3", 300)]  #117 (line in Coconut source)
    qualities = maybe([], list, parseQuality(MediaType, accepted))  #119 (line in Coconut source)
    said = [_quality_of(m(s), qualities) for s, _ in cases]  #120 (line in Coconut source)
    assert [q.qualityValue for q in said if q is not None] == [q for _, q in cases]  #121 (line in Coconut source)



def test_the_others():  #124 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        matchAccept([encoding("gzip"), encoding("identity")], "br, gzip;q=0.8, *;q=0.1")  #126 (line in Coconut source)
        == Just(encoding("gzip")))  #127 (line in Coconut source)
    assert matchAccept([encoding("identity"),], "") == Just(encoding("identity"))  #129 (line in Coconut source)
    assert matchAccept([charset("utf-8"), charset("latin1")], "Latin1, *;q=0.5") == Just(  #130 (line in Coconut source)
        charset("latin1"))  #131 (line in Coconut source)
    assert parseAccept(Charset, b"a b") == nothing  #133 (line in Coconut source)
    assert mapAcceptLanguage([(language("en-GB"), "colour"), (language("en-US"), "color")], "en-US, en;q=0.5") == Just(  #134 (line in Coconut source)
        "color")  #135 (line in Coconut source)
    assert (  #137 (line in Coconut source)
        mapAcceptLanguage(  #138 (line in Coconut source)
            [(language("en-GB"), "colour"), (language("fr"), "couleur")], "en")  #139 (line in Coconut source)
        == Just("colour"))  #141 (line in Coconut source)
    assert ([str(part) for part in toParts(language("*"))], str(language("*")), str(language("en-gb"))) == (  #143 (line in Coconut source)
        [], "*", "en-gb")  #144 (line in Coconut source)
    assert type(raised(lambda: language("en_GB"))) is ValueError  #146 (line in Coconut source)
    assert matchAccept([b"a", b"b"], b"B, a;q=0.5") == Just(b"b")  #147 (line in Coconut source)



def test_content():  #150 (line in Coconut source)
    parsers = [(m("application/json"), "json"), (m("text/*"), "text")]  #151 (line in Coconut source)
    assert mapContentMedia(parsers, "application/json; charset=utf-8") == Just("json")  #152 (line in Coconut source)
    assert mapContentMedia(parsers, "text/csv") == Just("text")  #153 (line in Coconut source)
    assert (  #154 (line in Coconut source)
        mapContentMedia(parsers, "image/png") == mapContentMedia(parsers, "?") == nothing)  #155 (line in Coconut source)
    assert matchContent([], "text/csv") == nothing  #157 (line in Coconut source)



def test_qualities():  #160 (line in Coconut source)
    texts = ["1", "0", "0.5", "0.05", "0.123", "1.000"]  #161 (line in Coconut source)
    assert [str(quality(m("a/b"), q)) for q in texts] == [  #162 (line in Coconut source)
        f"a/b;q={q}" for q in ["1", "0", "0.5", "0.05", "0.123", "1"]]  #163 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        [type(raised(lambda: quality(1, q))) for q in ["1.1", "2", "0.1234", "x", ""]]  #166 (line in Coconut source)
        == [ValueError,] * 5)  #167 (line in Coconut source)


# The package's own properties:



@do  #174 (line in Coconut source)
async def types() -> Gen[MediaType]:  #175 (line in Coconut source)
    parts = elements(["a", "b", "c"])  #176 (line in Coconut source)
    main = await parts  #177 (line in Coconut source)
    sub = await parts  #178 (line in Coconut source)
    params = await elements(["", ";x=1", ";x=2;y=1"])  #179 (line in Coconut source)
    return pure(mediaType(f"{main}/{sub}{params}"))  #180 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(types)  #174 (line in Coconut source)


def test_properties():  #183 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def holds(prop: T.Any) -> bool:  #184 (line in Coconut source)
        return _coconut_tail_call_of(isSuccess)(  #184 (line in Coconut source)
            unIO(quickCheckWithResult(stdArgs._replace(chatty=False), prop)))  #185 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #184 (line in Coconut source)


    def best_first(qs: _coconut.typing.Sequence[int], server: _coconut.typing.Sequence[MediaType]) -> bool:  #188 (line in Coconut source)
        # (parameters that aren't mentioned match too, so only types without any are used)
        _coconut_where_wanted_0 = {  #193 (line in Coconut source)
            mkMediaType(x.mainType.original, x.subType.original): q  #194 (line in Coconut source)
            for x, q in zip(server, qs)}  #195 (line in Coconut source)
        _coconut_where_best_0 = next((x for x in server if _coconut_where_wanted_0.get(x) == max(_coconut_where_wanted_0.values())))  #197 (line in Coconut source)

        return matchQuality(server, [Quality(x, q) for x, q in _coconut_where_wanted_0.items()]) == Just(_coconut_where_best_0)  #189 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(best_first, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "MediaType": lambda: MediaType, "bool": lambda: bool})  #188 (line in Coconut source)


    bare = fmap(lambda x: mkMediaType(x.mainType.original, x.subType.original), types())  #199 (line in Coconut source)
    assert holds(  #200 (line in Coconut source)
        forAll(types(), lambda x: parseAccept(MediaType, renderHeader(x)) == Just(x)))  #201 (line in Coconut source)
    assert holds(  #203 (line in Coconut source)
        forAll(  #204 (line in Coconut source)
            types(), lambda x: matchQuality([x,], [minQuality(x), maxQuality(x)]) == nothing))  #205 (line in Coconut source)
    assert holds(forAll(types(), lambda x: matchAccept([x,], "*/*, */*") == Just(x)))  #208 (line in Coconut source)
    assert holds(  #209 (line in Coconut source)
        forAll(  #210 (line in Coconut source)
            vectorOf(5, choose((1, 1000))),  #211 (line in Coconut source)
            lambda qs: forAll(vectorOf(5, bare), _coconut_partial(best_first, qs))))  #212 (line in Coconut source)
