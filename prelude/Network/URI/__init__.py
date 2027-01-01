#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2f13fa9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/URI/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.URI (the network-uri package): parsing, showing, and combining URIs.

    Just(uri) = parseURI("http://me:secret@example.org:8080/a/b?q=1#top")
    uri.uriPath                                 # "/a/b"
    uri.uriAuthority                            # Just(URIAuth("me:secret@", "example.org", ":8080"))
    show(uri)                                   # with ...@ for the password
    show(relativeTo(parseURIReference("../c").x, uri))   # .../c

A URI keeps the characters between its parts with them: the scheme's :, the
authority's @ and :, the query's ?, and the fragment's #. It's always escaped:
escape what goes into one, with escapeURIString(isUnescapedInURIComponent, s),
and take the escapes out only once it's in pieces, with unEscapeString.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import re  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)


class URIAuth(_coconut.NamedTuple("URIAuth", [("uriUserInfo", 'str'), ("uriRegName", 'str'), ("uriPort", 'str')])):  #23 (line in Coconut source)
    """
    data URIAuth = URIAuth {uriUserInfo :: String, uriRegName :: String, uriPort :: String}
    -- such as URIAuth("anonymous@", "www.haskell.org", ":42")
    """  #27 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('uriUserInfo', 'uriRegName', 'uriPort')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        uriUserInfo: str  #23 (line in Coconut source)
        uriRegName: str  #23 (line in Coconut source)
        uriPort: str  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uriUserInfo, uriRegName, uriPort,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    def __new__(cls, uriUserInfo: str="", uriRegName: str="", uriPort: str=""):  #23 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (uriUserInfo, uriRegName, uriPort))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #23 (line in Coconut source)
        _field_defaults = {"uriUserInfo": __new__.__defaults__[0], "uriRegName": __new__.__defaults__[1], "uriPort": __new__.__defaults__[2]}  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uriUserInfo', 'uriRegName', 'uriPort'))  #23 (line in Coconut source)

class URI(_coconut.NamedTuple("URI", [("uriScheme", 'str'), ("uriAuthority", 'Maybe[URIAuth]'), ("uriPath", 'str'), ("uriQuery", 'str'), ("uriFragment", 'str')])):  #30 (line in Coconut source)
    """
    data URI = URI
        {uriScheme :: String, uriAuthority :: Maybe URIAuth, uriPath :: String,
         uriQuery :: String, uriFragment :: String}
    -- such as URI("https:", Just(URIAuth("", "a.org", "")), "/b", "?c", "#d")
    """  #42 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('uriScheme', 'uriAuthority', 'uriPath', 'uriQuery', 'uriFragment')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        uriScheme: str  #30 (line in Coconut source)
        uriAuthority: Maybe[URIAuth]  #30 (line in Coconut source)
        uriPath: str  #30 (line in Coconut source)
        uriQuery: str  #30 (line in Coconut source)
        uriFragment: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uriScheme, uriAuthority, uriPath, uriQuery, uriFragment,) = _coconut.data_field_getters(5)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        uriScheme: str="",  #31 (line in Coconut source)
        uriAuthority: Maybe[URIAuth]=nothing,  #32 (line in Coconut source)
        uriPath: str="",  #33 (line in Coconut source)
        uriQuery: str="",  #34 (line in Coconut source)
        uriFragment: str=""):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (uriScheme, uriAuthority, uriPath, uriQuery, uriFragment))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #30 (line in Coconut source)
        _field_defaults = {"uriScheme": __new__.__defaults__[0], "uriAuthority": __new__.__defaults__[1], "uriPath": __new__.__defaults__[2], "uriQuery": __new__.__defaults__[3], "uriFragment": __new__.__defaults__[4]}  #30 (line in Coconut source)

    @_coconut_tco  #43 (line in Coconut source)
    def __show__(self) -> str:  #43 (line in Coconut source)
        return _coconut_tail_call_of(uriToString(_without_password, self))("")  #43 (line in Coconut source)


    #: nullURI :: URI

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uriScheme', 'uriAuthority', 'uriPath', 'uriQuery', 'uriFragment'))  #43 (line in Coconut source)

nullURI: URI = URI()  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
#: nullURIAuth :: URIAuth
nullURIAuth: URIAuth = URIAuth()  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


def _without_password(info: str) -> str:  #52 (line in Coconut source)
    _coconut_where_user_0 = info.split(":")[0]  #54 (line in Coconut source)
    _coconut_where_password_0 = info[len(_coconut_where_user_0):]  #55 (line in Coconut source)


    return info if _coconut_where_password_0 in ("", "@", ":@") else _coconut_where_user_0 + ":...@"  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_password)  #52 (line in Coconut source)


def _replaced(uri: URI, **changes: T.Any) -> URI:  #58 (line in Coconut source)
    return T.cast(T.Any, uri)._replace(**changes)  #58 (line in Coconut source)


# Parsing. The generic syntax (RFC 3986, appendix B) splits any string into
#  its parts, and each part then has its own rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #58 (line in Coconut source)


_escape = "%[0-9A-Fa-f]{2}"  #65 (line in Coconut source)
_subdelims = "!$&'()*+,;="  #66 (line in Coconut source)
_name = f"(?:[A-Za-z0-9._~{_subdelims}-]|{_escape})"  #67 (line in Coconut source)
_segment_chars = f"(?:[A-Za-z0-9._~{_subdelims}:@-]|{_escape})"  #68 (line in Coconut source)

_split = re.compile(  #70 (line in Coconut source)
    r"(?:([A-Za-z][A-Za-z0-9+.-]*:))?(//[^/?#]*)?([^?#]*)(\?[^#]*)?(#[\s\S]*)?")  #71 (line in Coconut source)
_path = re.compile(f"(?:{_segment_chars}|/)*")  #73 (line in Coconut source)
_query = re.compile(f"(?:{_segment_chars}|[/?])*")  #74 (line in Coconut source)
_authority = re.compile(fr"((?:{_name}|:)*@)?(\[.*\]|{_name}{{0,255}})(:[0-9]*)?")  #75 (line in Coconut source)
_future_ip = re.compile(fr"v[0-9A-Fa-f]\.[A-Za-z0-9._~{_subdelims}-]+")  #76 (line in Coconut source)
_ipv4 = re.compile(r"[0-9]{1,3}(\.[0-9]{1,3}){3}")  #77 (line in Coconut source)
_ipv6_piece = re.compile("[0-9A-Fa-f]{1,4}")  #78 (line in Coconut source)
_zone = re.compile(f"%25(?:[A-Za-z0-9._~-]|{_escape})+")  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def parseURIReference(s: str) -> Maybe[URI]:  #82 (line in Coconut source)
    """
    parseURIReference :: String -> Maybe URI
    -- a URI, or a relative reference to one, such as ../b?c
    """  #86 (line in Coconut source)
    m = _split.fullmatch(s)  #87 (line in Coconut source)
    if m is None:  #88 (line in Coconut source)
        return nothing  #89 (line in Coconut source)
    scheme_, auth, path_, query_, fragment_ = m.groups(default="")  #90 (line in Coconut source)
    if not (  #91 (line in Coconut source)
        _path.fullmatch(path_)  #92 (line in Coconut source)
        and _query.fullmatch(query_[1:])  #93 (line in Coconut source)
        and _query.fullmatch(fragment_[1:])):  #94 (line in Coconut source)
        return nothing  #96 (line in Coconut source)
    # (a : in the first segment would be the end of a scheme, and // the start of an authority)
    if not auth and (  #98 (line in Coconut source)
        path_.startswith("//") or not scheme_ and ":" in path_.split("/")[0]):  #99 (line in Coconut source)
        return nothing  #101 (line in Coconut source)
    build = lambda auth_: URI(scheme_, auth_, path_, query_, fragment_)  #102 (line in Coconut source)
    if auth:  #104 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_forward_compose(Just, build), _parse_authority(auth[2:]))  #104 (line in Coconut source)
    return _coconut_tail_call_of(Just)(build(nothing))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURIReference)  #82 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _parse_authority(s: str) -> Maybe[URIAuth]:  #108 (line in Coconut source)
    m = _authority.fullmatch(s)  #109 (line in Coconut source)
    if m is None:  #110 (line in Coconut source)
        return nothing  #111 (line in Coconut source)
    info, name, port_ = m.groups(default="")  #112 (line in Coconut source)
    if not name.startswith("[") or _is_ip_literal(name[1:-1]):  #115 (line in Coconut source)
        return _coconut_tail_call_of(Just)(URIAuth(info, name, port_))  #114 (line in Coconut source)
    return nothing  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_authority)  #108 (line in Coconut source)


def _is_ip_literal(s: str) -> bool:  #120 (line in Coconut source)
    """Whether s can be in the brackets of an address."""  #121 (line in Coconut source)
    _coconut_where_address_0 = s.split("%")[0]  #127 (line in Coconut source)
    _coconut_where_zone_0 = s[len(_coconut_where_address_0):]  #128 (line in Coconut source)


    return (  #122 (line in Coconut source)
        _future_ip.fullmatch(s) is not None  #123 (line in Coconut source)
        or isIPv6address(_coconut_where_address_0) and  #124 (line in Coconut source)
        (not _coconut_where_zone_0 or _zone.fullmatch(_coconut_where_zone_0) is not None))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ip_literal)  #120 (line in Coconut source)


def _having(test: _coconut.typing.Callable[[URI], bool], parsed: Maybe[URI]) -> Maybe[URI]:  #131 (line in Coconut source)
    _coconut_case_match_to_0 = parsed  #132 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut.unmatched  #133 (line in Coconut source)
        uri = _coconut.unmatched  #133 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #133 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #133 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_0[0]  #133 (line in Coconut source)
            _coconut_case_match_check_0 = True  #133 (line in Coconut source)
    if _coconut_case_match_check_0:  #133 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #133 (line in Coconut source)
    if _coconut_case_match_check_0 and not (test(uri)):  #133 (line in Coconut source)
        _coconut_case_match_check_0 = False  #133 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            assert _coconut.isinstance(parsed, Just)  #133 (line in Coconut source)
            assert test(uri)  #133 (line in Coconut source)
        return parsed  #133 (line in Coconut source)
    return nothing  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_having)  #131 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def parseURI(s: str) -> Maybe[URI]:  #137 (line in Coconut source)
    """
    parseURI :: String -> Maybe URI
    -- an absolute URI, which can have a fragment
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_having)(uriIsAbsolute, parseURIReference(s))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURI)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def parseRelativeReference(s: str) -> Maybe[URI]:  #145 (line in Coconut source)
    """
    parseRelativeReference :: String -> Maybe URI
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_having)(uriIsRelative, parseURIReference(s))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelativeReference)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def parseAbsoluteURI(s: str) -> Maybe[URI]:  #152 (line in Coconut source)
    """
    parseAbsoluteURI :: String -> Maybe URI
    -- one with no fragment, not even an empty one
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_having)(lambda uri: not uri.uriFragment, parseURI(s))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsoluteURI)  #152 (line in Coconut source)


def _is_just(m: Maybe[T.Any]) -> bool:  #160 (line in Coconut source)
    return m != nothing  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_just)  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def isURI(s: str) -> bool:  #163 (line in Coconut source)
    """
    isURI :: String -> Bool
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseURI(s))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isURI)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def isURIReference(s: str) -> bool:  #170 (line in Coconut source)
    """
    isURIReference :: String -> Bool
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseURIReference(s))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isURIReference)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def isRelativeReference(s: str) -> bool:  #177 (line in Coconut source)
    """
    isRelativeReference :: String -> Bool
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseRelativeReference(s))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRelativeReference)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def isAbsoluteURI(s: str) -> bool:  #184 (line in Coconut source)
    """
    isAbsoluteURI :: String -> Bool
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseAbsoluteURI(s))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAbsoluteURI)  #184 (line in Coconut source)


def isIPv4address(s: str) -> bool:  #191 (line in Coconut source)
    """
    isIPv4address :: String -> Bool
    """  #194 (line in Coconut source)
    return _ipv4.fullmatch(s) is not None and all((int(part) < 256 for part in s.split(".")))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIPv4address)  #191 (line in Coconut source)


def isIPv6address(s: str) -> bool:  #198 (line in Coconut source)
    """
    isIPv6address :: String -> Bool
    -- (without the brackets that it has in a URI)
    """  #202 (line in Coconut source)
    halves = s.split("::")  #203 (line in Coconut source)
    pieces = [half.split(":") if half else [] for half in halves]  #204 (line in Coconut source)
    # (the last two pieces can be written as an IPv4 address)
    has_ipv4 = bool(pieces[-1]) and isIPv4address(pieces[-1][-1])  #206 (line in Coconut source)
    hex_pieces = [*flatten(pieces),][:-1 if has_ipv4 else None]  #207 (line in Coconut source)
    size = len(hex_pieces) + (2 if has_ipv4 else 0)  #208 (line in Coconut source)
    return (  #209 (line in Coconut source)
        all((_ipv6_piece.fullmatch(piece) for piece in hex_pieces))  #210 (line in Coconut source)
        and (len(halves) == 1 and size == 8 or len(halves) == 2 and size < 8))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIPv6address)  #198 (line in Coconut source)


def uriIsAbsolute(uri: URI) -> bool:  #215 (line in Coconut source)
    """
    uriIsAbsolute :: URI -> Bool
    """  #218 (line in Coconut source)
    return uri.uriScheme != ""  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriIsAbsolute)  #215 (line in Coconut source)


def uriIsRelative(uri: URI) -> bool:  #222 (line in Coconut source)
    """
    uriIsRelative :: URI -> Bool
    """  #225 (line in Coconut source)
    return uri.uriScheme == ""  #226 (line in Coconut source)


# Showing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriIsRelative)  #222 (line in Coconut source)


def uriToString(show_info: _coconut.typing.Callable[[str], str], uri: URI) -> _coconut.typing.Callable[[str], str]:  #232 (line in Coconut source)
    """
    uriToString :: (String -> String) -> URI -> ShowS
    -- given what to do with the user name and password: show leaves the
    --  password out, and uriToString(ident, uri)("") doesn't
    """  #237 (line in Coconut source)
    return lambda rest: (  #238 (line in Coconut source)
        uri.uriScheme  #239 (line in Coconut source)
        + uriAuthToString(show_info, uri.uriAuthority)(  #240 (line in Coconut source)
            uri.uriPath + uri.uriQuery + uri.uriFragment + rest))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriToString)  #232 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    def uriAuthToString(show_info: _coconut.typing.Callable[[str], str], auth: Maybe[URIAuth]) -> _coconut.typing.Callable[[str], str]:  #246 (line in Coconut source)
        """
    uriAuthToString :: (String -> String) -> Maybe URIAuth -> ShowS
    """  #246 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #246 (line in Coconut source)
            if _coconut.isinstance(auth, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #246 (line in Coconut source)
                pass  #246 (line in Coconut source)
            elif _coconut.isinstance(auth, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #246 (line in Coconut source)
                _coconut.match_unhandled(auth)  #246 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(auth))[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, URIAuth):  #246 (line in Coconut source)
                    pass  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #246 (line in Coconut source)
            else:  #246 (line in Coconut source)
                _coconut.match_must_be_total(auth)  #246 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #251 (line in Coconut source)
        if _coconut.is_instance(auth, _coconut_case_instance_0):  #251 (line in Coconut source)
            return ident  #251 (line in Coconut source)
        if _coconut.isinstance(auth, Just) and _coconut.bool():  #252 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(auth))[0]  #252 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, URIAuth)  #252 (line in Coconut source)
            info = _coconut_case_item_0.uriUserInfo  #252 (line in Coconut source)
            name = _coconut_case_item_0.uriRegName  #252 (line in Coconut source)
            port_ = _coconut_case_item_0.uriPort  #252 (line in Coconut source)
            return lambda rest: "//" + (show_info(info) if info else "") + name + port_ + rest  #253 (line in Coconut source)


        raise _coconut.NotImplementedError  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    @_coconut_match_params('2 show_info, auth', {"show_info": '_coconut.typing.Callable[[str], str]', "auth": 'Maybe[URIAuth]', "return": '_coconut.typing.Callable[[str], str]'})  #246 (line in Coconut source)
    def uriAuthToString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """
    uriAuthToString :: (String -> String) -> Maybe URIAuth -> ShowS
    """  #246 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        if not _coconut_match_check_0:  #251 (line in Coconut source)
            if _coconut_match_args_len == 2:  #251 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #251 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_0 = True  #251 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #251 (line in Coconut source)
                        _coconut_match_check_0 = None  #251 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)

                return ident  #251 (line in Coconut source)

        if not _coconut_match_check_0:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("show_info" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                _coconut_match_set_name_show_info = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #252 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #252 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #252 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, URIAuth):  #252 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is URIAuth and _coconut.len(_coconut_match_temp_5) == 3 else _coconut_match_data_fields(_coconut_match_temp_5, URIAuth, 'URIAuth', 3)  #252 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #252 (line in Coconut source)
                                _coconut_match_set_name_info = _coconut_match_temp_6[0]  #252 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_6[1]  #252 (line in Coconut source)
                                _coconut_match_set_name_port_ = _coconut_match_temp_6[2]  #252 (line in Coconut source)
                                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                    _coconut_match_check_0 = True  #252 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #252 (line in Coconut source)
                        _coconut_match_check_0 = None  #252 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #252 (line in Coconut source)
            if _coconut_match_check_0:  #252 (line in Coconut source)
                show_info = _coconut_match_set_name_show_info  #252 (line in Coconut source)
                info = _coconut_match_set_name_info  #252 (line in Coconut source)
                name = _coconut_match_set_name_name  #252 (line in Coconut source)
                port_ = _coconut_match_set_name_port_  #252 (line in Coconut source)

                return lambda rest: "//" + (show_info(info) if info else "") + name + port_ + rest  #253 (line in Coconut source)



        if not _coconut_match_check_0:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def uriAuthToString', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #246 (line in Coconut source)




def rectifyAuth(auth: URIAuth) -> URIAuth:  #256 (line in Coconut source)
    """
    rectifyAuth :: URIAuth -> URIAuth
    -- adds the @ and : that a user name and port should have
    """  #260 (line in Coconut source)
    return URIAuth(  #261 (line in Coconut source)
        _with_end("@", auth.uriUserInfo), auth.uriRegName, _with_start(":", auth.uriPort))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectifyAuth)  #256 (line in Coconut source)


def rectify(uri: URI) -> URI:  #266 (line in Coconut source)
    """
    rectify :: URI -> URI
    -- adds any missing characters from between the parts:
    --  show(rectify(URI("https", nothing, "a", "b"))) == "https:a?b"
    """  #271 (line in Coconut source)
    return URI(  #272 (line in Coconut source)
        uri.uriScheme if uri.uriScheme.endswith(":") else uri.uriScheme + ":",  #273 (line in Coconut source)
        fmap(rectifyAuth, uri.uriAuthority),  #274 (line in Coconut source)
        uri.uriPath,  #275 (line in Coconut source)
        _with_start("?", uri.uriQuery),  #276 (line in Coconut source)
        _with_start("#", uri.uriFragment))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectify)  #266 (line in Coconut source)


def _with_start(c: str, s: str) -> str:  #281 (line in Coconut source)
    return c + s if s and not s.startswith(c) else s  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_start)  #281 (line in Coconut source)


def _with_end(c: str, s: str) -> str:  #284 (line in Coconut source)
    return s + c if s and not s.endswith(c) else s  #284 (line in Coconut source)


# Escaping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_end)  #284 (line in Coconut source)


_unreserved_chars = _coconut.frozenset([*"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.~"])  #290 (line in Coconut source)


def isReserved(c: str) -> bool:  #295 (line in Coconut source)
    """
    isReserved :: Char -> Bool
    -- a character that can separate the parts of a URI
    """  #299 (line in Coconut source)
    return c in ":/?#[]@" + _subdelims  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReserved)  #295 (line in Coconut source)


def isUnreserved(c: str) -> bool:  #303 (line in Coconut source)
    """
    isUnreserved :: Char -> Bool
    -- a character that means itself anywhere in a URI: a letter or digit, or
    --  one of -_.~
    """  #308 (line in Coconut source)
    return c in _unreserved_chars  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnreserved)  #303 (line in Coconut source)


def isAllowedInURI(c: str) -> bool:  #312 (line in Coconut source)
    """
    isAllowedInURI :: Char -> Bool
    """  #315 (line in Coconut source)
    return isUnescapedInURI(c) or c == "%"  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAllowedInURI)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def isUnescapedInURI(c: str) -> bool:  #319 (line in Coconut source)
    """
    isUnescapedInURI :: Char -> Bool
    -- for escapeURIString, for a whole URI
    """  #323 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        return isReserved(c) or isUnreserved(c)  #324 (line in Coconut source)
    else:  #324 (line in Coconut source)
        _coconut_tail_operand_0 = isReserved(c)  #324 (line in Coconut source)
        if _coconut_tail_operand_0:  #324 (line in Coconut source)
            return _coconut_tail_operand_0  #324 (line in Coconut source)
        return _coconut_tail_call_of(isUnreserved)(c)  #324 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnescapedInURI)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def isUnescapedInURIComponent(c: str) -> bool:  #327 (line in Coconut source)
    """
    isUnescapedInURIComponent :: Char -> Bool
    -- for escapeURIString, for a string that will be part of a URI
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(isUnreserved)(c)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnescapedInURIComponent)  #327 (line in Coconut source)


def escapeURIChar(keep: _coconut.typing.Callable[[str], bool], c: str) -> str:  #335 (line in Coconut source)
    """
    escapeURIChar :: (Char -> Bool) -> Char -> String
    -- c if keep(c), and otherwise a % and two digits for each byte of its UTF-8
    """  #339 (line in Coconut source)
    return c if keep(c) else "".join([f"%{byte:02X}" for byte in c.encode()])  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeURIChar)  #335 (line in Coconut source)


def escapeURIString(keep: _coconut.typing.Callable[[str], bool], s: str) -> str:  #343 (line in Coconut source)
    """
    escapeURIString :: (Char -> Bool) -> String -> String
    -- e.g. escapeURIString(isUnescapedInURIComponent, "a b&c") == "a%20b%26c"
    """  #347 (line in Coconut source)
    return "".join(_coconut.map(_coconut_partial(escapeURIChar, keep), s))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeURIString)  #343 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def unEscapeString(s: str) -> str:  #351 (line in Coconut source)
    """
    unEscapeString :: String -> String
    -- decodes escapes as UTF-8, with U+FFFD for what isn't; this is for a
    --  part of a URI, since what an escape stands for can also separate parts
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(  #357 (line in Coconut source)
        f"(?:{_escape})+",  #358 (line in Coconut source)
        lambda m: bytes.fromhex(m[0].replace("%", "")).decode("utf-8", "replace"),  #359 (line in Coconut source)
        s)  #360 (line in Coconut source)


# Relative references:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unEscapeString)  #351 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _segments(p: str) -> _coconut.typing.Sequence[str]:  #367 (line in Coconut source)
    """The segments of a path, each with the / after it."""  #368 (line in Coconut source)
    return _coconut_tail_call_of(re.findall)("[^/]*/|[^/]+", p)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #367 (line in Coconut source)


def _without_dots(p: str) -> str:  #372 (line in Coconut source)
    """A path without . and .. segments."""  #373 (line in Coconut source)
    _coconut_where_start_0 = 1 if p.startswith("/") else 0  #375 (line in Coconut source)


    return p[:_coconut_where_start_0] + "".join(reduce(_add_segment, _segments(p[_coconut_where_start_0:]), []))  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_dots)  #372 (line in Coconut source)


if TYPE_CHECKING:  #378 (line in Coconut source)
    def _add_segment(done: _coconut.typing.Sequence[str], segment: str) -> _coconut.typing.Sequence[str]:  #378 (line in Coconut source)

        if (segment == "." or segment == "./"):  #380 (line in Coconut source)
            return done  #380 (line in Coconut source)
        if (segment == ".." or segment == "../"):  #381 (line in Coconut source)
            return done[:-1]  #381 (line in Coconut source)
        return [*done, segment]  #382 (line in Coconut source)


else:  #378 (line in Coconut source)
    @_coconut_match_params('0 done, segment', {"done": '_coconut.typing.Sequence[str]', "segment": 'str', "return": '_coconut.typing.Sequence[str]'})  #378 (line in Coconut source)
    def _add_segment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not _coconut_match_check_1:  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_1 = True  #380 (line in Coconut source)
            if _coconut_match_check_1:  #380 (line in Coconut source)
                _coconut_match_check_1 = False  #380 (line in Coconut source)
                if not _coconut_match_check_1:  #380 (line in Coconut source)
                    if _coconut_match_temp_7 == ".":  #380 (line in Coconut source)
                        _coconut_match_check_1 = True  #380 (line in Coconut source)

                if not _coconut_match_check_1:  #380 (line in Coconut source)
                    if _coconut_match_temp_7 == "./":  #380 (line in Coconut source)
                        _coconut_match_check_1 = True  #380 (line in Coconut source)

            if _coconut_match_check_1:  #380 (line in Coconut source)
                done = _coconut_match_set_name_done  #380 (line in Coconut source)

                return done  #380 (line in Coconut source)

        if not _coconut_match_check_1:  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_1 = True  #381 (line in Coconut source)
            if _coconut_match_check_1:  #381 (line in Coconut source)
                _coconut_match_check_1 = False  #381 (line in Coconut source)
                if not _coconut_match_check_1:  #381 (line in Coconut source)
                    if _coconut_match_temp_8 == "..":  #381 (line in Coconut source)
                        _coconut_match_check_1 = True  #381 (line in Coconut source)

                if not _coconut_match_check_1:  #381 (line in Coconut source)
                    if _coconut_match_temp_8 == "../":  #381 (line in Coconut source)
                        _coconut_match_check_1 = True  #381 (line in Coconut source)

            if _coconut_match_check_1:  #381 (line in Coconut source)
                done = _coconut_match_set_name_done  #381 (line in Coconut source)

                return done[:-1]  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #382 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("segment" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #382 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("segment")  #382 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_9  #382 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_match_temp_10  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                done = _coconut_match_set_name_done  #382 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #382 (line in Coconut source)

                return [*done, segment]  #382 (line in Coconut source)



        if _coconut_match_check_1 is False:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_segment', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)




def _split_last(p: str) -> (_coconut.typing.Tuple[str, str]):  #385 (line in Coconut source)
    """A path up to its last /, and the name after that."""  #386 (line in Coconut source)
    _coconut_where_end_0 = p.rfind("/") + 1  #388 (line in Coconut source)


    return p[:_coconut_where_end_0], p[_coconut_where_end_0:]  #387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_last)  #385 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def relativeTo(ref: URI, base: URI) -> URI:  #391 (line in Coconut source)
    """
    relativeTo :: URI -> URI -> URI
    -- the URI that ref is, in a document that came from base
    """  #395 (line in Coconut source)
    absolute = _replaced(ref, uriPath=_without_dots(ref.uriPath))  #396 (line in Coconut source)
    if ref.uriScheme:  #397 (line in Coconut source)
        return absolute  #398 (line in Coconut source)
    if ref.uriAuthority != nothing:  #399 (line in Coconut source)
        return _coconut_tail_call_of(_replaced)(absolute, uriScheme=base.uriScheme)  #400 (line in Coconut source)
    folder, _ = _split_last(base.uriPath)  #401 (line in Coconut source)
    joined = folder or ("/" if base.uriAuthority != nothing and not base.uriPath else "")  #402 (line in Coconut source)
    path_ = (  #403 (line in Coconut source)
        ref.uriPath  #404 (line in Coconut source)
        if ref.uriPath.startswith("/")  #405 (line in Coconut source)
        else joined + ref.uriPath  #406 (line in Coconut source)
        if ref.uriPath  #407 (line in Coconut source)
        else base.uriPath)  #408 (line in Coconut source)
    query_ = ref.uriQuery or ("" if ref.uriPath else base.uriQuery)  #410 (line in Coconut source)
    return URI(  #411 (line in Coconut source)
        base.uriScheme, base.uriAuthority, _without_dots(path_), query_, ref.uriFragment)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeTo)  #391 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def nonStrictRelativeTo(ref: URI, base: URI) -> URI:  #416 (line in Coconut source)
    """
    nonStrictRelativeTo :: URI -> URI -> URI
    -- relativeTo, but ref is relative even if it has base's scheme, like http:a
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of((relativeTo))(  #421 (line in Coconut source)
        (_replaced(ref, uriScheme="") if ref.uriScheme == base.uriScheme else ref),  #422 (line in Coconut source)
        base)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonStrictRelativeTo)  #416 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def relativeFrom(uri: URI, base: URI) -> URI:  #427 (line in Coconut source)
    """
    relativeFrom :: URI -> URI -> URI
    -- a short reference to uri in a document that came from base, so that
    --  (uri `relativeFrom` base) `relativeTo` base is uri
    """  #432 (line in Coconut source)
    if uri.uriScheme != base.uriScheme:  #433 (line in Coconut source)
        return uri  #434 (line in Coconut source)
    if uri.uriAuthority != base.uriAuthority:  #435 (line in Coconut source)
        return _coconut_tail_call_of(_replaced)(uri, uriScheme="")  #436 (line in Coconut source)
    tidy = lambda p: _without_dots(_split_last(p)[0]) + _split_last(p)[1]  #437 (line in Coconut source)
    if uri.uriPath != base.uriPath:  #438 (line in Coconut source)
        return URI(  #439 (line in Coconut source)
            "",  #440 (line in Coconut source)
            nothing,  #441 (line in Coconut source)
            _path_from(tidy(uri.uriPath), tidy(base.uriPath)),  #442 (line in Coconut source)
            uri.uriQuery,  #443 (line in Coconut source)
            uri.uriFragment)  #444 (line in Coconut source)
    return URI(  #446 (line in Coconut source)
        "",  #447 (line in Coconut source)
        nothing,  #448 (line in Coconut source)
        "",  #449 (line in Coconut source)
        uri.uriQuery if uri.uriQuery != base.uriQuery else "",  #450 (line in Coconut source)
        uri.uriFragment)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeFrom)  #427 (line in Coconut source)


if TYPE_CHECKING:  #455 (line in Coconut source)
    @_coconut_tco  #455 (line in Coconut source)
    def _path_from(p: str, base: str) -> str:  #455 (line in Coconut source)
        """A path relative to another."""  #455 (line in Coconut source)

        if p == "":  #458 (line in Coconut source)
            return "/"  #458 (line in Coconut source)
        if base == "":  #459 (line in Coconut source)
            return p  #459 (line in Coconut source)
        # (paths with nothing in common, after the / if they're absolute, are kept)
        if _segments(p)[:1 + p.startswith("/")] != _segments(base)[:1 + p.startswith("/")]:  #464 (line in Coconut source)
            return p  #464 (line in Coconut source)
        return _name_from(_split_last(p), _split_last(base))  #467 (line in Coconut source)


else:  #455 (line in Coconut source)
    @_coconut_tco  #455 (line in Coconut source)
    @_coconut_match_params('0 p, base', {"p": 'str', "base": 'str', "return": 'str'})  #455 (line in Coconut source)
    def _path_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #455 (line in Coconut source)
        """A path relative to another."""  #455 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #455 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #455 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #455 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #455 (line in Coconut source)
        if not _coconut_match_check_2:  #458 (line in Coconut source)
            if _coconut_match_args_len == 2:  #458 (line in Coconut source)
                if _coconut_match_args[0] == "":  #458 (line in Coconut source)
                    if not _coconut_match_kwargs:  #458 (line in Coconut source)
                        _coconut_match_check_2 = True  #458 (line in Coconut source)
            if _coconut_match_check_2:  #458 (line in Coconut source)

                return "/"  #458 (line in Coconut source)

        if not _coconut_match_check_2:  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #459 (line in Coconut source)
                if _coconut_match_args[1] == "":  #459 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #459 (line in Coconut source)
                    if not _coconut_match_kwargs:  #459 (line in Coconut source)
                        _coconut_match_check_2 = True  #459 (line in Coconut source)
            if _coconut_match_check_2:  #459 (line in Coconut source)
                p = _coconut_match_set_name_p  #459 (line in Coconut source)

                return p  #459 (line in Coconut source)


        if not _coconut_match_check_2:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #461 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #461 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #461 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #461 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_12  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_2 = True  #461 (line in Coconut source)
            if _coconut_match_check_2:  #461 (line in Coconut source)
                p = _coconut_match_set_name_p  #461 (line in Coconut source)
                base = _coconut_match_set_name_base  #461 (line in Coconut source)
                if _segments(p)[:1 + p.startswith("/")] != _segments(base)[:1 + p.startswith("/")]:  #464 (line in Coconut source)

                    return p  #464 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    _coconut_match_check_2 = False  #461 (line in Coconut source)

        if not _coconut_match_check_2:  #467 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #467 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #467 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #467 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #467 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #467 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_14  #467 (line in Coconut source)
                if not _coconut_match_kwargs:  #467 (line in Coconut source)
                    _coconut_match_check_2 = True  #467 (line in Coconut source)
            if _coconut_match_check_2:  #467 (line in Coconut source)
                p = _coconut_match_set_name_p  #467 (line in Coconut source)
                base = _coconut_match_set_name_base  #467 (line in Coconut source)

                return _coconut_tail_call_of(_name_from)(_split_last(p), _split_last(base))  #467 (line in Coconut source)



        if _coconut_match_check_2 is False:  #455 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _path_from', _coconut_match_args, _coconut_match_kwargs)  #455 (line in Coconut source)




@_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #470 (line in Coconut source)
def _name_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #470 (line in Coconut source)
    if TYPE_CHECKING:  #470 (line in Coconut source)
        _coconut_match_set_name_folder = _coconut.unmatched  #470 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #470 (line in Coconut source)
        _coconut_match_set_name_base_folder = _coconut.unmatched  #470 (line in Coconut source)
        _coconut_match_set_name_base_name = _coconut.unmatched  #470 (line in Coconut source)
        folder = _coconut.unmatched  #474 (line in Coconut source)
        name = _coconut.unmatched  #474 (line in Coconut source)
        base_folder = _coconut.unmatched  #474 (line in Coconut source)
        base_name = _coconut.unmatched  #474 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #470 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #470 (line in Coconut source)
    if not (_coconut_match_args_len == 2):  #470 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _name_from((folder, name), (base_folder, base_name))', _coconut_match_args, _coconut_match_kwargs)  #470 (line in Coconut source)
    _coconut_match_temp_15 = _coconut_match_args[0]  #470 (line in Coconut source)
    _coconut_match_temp_16 = _coconut_match_args[1]  #470 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #470 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _name_from((folder, name), (base_folder, base_name))', _coconut_match_args, _coconut_match_kwargs)  #470 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #470 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _name_from((folder, name), (base_folder, base_name))', _coconut_match_args, _coconut_match_kwargs)  #470 (line in Coconut source)
    _coconut_match_set_name_folder = _coconut_match_temp_15[0]  #470 (line in Coconut source)
    _coconut_match_set_name_name = _coconut_match_temp_15[1]  #470 (line in Coconut source)
    _coconut_match_set_name_base_folder = _coconut_match_temp_16[0]  #470 (line in Coconut source)
    _coconut_match_set_name_base_name = _coconut_match_temp_16[1]  #470 (line in Coconut source)
    if _coconut_match_kwargs:  #470 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _name_from((folder, name), (base_folder, base_name))', _coconut_match_args, _coconut_match_kwargs)  #470 (line in Coconut source)
    folder = _coconut_match_set_name_folder  #470 (line in Coconut source)
    name = _coconut_match_set_name_name  #470 (line in Coconut source)
    base_folder = _coconut_match_set_name_base_folder  #470 (line in Coconut source)
    base_name = _coconut_match_set_name_base_name  #470 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #470 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _name_from((folder, name), (base_folder, base_name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #470 (line in Coconut source)

    _coconut_where_ours_0, _coconut_where_theirs_0 = _segments(folder), _segments(base_folder)  #479 (line in Coconut source)
    if TYPE_CHECKING:  #480 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(a == b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #480 (line in Coconut source)
    else:  #480 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #480 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #480 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #480 (line in Coconut source)
                a = _coconut.unmatched  #480 (line in Coconut source)
                b = _coconut.unmatched  #480 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #480 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_17[0]  #480 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_17[1]  #480 (line in Coconut source)
            if _coconut_match_kwargs:  #480 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)
            a = _coconut_match_set_name_a  #480 (line in Coconut source)
            b = _coconut_match_set_name_b  #480 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #480 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)
            return a == b  #480 (line in Coconut source)

    _coconut_where_shared_0 = len([*takewhile((((lambda _coconut_lambda_arg_0: ([(a == b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(_coconut_where_ours_0, _coconut_where_theirs_0)),])  #480 (line in Coconut source)
    _coconut_where_up_0 = "../" * (len(_coconut_where_theirs_0) - _coconut_where_shared_0) + "".join(_coconut_where_ours_0[_coconut_where_shared_0:])  #481 (line in Coconut source)


    return (_coconut_where_up_0 + name  #471 (line in Coconut source)
        if  #472 (line in Coconut source)
        _coconut_where_up_0 else ""  #473 (line in Coconut source)
        if name == base_name  #474 (line in Coconut source)
        else "./" + name  #475 (line in Coconut source)
        if not name or ":" in name  #476 (line in Coconut source)
        else name)  #477 (line in Coconut source)

if TYPE_CHECKING:  #470 (line in Coconut source)
    @_coconut_match_signature(_name_from)  # type: ignore  #470 (line in Coconut source)
    def _name_from(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #470 (line in Coconut source)


def pathSegments(uri: URI) -> _coconut.typing.Sequence[str]:  #484 (line in Coconut source)
    """
    pathSegments :: URI -> [String]
    -- e.g. ["a", "b"] for the path /a/b
    """  #488 (line in Coconut source)
    return [segment.removesuffix("/") for segment in _segments(uri.uriPath.removeprefix("/"))]  #489 (line in Coconut source)


# Normalization:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathSegments)  #484 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def normalizeCase(s: str) -> str:  #495 (line in Coconut source)
    """
    normalizeCase :: String -> String
    -- the scheme in lower case, and the digits of escapes in upper case
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(_escape, lambda m: m[0].upper(), re.sub("^[A-Za-z0-9+.-]*:", lambda m: m[0].lower(), s))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeCase)  #495 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def normalizeEscape(s: str) -> str:  #503 (line in Coconut source)
    """
    normalizeEscape :: String -> String
    -- without escapes for unreserved characters
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(  #508 (line in Coconut source)
        _escape,  #509 (line in Coconut source)
        lambda m: unEscapeString(m[0]) if isUnreserved(unEscapeString(m[0])) else m[0],  #510 (line in Coconut source)
        s)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeEscape)  #503 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def normalizePathSegments(s: str) -> str:  #515 (line in Coconut source)
    """
    normalizePathSegments :: String -> String
    -- without . and .. segments
    """  #519 (line in Coconut source)
    _coconut_case_match_to_1 = parseURI(s)  #520 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #521 (line in Coconut source)
    if TYPE_CHECKING:  #521 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut.unmatched  #521 (line in Coconut source)
        uri = _coconut.unmatched  #521 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #521 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #521 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_18[0]  #521 (line in Coconut source)
            _coconut_case_match_check_1 = True  #521 (line in Coconut source)
    if _coconut_case_match_check_1:  #521 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #521 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #521 (line in Coconut source)
        return _coconut_tail_call_of(uriToString(  #521 (line in Coconut source)
            _without_password, _replaced(uri, uriPath=_without_dots(uri.uriPath)))  #522 (line in Coconut source)
            )("")  #523 (line in Coconut source)
    return s  #524 (line in Coconut source)


# Deprecated, as in Haskell:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizePathSegments)  #515 (line in Coconut source)


parseabsoluteURI = parseAbsoluteURI  #530 (line in Coconut source)
reserved = isReserved  #531 (line in Coconut source)
unreserved = isUnreserved  #532 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def escapeString(s: str, keep: _coconut.typing.Callable[[str], bool]) -> str:  #535 (line in Coconut source)
    """
    escapeString :: String -> (Char -> Bool) -> String
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(escapeURIString)(keep, s)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeString)  #535 (line in Coconut source)


def scheme(uri: URI) -> str:  #542 (line in Coconut source)
    """
    scheme :: URI -> String
    -- without the :
    """  #546 (line in Coconut source)
    return uri.uriScheme[:-1]  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scheme)  #542 (line in Coconut source)


def authority(uri: URI) -> str:  #550 (line in Coconut source)
    """
    authority :: URI -> String
    -- without the //
    """  #554 (line in Coconut source)
    return uriAuthToString(ident, uri.uriAuthority)("")[2:]  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(authority)  #550 (line in Coconut source)


def path(uri: URI) -> str:  #558 (line in Coconut source)
    """
    path :: URI -> String
    """  #561 (line in Coconut source)
    return uri.uriPath  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #558 (line in Coconut source)


def query(uri: URI) -> str:  #565 (line in Coconut source)
    """
    query :: URI -> String
    -- without the ?
    """  #569 (line in Coconut source)
    return uri.uriQuery[1:]  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #565 (line in Coconut source)


def fragment(uri: URI) -> str:  #573 (line in Coconut source)
    """
    fragment :: URI -> String
    -- without the #
    """  #577 (line in Coconut source)
    return uri.uriFragment[1:]  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fragment)  #573 (line in Coconut source)


__all__ = [  #581 (line in Coconut source)
    "authority",  #582 (line in Coconut source)
    "URIAuth",  #583 (line in Coconut source)
    "URI",  #584 (line in Coconut source)
    "nullURI",  #585 (line in Coconut source)
    "nullURIAuth",  #586 (line in Coconut source)
    "parseURIReference",  #587 (line in Coconut source)
    "parseURI",  #588 (line in Coconut source)
    "parseRelativeReference",  #589 (line in Coconut source)
    "parseAbsoluteURI",  #590 (line in Coconut source)
    "isURI",  #591 (line in Coconut source)
    "isURIReference",  #592 (line in Coconut source)
    "isRelativeReference",  #593 (line in Coconut source)
    "isAbsoluteURI",  #594 (line in Coconut source)
    "isIPv4address",  #595 (line in Coconut source)
    "isIPv6address",  #596 (line in Coconut source)
    "uriIsAbsolute",  #597 (line in Coconut source)
    "uriIsRelative",  #598 (line in Coconut source)
    "uriToString",  #599 (line in Coconut source)
    "uriAuthToString",  #600 (line in Coconut source)
    "rectifyAuth",  #601 (line in Coconut source)
    "rectify",  #602 (line in Coconut source)
    "isReserved",  #603 (line in Coconut source)
    "isUnreserved",  #604 (line in Coconut source)
    "isAllowedInURI",  #605 (line in Coconut source)
    "isUnescapedInURI",  #606 (line in Coconut source)
    "isUnescapedInURIComponent",  #607 (line in Coconut source)
    "escapeURIChar",  #608 (line in Coconut source)
    "escapeURIString",  #609 (line in Coconut source)
    "unEscapeString",  #610 (line in Coconut source)
    "relativeTo",  #611 (line in Coconut source)
    "nonStrictRelativeTo",  #612 (line in Coconut source)
    "relativeFrom",  #613 (line in Coconut source)
    "pathSegments",  #614 (line in Coconut source)
    "normalizeCase",  #615 (line in Coconut source)
    "normalizeEscape",  #616 (line in Coconut source)
    "normalizePathSegments",  #617 (line in Coconut source)
    "parseabsoluteURI",  #618 (line in Coconut source)
    "reserved",  #619 (line in Coconut source)
    "unreserved",  #620 (line in Coconut source)
    "escapeString",  #621 (line in Coconut source)
    "scheme",  #622 (line in Coconut source)
    "path",  #623 (line in Coconut source)
    "query",  #624 (line in Coconut source)
    "fragment"]  #625 (line in Coconut source)
