#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x741c14dc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/HTTP/Types/URI.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Types.URI (from the http-types package): query strings, paths,
and percent-encoding.

    parseQuery(b"?a=1&b&c=x+y") == [(b"a", Just(b"1")), (b"b", nothing), (b"c", Just(b"x y"))]
    renderSimpleQuery(True, [(b"q", b"a&b")]) == b"?q=a%26b"

    encodePathSegments(["foo bar", "baz/bin"]) |> toLazyByteString == b"/foo%20bar/baz%2Fbin"
    decodePath(b"/a%20b/c?d=e") == (["a b", "c"], [(b"d", Just(b"e"))])

A key without a value is different from one with an empty value, which is
what the Maybe is for. In a SimpleQuery, they're the same.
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



import re  #15 (line in Coconut source)

from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #20 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #20 (line in Coconut source)


#: type QueryItem = (ByteString, Maybe ByteString)
if TYPE_CHECKING:  #24 (line in Coconut source)
    QueryItem = _coconut.TypeAliasType("QueryItem", '(_coconut.typing.Tuple[bytes, Maybe[bytes]])')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    QueryItem = _coconut_type_alias('QueryItem', '(_coconut.typing.Tuple[bytes, Maybe[bytes]])', _coconut.globals())  #24 (line in Coconut source)

#: type Query = [QueryItem]
if TYPE_CHECKING:  #26 (line in Coconut source)
    Query = _coconut.TypeAliasType("Query", '_coconut.typing.Sequence[QueryItem]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Query = _coconut_type_alias('Query', '_coconut.typing.Sequence[QueryItem]', _coconut.globals())  #26 (line in Coconut source)

#: type QueryText = [(Text, Maybe Text)]
if TYPE_CHECKING:  #28 (line in Coconut source)
    QueryText = _coconut.TypeAliasType("QueryText", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    QueryText = _coconut_type_alias('QueryText', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]', _coconut.globals())  #28 (line in Coconut source)

#: type SimpleQueryItem = (ByteString, ByteString)
if TYPE_CHECKING:  #30 (line in Coconut source)
    SimpleQueryItem = _coconut.TypeAliasType("SimpleQueryItem", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    SimpleQueryItem = _coconut_type_alias('SimpleQueryItem', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #30 (line in Coconut source)

#: type SimpleQuery = [SimpleQueryItem]
if TYPE_CHECKING:  #32 (line in Coconut source)
    SimpleQuery = _coconut.TypeAliasType("SimpleQuery", '_coconut.typing.Sequence[SimpleQueryItem]')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    SimpleQuery = _coconut_type_alias('SimpleQuery', '_coconut.typing.Sequence[SimpleQueryItem]', _coconut.globals())  #32 (line in Coconut source)



@deriving(Ord)  #35 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('EscapeItem'))  #36 (line in Coconut source)
class _coconut_union_EscapeItem(_coconut.union_base):  #36 (line in Coconut source)
    """
    data EscapeItem = QE ByteString | QN ByteString
    -- part of a value to percent-encode, or to leave as it is
    """  #40 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QE], _coconut.typing.Type[QN]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EscapeItem]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('QE', 'QN')  #36 (line in Coconut source)
class QE(_coconut_union_EscapeItem, _coconut.NamedTuple("QE", [("contents", 'bytes')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('contents',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        contents: bytes  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #41 (line in Coconut source)
class QN(_coconut_union_EscapeItem, _coconut.NamedTuple("QN", [("contents", 'bytes')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('contents',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        contents: bytes  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #42 (line in Coconut source)


#: type PartialEscapeQueryItem = (ByteString, [EscapeItem])
if TYPE_CHECKING:  #36 (line in Coconut source)
    EscapeItem = QE | QN  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_EscapeItem.__union_variants__ = (QE, QN)  #36 (line in Coconut source)
    _coconut_union_EscapeItem.__union__ = _coconut_union_EscapeItem  #36 (line in Coconut source)
    EscapeItem = _coconut_union_EscapeItem  #36 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    PartialEscapeQueryItem = _coconut.TypeAliasType("PartialEscapeQueryItem", '(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[EscapeItem]])')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    PartialEscapeQueryItem = _coconut_type_alias('PartialEscapeQueryItem', '(_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[EscapeItem]])', _coconut.globals())  #46 (line in Coconut source)

#: type PartialEscapeQuery = [PartialEscapeQueryItem]
if TYPE_CHECKING:  #48 (line in Coconut source)
    PartialEscapeQuery = _coconut.TypeAliasType("PartialEscapeQuery", '_coconut.typing.Sequence[PartialEscapeQueryItem]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    PartialEscapeQuery = _coconut_type_alias('PartialEscapeQuery', '_coconut.typing.Sequence[PartialEscapeQueryItem]', _coconut.globals())  #48 (line in Coconut source)



# Percent-encoding:

_ESCAPED_IN_QUERY = re.compile(br"[^A-Za-z0-9\-_.~]")  #53 (line in Coconut source)
_ESCAPED_IN_PATH = re.compile(br"[^A-Za-z0-9\-_.~:@&=+$,]")  #54 (line in Coconut source)
_ESCAPE = re.compile(br"%([0-9A-Fa-f]{2})")  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def urlEncode(in_query: bool, s: bytes) -> bytes:  #58 (line in Coconut source)
    """
    urlEncode :: Bool -> ByteString -> ByteString
    -- in part of a query string (True), or of a path (False), where some more
    --  characters don't have to be encoded
    """  #63 (line in Coconut source)
    _coconut_where_regex_0 = _ESCAPED_IN_QUERY if in_query else _ESCAPED_IN_PATH  #65 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_regex_0.sub)(lambda found: b"%%%02X" % ord(found.group()), s)  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncode)  #58 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def urlEncodeBuilder(in_query: bool, s: bytes) -> Builder:  #68 (line in Coconut source)
    """
    urlEncodeBuilder :: Bool -> ByteString -> Builder
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(urlEncode(in_query, s))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeBuilder)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def urlDecode(replace_plus: bool, s: bytes) -> bytes:  #75 (line in Coconut source)
    """
    urlDecode :: Bool -> ByteString -> ByteString
    -- given whether a + is a space (as in a query string); a % that isn't
    --  before two hex digits is left as it is
    """  #80 (line in Coconut source)
    _coconut_where_spaced_0 = s.replace(b"+", b" ") if replace_plus else s  #82 (line in Coconut source)


    # Queries:


    return _coconut_tail_call_of(_ESCAPE.sub)(lambda found: bytes([int(found.group(1), 16),]), _coconut_where_spaced_0)  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecode)  #75 (line in Coconut source)


def _render(qmark: bool, items: _coconut.typing.Iterable[bytes]) -> bytes:  #88 (line in Coconut source)
    _coconut_where_rendered_0 = b"&".join(items)  #90 (line in Coconut source)


    return b"?" + _coconut_where_rendered_0 if qmark and _coconut_where_rendered_0 else _coconut_where_rendered_0  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #88 (line in Coconut source)


def _render_item(key: bytes, value: Maybe[bytes]) -> bytes:  #93 (line in Coconut source)
    return urlEncode(True, key) + maybe(b"", lambda value: b"=" + urlEncode(True, value), value)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_item)  #93 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def renderQuery(qmark: bool, query: Query) -> bytes:  #97 (line in Coconut source)
    """
    renderQuery :: Bool -> Query -> ByteString
    -- given whether to put a ? before it, if it isn't empty
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_render)(qmark, starmap(_render_item, query))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQuery)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def renderQueryBuilder(qmark: bool, query: Query) -> Builder:  #105 (line in Coconut source)
    """
    renderQueryBuilder :: Bool -> Query -> Builder
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(renderQuery(qmark, query))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryBuilder)  #105 (line in Coconut source)


def simpleQueryToQuery(query: SimpleQuery) -> Query:  #112 (line in Coconut source)
    """
    simpleQueryToQuery :: SimpleQuery -> Query
    """  #115 (line in Coconut source)
    return [(key, Just(value)) for key, value in query]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleQueryToQuery)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def renderSimpleQuery(qmark: bool, query: SimpleQuery) -> bytes:  #119 (line in Coconut source)
    """
    renderSimpleQuery :: Bool -> SimpleQuery -> ByteString
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(renderQuery)(qmark, simpleQueryToQuery(query))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSimpleQuery)  #119 (line in Coconut source)


def queryTextToQuery(query: QueryText) -> Query:  #126 (line in Coconut source)
    """
    queryTextToQuery :: QueryText -> Query
    """  #129 (line in Coconut source)
    return [(key.encode(), fmap(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), value)) for key, value in query]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryTextToQuery)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _lenient(s: bytes) -> str:  #133 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lenient)  #133 (line in Coconut source)


def queryToQueryText(query: Query) -> QueryText:  #136 (line in Coconut source)
    """
    queryToQueryText :: Query -> QueryText
    """  #139 (line in Coconut source)
    return [(_lenient(key), fmap(_lenient, value)) for key, value in query]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryToQueryText)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def renderQueryText(qmark: bool, query: QueryText) -> Builder:  #143 (line in Coconut source)
    """
    renderQueryText :: Bool -> QueryText -> Builder
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(renderQueryBuilder)(qmark, queryTextToQuery(query))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryText)  #143 (line in Coconut source)


def _parse_item(replace_plus: bool, item: bytes) -> QueryItem:  #150 (line in Coconut source)
    _coconut_where_key_0, _coconut_where_equals_0, _coconut_where_value_0 = item.partition(b"=")  #155 (line in Coconut source)


    return (  #151 (line in Coconut source)
        urlDecode(replace_plus, _coconut_where_key_0),  #152 (line in Coconut source)
        Just(urlDecode(replace_plus, _coconut_where_value_0)) if _coconut_where_equals_0 else nothing)  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_item)  #150 (line in Coconut source)


def parseQueryReplacePlus(replace_plus: bool, s: bytes) -> Query:  #158 (line in Coconut source)
    """
    parseQueryReplacePlus :: Bool -> ByteString -> Query
    -- given whether each + is a space
    """  #162 (line in Coconut source)
    _coconut_where_items_0 = (s[1:] if s.startswith(b"?") else s).replace(b";", b"&").split(b"&")  #167 (line in Coconut source)


    #: parseQuery :: ByteString -> Query
    return [  #163 (line in Coconut source)
        _parse_item(replace_plus, item)  #164 (line in Coconut source)
        for item in (_coconut_where_items_0[:-1] if _coconut_where_items_0[-1] == b"" else _coconut_where_items_0)]  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryReplacePlus)  #158 (line in Coconut source)


parseQuery: _coconut.typing.Callable[[bytes], Query] = _coconut_partial(parseQueryReplacePlus, True)  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def parseQueryText(s: bytes) -> QueryText:  #174 (line in Coconut source)
    """
    parseQueryText :: ByteString -> QueryText
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of((queryToQueryText))(  #178 (line in Coconut source)
        (parseQuery)(s))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryText)  #174 (line in Coconut source)


def parseSimpleQuery(s: bytes) -> SimpleQuery:  #185 (line in Coconut source)
    """
    parseSimpleQuery :: ByteString -> SimpleQuery
    -- a key with no value gets an empty one
    """  #189 (line in Coconut source)
    return [(key, maybe(b"", ident, value)) for key, value in parseQuery(s)]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSimpleQuery)  #185 (line in Coconut source)


def _render_partial_item(key: bytes, values: _coconut.typing.Sequence[EscapeItem]) -> bytes:  #193 (line in Coconut source)
    return urlEncode(True, key) + (  #194 (line in Coconut source)
        b"=" + b"".join(map(_render_escape_item, values)) if values else b"")  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_partial_item)  #193 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _render_escape_item(item: EscapeItem) -> bytes:  #199 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #199 (line in Coconut source)
            if _coconut.isinstance(item, QE) or _coconut.isinstance(item, QN):  #199 (line in Coconut source)
                pass  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(item)  #199 (line in Coconut source)
        if _coconut.isinstance(item, QE):  #201 (line in Coconut source)
            _coconut_case_contents_0 = item.contents  #201 (line in Coconut source)
            return urlEncode(True, _coconut_case_contents_0)  #201 (line in Coconut source)
        if _coconut.isinstance(item, QN):  #202 (line in Coconut source)
            _coconut_case_contents_1 = item.contents  #202 (line in Coconut source)
            return _coconut_case_contents_1  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'EscapeItem', "return": 'bytes'})  #199 (line in Coconut source)
    def _render_escape_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, QE):  #201 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, QE, 'QE', 1)  #201 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_1[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #201 (line in Coconut source)

                return _coconut_tail_call_of(urlEncode)(True, contents)  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, QN):  #202 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, QN, 'QN', 1)  #202 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_3[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #202 (line in Coconut source)

                return contents  #202 (line in Coconut source)



        if _coconut_match_check_0 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_escape_item', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




@_coconut_tco  #205 (line in Coconut source)
def renderQueryPartialEscape(qmark: bool, query: PartialEscapeQuery) -> bytes:  #205 (line in Coconut source)
    """
    renderQueryPartialEscape :: Bool -> PartialEscapeQuery -> ByteString
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_render)(qmark, starmap(_render_partial_item, query))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryPartialEscape)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def renderQueryBuilderPartialEscape(qmark: bool, query: PartialEscapeQuery) -> Builder:  #212 (line in Coconut source)
    """
    renderQueryBuilderPartialEscape :: Bool -> PartialEscapeQuery -> Builder
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(renderQueryPartialEscape(qmark, query))  #216 (line in Coconut source)


# Paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderQueryBuilderPartialEscape)  #212 (line in Coconut source)


def _encode_segments(segments: _coconut.typing.Iterable[str]) -> _coconut.typing.Iterable[bytes]:  #222 (line in Coconut source)
    return map(  #222 (line in Coconut source)
        _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), (_coconut_partial(urlEncode, False), 0, False)), segments)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_segments)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def encodePathSegments(segments: _coconut.typing.Iterable[str]) -> Builder:  #227 (line in Coconut source)
    """
    encodePathSegments :: [Text] -> Builder
    -- with a / before each
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(  #232 (line in Coconut source)
        (b"".join)(  #236 (line in Coconut source)
        (map)((_coconut_left_section(_coconut.operator.add, b"/")),  #235 (line in Coconut source)
        (_encode_segments)(segments))))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePathSegments)  #227 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def encodePathSegmentsRelative(segments: _coconut.typing.Iterable[str]) -> Builder:  #241 (line in Coconut source)
    """
    encodePathSegmentsRelative :: [Text] -> Builder
    -- with a / between each two
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(  #246 (line in Coconut source)
        (b"/".join)(  #249 (line in Coconut source)
        (_encode_segments)(segments)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePathSegmentsRelative)  #241 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    def decodePathSegments(path: bytes) -> _coconut.typing.Sequence[str]:  #254 (line in Coconut source)
        """
    decodePathSegments :: ByteString -> [Text]
    -- each decoded, so a segment can have a / in it
    """  #254 (line in Coconut source)

        _coconut_case_item_0 = path  #260 (line in Coconut source)
        if _coconut.bool():  #260 (line in Coconut source)
            return []  #260 (line in Coconut source)
        return [  #261 (line in Coconut source)
            (_lenient)((urlDecode)(False, segment))  #262 (line in Coconut source)
            for segment in (path[1:] if path.startswith(b"/") else path).split(b"/")]  #263 (line in Coconut source)


else:  #254 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'bytes', "return": '_coconut.typing.Sequence[str]'})  #254 (line in Coconut source)
    def decodePathSegments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """
    decodePathSegments :: ByteString -> [Text]
    -- each decoded, so a segment can have a / in it
    """  #254 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        if not _coconut_match_check_1:  #260 (line in Coconut source)
            if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                _coconut_match_check_1 = False  #260 (line in Coconut source)
                if not _coconut_match_check_1:  #260 (line in Coconut source)
                    if _coconut_match_temp_4 == b"":  #260 (line in Coconut source)
                        _coconut_match_check_1 = True  #260 (line in Coconut source)

                if not _coconut_match_check_1:  #260 (line in Coconut source)
                    if _coconut_match_temp_4 == b"/":  #260 (line in Coconut source)
                        _coconut_match_check_1 = True  #260 (line in Coconut source)

            if _coconut_match_check_1:  #260 (line in Coconut source)

                return []  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #261 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #261 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_5  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                path = _coconut_match_set_name_path  #261 (line in Coconut source)

                return [(_lenient)((urlDecode)(False, segment))  #262 (line in Coconut source)
                    for segment in (path[1:] if path.startswith(b"/") else path).split(b"/")]  #263 (line in Coconut source)



        if _coconut_match_check_1 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decodePathSegments', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




@_coconut_tco  #267 (line in Coconut source)
def encodePath(segments: _coconut.typing.Iterable[str], query: Query) -> Builder:  #267 (line in Coconut source)
    """
    encodePath :: [Text] -> Query -> Builder
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(encodePathSegments(segments), renderQueryBuilder(True, query))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePath)  #267 (line in Coconut source)


def decodePath(path: bytes) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], Query]):  #274 (line in Coconut source)
    """
    decodePath :: ByteString -> ([Text], Query)
    """  #277 (line in Coconut source)
    _coconut_where_segments_0, _coconut_where__question_0, _coconut_where_query_0 = path.partition(b"?")  #279 (line in Coconut source)


    return (decodePathSegments(_coconut_where_segments_0), parseQuery(_coconut_where_query_0))  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePath)  #274 (line in Coconut source)


_ORIGIN = re.compile(br"https?://[^/]*")  #282 (line in Coconut source)


def extractPath(url: bytes) -> bytes:  #285 (line in Coconut source)
    """
    extractPath :: ByteString -> ByteString
    -- without the http://host at the start, if there is one
    """  #289 (line in Coconut source)
    return _ORIGIN.sub(b"", url, count=1) or b"/" if _ORIGIN.match(url) else url or b"/"  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractPath)  #285 (line in Coconut source)


__all__ = [  #293 (line in Coconut source)
    "QueryItem",  #294 (line in Coconut source)
    "Query",  #295 (line in Coconut source)
    "QueryText",  #296 (line in Coconut source)
    "SimpleQueryItem",  #297 (line in Coconut source)
    "SimpleQuery",  #298 (line in Coconut source)
    "QE",  #299 (line in Coconut source)
    "QN",  #300 (line in Coconut source)
    "PartialEscapeQueryItem",  #301 (line in Coconut source)
    "PartialEscapeQuery",  #302 (line in Coconut source)
    "EscapeItem",  #303 (line in Coconut source)
    "urlEncode",  #304 (line in Coconut source)
    "urlEncodeBuilder",  #305 (line in Coconut source)
    "urlDecode",  #306 (line in Coconut source)
    "renderQuery",  #307 (line in Coconut source)
    "renderQueryBuilder",  #308 (line in Coconut source)
    "simpleQueryToQuery",  #309 (line in Coconut source)
    "renderSimpleQuery",  #310 (line in Coconut source)
    "queryTextToQuery",  #311 (line in Coconut source)
    "queryToQueryText",  #312 (line in Coconut source)
    "renderQueryText",  #313 (line in Coconut source)
    "parseQueryReplacePlus",  #314 (line in Coconut source)
    "parseQuery",  #315 (line in Coconut source)
    "parseQueryText",  #316 (line in Coconut source)
    "parseSimpleQuery",  #317 (line in Coconut source)
    "renderQueryPartialEscape",  #318 (line in Coconut source)
    "renderQueryBuilderPartialEscape",  #319 (line in Coconut source)
    "encodePathSegments",  #320 (line in Coconut source)
    "encodePathSegmentsRelative",  #321 (line in Coconut source)
    "decodePathSegments",  #322 (line in Coconut source)
    "encodePath",  #323 (line in Coconut source)
    "decodePath",  #324 (line in Coconut source)
    "extractPath"]  #325 (line in Coconut source)
