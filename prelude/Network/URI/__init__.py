#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc4c57cc

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import re  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)


class URIAuth(_coconut.typing.NamedTuple("URIAuth", [("uriUserInfo", 'str'), ("uriRegName", 'str'), ("uriPort", 'str')])):  #23 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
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

class URI(_coconut.typing.NamedTuple("URI", [("uriScheme", 'str'), ("uriAuthority", 'Maybe[URIAuth]'), ("uriPath", 'str'), ("uriQuery", 'str'), ("uriFragment", 'str')])):  #30 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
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


@_coconut_tco  #58 (line in Coconut source)
def _replaced(uri: URI, **changes: T.Any) -> URI:  #58 (line in Coconut source)
    return _coconut_tail_call_of(T.cast(T.Any, uri)._replace)(**changes)  #58 (line in Coconut source)


# Parsing. The generic syntax (RFC 3986, appendix B) splits any string into
#  its parts, and each part then has its own rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #58 (line in Coconut source)


_escape = "%[0-9A-Fa-f]{2}"  #65 (line in Coconut source)
_subdelims = "!$&'()*+,;="  #66 (line in Coconut source)
_name = f"(?:[A-Za-z0-9._~{_subdelims}-]|{_escape})"  #67 (line in Coconut source)
_segment_chars = f"(?:[A-Za-z0-9._~{_subdelims}:@-]|{_escape})"  #68 (line in Coconut source)

_split = re.compile(r"(?:([A-Za-z][A-Za-z0-9+.-]*:))?(//[^/?#]*)?([^?#]*)(\?[^#]*)?(#[\s\S]*)?")  #70 (line in Coconut source)
_path = re.compile(f"(?:{_segment_chars}|/)*")  #71 (line in Coconut source)
_query = re.compile(f"(?:{_segment_chars}|[/?])*")  #72 (line in Coconut source)
_authority = re.compile(fr"((?:{_name}|:)*@)?(\[.*\]|{_name}{{0,255}})(:[0-9]*)?")  #73 (line in Coconut source)
_future_ip = re.compile(fr"v[0-9A-Fa-f]\.[A-Za-z0-9._~{_subdelims}-]+")  #74 (line in Coconut source)
_ipv4 = re.compile(r"[0-9]{1,3}(\.[0-9]{1,3}){3}")  #75 (line in Coconut source)
_ipv6_piece = re.compile("[0-9A-Fa-f]{1,4}")  #76 (line in Coconut source)
_zone = re.compile(f"%25(?:[A-Za-z0-9._~-]|{_escape})+")  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def parseURIReference(s: str) -> Maybe[URI]:  #80 (line in Coconut source)
    """
    parseURIReference :: String -> Maybe URI
    -- a URI, or a relative reference to one, such as ../b?c
    """  #84 (line in Coconut source)
    m = _split.fullmatch(s)  #85 (line in Coconut source)
    if m is None:  #86 (line in Coconut source)
        return nothing  #87 (line in Coconut source)
    scheme_, auth, path_, query_, fragment_ = m.groups(default="")  #88 (line in Coconut source)
    if not (_path.fullmatch(path_) and _query.fullmatch(query_[1:]) and _query.fullmatch(fragment_[1:])):  #89 (line in Coconut source)
        return nothing  #90 (line in Coconut source)
# (a : in the first segment would be the end of a scheme, and // the start of an authority)
    if not auth and (path_.startswith("//") or not scheme_ and ":" in path_.split("/")[0]):  #92 (line in Coconut source)
        return nothing  #93 (line in Coconut source)
    build = lambda auth_: URI(scheme_, auth_, path_, query_, fragment_)  #94 (line in Coconut source)
    if auth:  #95 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_forward_compose(Just, build), _parse_authority(auth[2:]))  #95 (line in Coconut source)
    return _coconut_tail_call_of(Just)(build(nothing))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURIReference)  #80 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _parse_authority(s: str) -> Maybe[URIAuth]:  #98 (line in Coconut source)
    m = _authority.fullmatch(s)  #99 (line in Coconut source)
    if m is None:  #100 (line in Coconut source)
        return nothing  #101 (line in Coconut source)
    info, name, port_ = m.groups(default="")  #102 (line in Coconut source)
    if not name.startswith("[") or _is_ip_literal(name[1:-1]):  #103 (line in Coconut source)
        return _coconut_tail_call_of(Just)(URIAuth(info, name, port_))  #103 (line in Coconut source)
    return nothing  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_authority)  #98 (line in Coconut source)


def _is_ip_literal(s: str) -> bool:  #106 (line in Coconut source)
    """Whether s can be in the brackets of an address."""  #107 (line in Coconut source)
    _coconut_where_address_0 = s.split("%")[0]  #109 (line in Coconut source)
    _coconut_where_zone_0 = s[len(_coconut_where_address_0):]  #110 (line in Coconut source)


    return _future_ip.fullmatch(s) is not None or isIPv6address(_coconut_where_address_0) and (not _coconut_where_zone_0 or _zone.fullmatch(_coconut_where_zone_0) is not None)  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ip_literal)  #106 (line in Coconut source)


def _having(test: _coconut.typing.Callable[[URI], bool], parsed: Maybe[URI]) -> Maybe[URI]:  #113 (line in Coconut source)
    _coconut_case_match_to_0 = parsed  #114 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #115 (line in Coconut source)
        uri = _coconut_sentinel  #115 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #115 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #115 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_0[0]  #115 (line in Coconut source)
            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
    if _coconut_case_match_check_0:  #115 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #115 (line in Coconut source)
    if _coconut_case_match_check_0 and not (test(uri)):  #115 (line in Coconut source)
        _coconut_case_match_check_0 = False  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            try: assert _coconut.isinstance(parsed, Just)  #115 (line in Coconut source)
            finally: pass  #115 (line in Coconut source)
            assert test(uri)  #115 (line in Coconut source)
        return parsed  #115 (line in Coconut source)
    return nothing  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_having)  #113 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def parseURI(s: str) -> Maybe[URI]:  #119 (line in Coconut source)
    """
    parseURI :: String -> Maybe URI
    -- an absolute URI, which can have a fragment
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_having)(uriIsAbsolute, parseURIReference(s))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURI)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def parseRelativeReference(s: str) -> Maybe[URI]:  #127 (line in Coconut source)
    """
    parseRelativeReference :: String -> Maybe URI
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(_having)(uriIsRelative, parseURIReference(s))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelativeReference)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def parseAbsoluteURI(s: str) -> Maybe[URI]:  #134 (line in Coconut source)
    """
    parseAbsoluteURI :: String -> Maybe URI
    -- one with no fragment, not even an empty one
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_having)(lambda uri: not uri.uriFragment, parseURI(s))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsoluteURI)  #134 (line in Coconut source)


def _is_just(m: Maybe[T.Any]) -> bool:  #142 (line in Coconut source)
    return m != nothing  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_just)  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def isURI(s: str) -> bool:  #145 (line in Coconut source)
    """
    isURI :: String -> Bool
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseURI(s))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isURI)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def isURIReference(s: str) -> bool:  #152 (line in Coconut source)
    """
    isURIReference :: String -> Bool
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseURIReference(s))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isURIReference)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def isRelativeReference(s: str) -> bool:  #159 (line in Coconut source)
    """
    isRelativeReference :: String -> Bool
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseRelativeReference(s))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRelativeReference)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def isAbsoluteURI(s: str) -> bool:  #166 (line in Coconut source)
    """
    isAbsoluteURI :: String -> Bool
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_is_just)(parseAbsoluteURI(s))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAbsoluteURI)  #166 (line in Coconut source)


def isIPv4address(s: str) -> bool:  #173 (line in Coconut source)
    """
    isIPv4address :: String -> Bool
    """  #176 (line in Coconut source)
    return _ipv4.fullmatch(s) is not None and all((int(part) < 256 for part in s.split(".")))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIPv4address)  #173 (line in Coconut source)


def isIPv6address(s: str) -> bool:  #180 (line in Coconut source)
    """
    isIPv6address :: String -> Bool
    -- (without the brackets that it has in a URI)
    """  #184 (line in Coconut source)
    halves = s.split("::")  #185 (line in Coconut source)
    pieces = [half.split(":") if half else [] for half in halves]  #186 (line in Coconut source)
# (the last two pieces can be written as an IPv4 address)
    has_ipv4 = bool(pieces[-1]) and isIPv4address(pieces[-1][-1])  #188 (line in Coconut source)
    hex_pieces = [*flatten(pieces),][:-1 if has_ipv4 else None]  #189 (line in Coconut source)
    size = len(hex_pieces) + (2 if has_ipv4 else 0)  #190 (line in Coconut source)
    return (  #191 (line in Coconut source)
        all((_ipv6_piece.fullmatch(piece) for piece in hex_pieces))  #192 (line in Coconut source)
        and (len(halves) == 1 and size == 8 or len(halves) == 2 and size < 8))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIPv6address)  #180 (line in Coconut source)


def uriIsAbsolute(uri: URI) -> bool:  #197 (line in Coconut source)
    """
    uriIsAbsolute :: URI -> Bool
    """  #200 (line in Coconut source)
    return uri.uriScheme != ""  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriIsAbsolute)  #197 (line in Coconut source)


def uriIsRelative(uri: URI) -> bool:  #204 (line in Coconut source)
    """
    uriIsRelative :: URI -> Bool
    """  #207 (line in Coconut source)
    return uri.uriScheme == ""  #208 (line in Coconut source)


# Showing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriIsRelative)  #204 (line in Coconut source)


def uriToString(show_info: _coconut.typing.Callable[[str], str], uri: URI) -> _coconut.typing.Callable[[str], str]:  #214 (line in Coconut source)
    """
    uriToString :: (String -> String) -> URI -> ShowS
    -- given what to do with the user name and password: show leaves the
    --  password out, and uriToString(ident, uri)("") doesn't
    """  #219 (line in Coconut source)
    return lambda rest: (  #220 (line in Coconut source)
        uri.uriScheme  #221 (line in Coconut source)
        + uriAuthToString(show_info, uri.uriAuthority)(uri.uriPath + uri.uriQuery + uri.uriFragment + rest))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriToString)  #214 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    def uriAuthToString(show_info: _coconut.typing.Callable[[str], str], auth: Maybe[URIAuth]) -> _coconut.typing.Callable[[str], str]:  #226 (line in Coconut source)
        """
    uriAuthToString :: (String -> String) -> Maybe URIAuth -> ShowS
    """  #226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #226 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(show_info: _coconut.typing.Callable[[str], str], auth: Maybe[URIAuth]) -> None:  #226 (line in Coconut source)
        if _coconut.isinstance(auth, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #226 (line in Coconut source)
            pass  #226 (line in Coconut source)
        elif _coconut.isinstance(auth, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #226 (line in Coconut source)
            _coconut.match_unhandled(auth)  #226 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(auth)[0]  #226 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, URIAuth):  #226 (line in Coconut source)
                pass  #226 (line in Coconut source)
            else:  #226 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #226 (line in Coconut source)
        else:  #226 (line in Coconut source)
            _coconut.match_must_be_total(auth)  #226 (line in Coconut source)

else:  #226 (line in Coconut source)
    @_coconut_match_params('2 show_info, auth', {"show_info": '_coconut.typing.Callable[[str], str]', "auth": 'Maybe[URIAuth]', "return": '_coconut.typing.Callable[[str], str]'})  #226 (line in Coconut source)
    def uriAuthToString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    uriAuthToString :: (String -> String) -> Maybe URIAuth -> ShowS
    """  #226 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #226 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        if not _coconut_match_check_0:  #231 (line in Coconut source)
            if _coconut_match_args_len == 2:  #231 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing):  #231 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_0 = True  #231 (line in Coconut source)
            if _coconut_match_check_0:  #231 (line in Coconut source)

                return ident  #231 (line in Coconut source)

        if not _coconut_match_check_0:  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                _coconut_match_set_name_show_info = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_port_ = _coconut_sentinel  #232 (line in Coconut source)
                show_info = _coconut_sentinel  #232 (line in Coconut source)
                info = _coconut_sentinel  #232 (line in Coconut source)
                name = _coconut_sentinel  #232 (line in Coconut source)
                port_ = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("show_info" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_show_info = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Just):  #232 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #232 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #232 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, URIAuth):  #232 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is URIAuth and _coconut.len(_coconut_match_temp_5) == 3 else _coconut_match_data_fields(_coconut_match_temp_5, URIAuth, 'URIAuth', 3)  #232 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #232 (line in Coconut source)
                                _coconut_match_set_name_info = _coconut_match_temp_6[0]  #232 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_6[1]  #232 (line in Coconut source)
                                _coconut_match_set_name_port_ = _coconut_match_temp_6[2]  #232 (line in Coconut source)
                                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                    _coconut_match_check_0 = True  #232 (line in Coconut source)
            if _coconut_match_check_0:  #232 (line in Coconut source)
                show_info = _coconut_match_set_name_show_info  #232 (line in Coconut source)
                info = _coconut_match_set_name_info  #232 (line in Coconut source)
                name = _coconut_match_set_name_name  #232 (line in Coconut source)
                port_ = _coconut_match_set_name_port_  #232 (line in Coconut source)

                return lambda rest: "//" + (show_info(info) if info else "") + name + port_ + rest  #233 (line in Coconut source)



        if _coconut_match_check_0 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def uriAuthToString:', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




def rectifyAuth(auth: URIAuth) -> URIAuth:  #236 (line in Coconut source)
    """
    rectifyAuth :: URIAuth -> URIAuth
    -- adds the @ and : that a user name and port should have
    """  #240 (line in Coconut source)
    return URIAuth(_with_end("@", auth.uriUserInfo), auth.uriRegName, _with_start(":", auth.uriPort))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectifyAuth)  #236 (line in Coconut source)


def rectify(uri: URI) -> URI:  #244 (line in Coconut source)
    """
    rectify :: URI -> URI
    -- adds any missing characters from between the parts:
    --  show(rectify(URI("https", nothing, "a", "b"))) == "https:a?b"
    """  #249 (line in Coconut source)
    return URI(  #250 (line in Coconut source)
        uri.uriScheme if uri.uriScheme.endswith(":") else uri.uriScheme + ":",  #251 (line in Coconut source)
        fmap(rectifyAuth, uri.uriAuthority),  #252 (line in Coconut source)
        uri.uriPath,  #253 (line in Coconut source)
        _with_start("?", uri.uriQuery),  #254 (line in Coconut source)
        _with_start("#", uri.uriFragment))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectify)  #244 (line in Coconut source)


def _with_start(c: str, s: str) -> str:  #259 (line in Coconut source)
    return c + s if s and not s.startswith(c) else s  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_start)  #259 (line in Coconut source)


def _with_end(c: str, s: str) -> str:  #262 (line in Coconut source)
    return s + c if s and not s.endswith(c) else s  #262 (line in Coconut source)


# Escaping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_end)  #262 (line in Coconut source)


_unreserved_chars = _coconut.frozenset([*"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.~"])  #268 (line in Coconut source)


def isReserved(c: str) -> bool:  #271 (line in Coconut source)
    """
    isReserved :: Char -> Bool
    -- a character that can separate the parts of a URI
    """  #275 (line in Coconut source)
    return c in ":/?#[]@" + _subdelims  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReserved)  #271 (line in Coconut source)


def isUnreserved(c: str) -> bool:  #279 (line in Coconut source)
    """
    isUnreserved :: Char -> Bool
    -- a character that means itself anywhere in a URI: a letter or digit, or
    --  one of -_.~
    """  #284 (line in Coconut source)
    return c in _unreserved_chars  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnreserved)  #279 (line in Coconut source)


def isAllowedInURI(c: str) -> bool:  #288 (line in Coconut source)
    """
    isAllowedInURI :: Char -> Bool
    """  #291 (line in Coconut source)
    return isUnescapedInURI(c) or c == "%"  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAllowedInURI)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def isUnescapedInURI(c: str) -> bool:  #295 (line in Coconut source)
    """
    isUnescapedInURI :: Char -> Bool
    -- for escapeURIString, for a whole URI
    """  #299 (line in Coconut source)
    if TYPE_CHECKING:  #300 (line in Coconut source)
        return isReserved(c) or isUnreserved(c)  #300 (line in Coconut source)
    else:  #300 (line in Coconut source)
        _coconut_tail_operand_0 = isReserved(c)  #300 (line in Coconut source)
        if _coconut_tail_operand_0:  #300 (line in Coconut source)
            return _coconut_tail_operand_0  #300 (line in Coconut source)
        return _coconut_tail_call_of(isUnreserved)(c)  #300 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnescapedInURI)  #295 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def isUnescapedInURIComponent(c: str) -> bool:  #303 (line in Coconut source)
    """
    isUnescapedInURIComponent :: Char -> Bool
    -- for escapeURIString, for a string that will be part of a URI
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(isUnreserved)(c)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUnescapedInURIComponent)  #303 (line in Coconut source)


def escapeURIChar(keep: _coconut.typing.Callable[[str], bool], c: str) -> str:  #311 (line in Coconut source)
    """
    escapeURIChar :: (Char -> Bool) -> Char -> String
    -- c if keep(c), and otherwise a % and two digits for each byte of its UTF-8
    """  #315 (line in Coconut source)
    return c if keep(c) else "".join((f"%{byte:02X}" for byte in c.encode()))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeURIChar)  #311 (line in Coconut source)


def escapeURIString(keep: _coconut.typing.Callable[[str], bool], s: str) -> str:  #319 (line in Coconut source)
    """
    escapeURIString :: (Char -> Bool) -> String -> String
    -- e.g. escapeURIString(isUnescapedInURIComponent, "a b&c") == "a%20b%26c"
    """  #323 (line in Coconut source)
    return "".join(map(_coconut_partial(escapeURIChar, keep), s))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeURIString)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def unEscapeString(s: str) -> str:  #327 (line in Coconut source)
    """
    unEscapeString :: String -> String
    -- decodes escapes as UTF-8, with U+FFFD for what isn't; this is for a
    --  part of a URI, since what an escape stands for can also separate parts
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(f"(?:{_escape})+", lambda m: bytes.fromhex(m[0].replace("%", "")).decode("utf-8", "replace"), s)  #333 (line in Coconut source)


# Relative references:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unEscapeString)  #327 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _segments(p: str) -> _coconut.typing.Sequence[str]:  #339 (line in Coconut source)
    """The segments of a path, each with the / after it."""  #340 (line in Coconut source)
    return _coconut_tail_call_of(re.findall)("[^/]*/|[^/]+", p)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #339 (line in Coconut source)


def _without_dots(p: str) -> str:  #344 (line in Coconut source)
    """A path without . and .. segments."""  #345 (line in Coconut source)
    _coconut_where_start_0 = 1 if p.startswith("/") else 0  #347 (line in Coconut source)


    return p[:_coconut_where_start_0] + "".join(reduce(_add_segment, _segments(p[_coconut_where_start_0:]), []))  #346 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_dots)  #344 (line in Coconut source)


if TYPE_CHECKING:  #350 (line in Coconut source)
    def _add_segment(done: _coconut.typing.Sequence[str], segment: str) -> _coconut.typing.Sequence[str]:  #350 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #350 (line in Coconut source)
else:  #350 (line in Coconut source)
    @_coconut_match_params('0 done, segment', {"done": '_coconut.typing.Sequence[str]', "segment": 'str', "return": '_coconut.typing.Sequence[str]'})  #350 (line in Coconut source)
    def _add_segment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #350 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #350 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #350 (line in Coconut source)

        if TYPE_CHECKING:  #350 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #350 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #350 (line in Coconut source)
        if not _coconut_match_check_1:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #352 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_sentinel  #352 (line in Coconut source)
                done = _coconut_sentinel  #352 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #352 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #352 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #352 (line in Coconut source)
                if not _coconut_match_kwargs:  #352 (line in Coconut source)
                    _coconut_match_check_1 = True  #352 (line in Coconut source)
            if _coconut_match_check_1:  #352 (line in Coconut source)
                _coconut_match_check_1 = False  #352 (line in Coconut source)
                if not _coconut_match_check_1:  #352 (line in Coconut source)
                    if _coconut_match_temp_7 == ".":  #352 (line in Coconut source)
                        _coconut_match_check_1 = True  #352 (line in Coconut source)

                if not _coconut_match_check_1:  #352 (line in Coconut source)
                    if _coconut_match_temp_7 == "./":  #352 (line in Coconut source)
                        _coconut_match_check_1 = True  #352 (line in Coconut source)


            if _coconut_match_check_1:  #352 (line in Coconut source)
                done = _coconut_match_set_name_done  #352 (line in Coconut source)

                return done  #352 (line in Coconut source)

        if not _coconut_match_check_1:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #353 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_sentinel  #353 (line in Coconut source)
                done = _coconut_sentinel  #353 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #353 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #353 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #353 (line in Coconut source)
                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                    _coconut_match_check_1 = True  #353 (line in Coconut source)
            if _coconut_match_check_1:  #353 (line in Coconut source)
                _coconut_match_check_1 = False  #353 (line in Coconut source)
                if not _coconut_match_check_1:  #353 (line in Coconut source)
                    if _coconut_match_temp_8 == "..":  #353 (line in Coconut source)
                        _coconut_match_check_1 = True  #353 (line in Coconut source)

                if not _coconut_match_check_1:  #353 (line in Coconut source)
                    if _coconut_match_temp_8 == "../":  #353 (line in Coconut source)
                        _coconut_match_check_1 = True  #353 (line in Coconut source)


            if _coconut_match_check_1:  #353 (line in Coconut source)
                done = _coconut_match_set_name_done  #353 (line in Coconut source)

                return done[:-1]  #353 (line in Coconut source)

        if not _coconut_match_check_1:  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #354 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #354 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_sentinel  #354 (line in Coconut source)
                done = _coconut_sentinel  #354 (line in Coconut source)
                segment = _coconut_sentinel  #354 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("segment" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #354 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("segment")  #354 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_9  #354 (line in Coconut source)
                _coconut_match_set_name_segment = _coconut_match_temp_10  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_1 = True  #354 (line in Coconut source)
            if _coconut_match_check_1:  #354 (line in Coconut source)
                done = _coconut_match_set_name_done  #354 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #354 (line in Coconut source)

                return [*done, segment]  #354 (line in Coconut source)



        if _coconut_match_check_1 is False:  #350 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_segment:', _coconut_match_args, _coconut_match_kwargs)  #350 (line in Coconut source)




def _split_last(p: str) -> (_coconut.typing.Tuple[str, str]):  #357 (line in Coconut source)
    """A path up to its last /, and the name after that."""  #358 (line in Coconut source)
    _coconut_where_end_0 = p.rfind("/") + 1  #360 (line in Coconut source)


    return p[:_coconut_where_end_0], p[_coconut_where_end_0:]  #359 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_last)  #357 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def relativeTo(ref: URI, base: URI) -> URI:  #363 (line in Coconut source)
    """
    relativeTo :: URI -> URI -> URI
    -- the URI that ref is, in a document that came from base
    """  #367 (line in Coconut source)
    absolute = _replaced(ref, uriPath=_without_dots(ref.uriPath))  #368 (line in Coconut source)
    if ref.uriScheme:  #369 (line in Coconut source)
        return absolute  #370 (line in Coconut source)
    if ref.uriAuthority != nothing:  #371 (line in Coconut source)
        return _coconut_tail_call_of(_replaced)(absolute, uriScheme=base.uriScheme)  #372 (line in Coconut source)
    folder, _ = _split_last(base.uriPath)  #373 (line in Coconut source)
    joined = folder or ("/" if base.uriAuthority != nothing and not base.uriPath else "")  #374 (line in Coconut source)
    path_ = ref.uriPath if ref.uriPath.startswith("/") else joined + ref.uriPath if ref.uriPath else base.uriPath  #375 (line in Coconut source)
    query_ = ref.uriQuery or ("" if ref.uriPath else base.uriQuery)  #376 (line in Coconut source)
    return URI(base.uriScheme, base.uriAuthority, _without_dots(path_), query_, ref.uriFragment)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeTo)  #363 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def nonStrictRelativeTo(ref: URI, base: URI) -> URI:  #380 (line in Coconut source)
    """
    nonStrictRelativeTo :: URI -> URI -> URI
    -- relativeTo, but ref is relative even if it has base's scheme, like http:a
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of((relativeTo))((_replaced(ref, uriScheme="") if ref.uriScheme == base.uriScheme else ref), base)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonStrictRelativeTo)  #380 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def relativeFrom(uri: URI, base: URI) -> URI:  #388 (line in Coconut source)
    """
    relativeFrom :: URI -> URI -> URI
    -- a short reference to uri in a document that came from base, so that
    --  (uri `relativeFrom` base) `relativeTo` base is uri
    """  #393 (line in Coconut source)
    if uri.uriScheme != base.uriScheme:  #394 (line in Coconut source)
        return uri  #395 (line in Coconut source)
    if uri.uriAuthority != base.uriAuthority:  #396 (line in Coconut source)
        return _coconut_tail_call_of(_replaced)(uri, uriScheme="")  #397 (line in Coconut source)
    tidy = lambda p: _without_dots(_split_last(p)[0]) + _split_last(p)[1]  #398 (line in Coconut source)
    if uri.uriPath != base.uriPath:  #399 (line in Coconut source)
        return URI("", nothing, _path_from(tidy(uri.uriPath), tidy(base.uriPath)), uri.uriQuery, uri.uriFragment)  #400 (line in Coconut source)
    return URI("", nothing, "", uri.uriQuery if uri.uriQuery != base.uriQuery else "", uri.uriFragment)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeFrom)  #388 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _path_from(p: str, base: str) -> str:  #404 (line in Coconut source)
        """A path relative to another."""  #404 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('0 p, base', {"p": 'str', "base": 'str', "return": 'str'})  #405 (line in Coconut source)
    def _path_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)
        """A path relative to another."""  #404 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #404 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #404 (line in Coconut source)
        if not _coconut_match_check_2:  #407 (line in Coconut source)
            if _coconut_match_args_len == 2:  #407 (line in Coconut source)
                if _coconut_match_args[0] == "":  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_2 = True  #407 (line in Coconut source)
            if _coconut_match_check_2:  #407 (line in Coconut source)

                return "/"  #407 (line in Coconut source)

        if not _coconut_match_check_2:  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #408 (line in Coconut source)
                p = _coconut_sentinel  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #408 (line in Coconut source)
                if _coconut_match_args[1] == "":  #408 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #408 (line in Coconut source)
                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                        _coconut_match_check_2 = True  #408 (line in Coconut source)
            if _coconut_match_check_2:  #408 (line in Coconut source)
                p = _coconut_match_set_name_p  #408 (line in Coconut source)
# (paths with nothing in common, after the / if they're absolute, are kept)
                return p  #408 (line in Coconut source)


        if not _coconut_match_check_2:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #410 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #410 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_sentinel  #410 (line in Coconut source)
                p = _coconut_sentinel  #410 (line in Coconut source)
                base = _coconut_sentinel  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #410 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #410 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #410 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_12  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_2 = True  #410 (line in Coconut source)
            if _coconut_match_check_2:  #410 (line in Coconut source)
                p = _coconut_match_set_name_p  #410 (line in Coconut source)
                base = _coconut_match_set_name_base  #410 (line in Coconut source)
                if _segments(p)[:1 + p.startswith("/")] != _segments(base)[:1 + p.startswith("/")]:  #410 (line in Coconut source)

                    return p  #410 (line in Coconut source)
                else:  #410 (line in Coconut source)
                    _coconut_match_check_2 = False  #410 (line in Coconut source)

        if not _coconut_match_check_2:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #411 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #411 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_sentinel  #411 (line in Coconut source)
                p = _coconut_sentinel  #411 (line in Coconut source)
                base = _coconut_sentinel  #411 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #411 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #411 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #411 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_14  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_2 = True  #411 (line in Coconut source)
            if _coconut_match_check_2:  #411 (line in Coconut source)
                p = _coconut_match_set_name_p  #411 (line in Coconut source)
                base = _coconut_match_set_name_base  #411 (line in Coconut source)

                return _coconut_tail_call_of(_name_from)(_split_last(p), _split_last(base))  #411 (line in Coconut source)



        if _coconut_match_check_2 is False:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _path_from:', _coconut_match_args, _coconut_match_kwargs)  #404 (line in Coconut source)




@_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #414 (line in Coconut source)
def _name_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #414 (line in Coconut source)
    _coconut_match_check_3 = False  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        _coconut_match_set_name_folder = _coconut_sentinel  #414 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #414 (line in Coconut source)
        _coconut_match_set_name_base_folder = _coconut_sentinel  #414 (line in Coconut source)
        _coconut_match_set_name_base_name = _coconut_sentinel  #414 (line in Coconut source)
        folder = _coconut_sentinel  #414 (line in Coconut source)
        name = _coconut_sentinel  #414 (line in Coconut source)
        base_folder = _coconut_sentinel  #414 (line in Coconut source)
        base_name = _coconut_sentinel  #414 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #414 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #414 (line in Coconut source)
    if _coconut_match_args_len == 2:  #414 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_args[0]  #414 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_args[1]  #414 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #414 (line in Coconut source)
            _coconut_match_set_name_folder = _coconut_match_temp_15[0]  #414 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_15[1]  #414 (line in Coconut source)
            _coconut_match_set_name_base_folder = _coconut_match_temp_16[0]  #414 (line in Coconut source)
            _coconut_match_set_name_base_name = _coconut_match_temp_16[1]  #414 (line in Coconut source)
            if not _coconut_match_kwargs:  #414 (line in Coconut source)
                _coconut_match_check_3 = True  #414 (line in Coconut source)
    if _coconut_match_check_3:  #414 (line in Coconut source)
        folder = _coconut_match_set_name_folder  #414 (line in Coconut source)
        name = _coconut_match_set_name_name  #414 (line in Coconut source)
        base_folder = _coconut_match_set_name_base_folder  #414 (line in Coconut source)
        base_name = _coconut_match_set_name_base_name  #414 (line in Coconut source)
    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #414 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _name_from((folder, name), (base_folder, base_name)) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #414 (line in Coconut source)
    if _coconut_match_check_3 is False:  #414 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _name_from((folder, name), (base_folder, base_name)) =', _coconut_match_args, _coconut_match_kwargs)  #414 (line in Coconut source)

    _coconut_where_ours_0, _coconut_where_theirs_0 = _segments(folder), _segments(base_folder)  #416 (line in Coconut source)
    if TYPE_CHECKING:  #417 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(a == b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #417 (line in Coconut source)
    else:  #417 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #417 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #417 (line in Coconut source)
            _coconut_match_check_4 = False  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #417 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #417 (line in Coconut source)
                a = _coconut_sentinel  #417 (line in Coconut source)
                b = _coconut_sentinel  #417 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #417 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #417 (line in Coconut source)
            if _coconut_match_args_len == 1:  #417 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #417 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #417 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_17[0]  #417 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_17[1]  #417 (line in Coconut source)
                    if not _coconut_match_kwargs:  #417 (line in Coconut source)
                        _coconut_match_check_4 = True  #417 (line in Coconut source)
            if _coconut_match_check_4:  #417 (line in Coconut source)
                a = _coconut_match_set_name_a  #417 (line in Coconut source)
                b = _coconut_match_set_name_b  #417 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #417 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'shared = len([*takewhile((def ((a, b)) => a == b), zip(ours, theirs))])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #417 (line in Coconut source)
            if _coconut_match_check_4 is False:  #417 (line in Coconut source)
                raise _coconut_FunctionMatchError('shared = len([*takewhile((def ((a, b)) => a == b), zip(ours, theirs))])', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)
            return a == b  #417 (line in Coconut source)

    _coconut_where_shared_0 = len([*takewhile((((lambda _coconut_lambda_arg_0: ([(a == b) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(_coconut_where_ours_0, _coconut_where_theirs_0)),])  #417 (line in Coconut source)
    _coconut_where_up_0 = "../" * (len(_coconut_where_theirs_0) - _coconut_where_shared_0) + "".join(_coconut_where_ours_0[_coconut_where_shared_0:])  #418 (line in Coconut source)


    return _coconut_where_up_0 + name if _coconut_where_up_0 else "" if name == base_name else "./" + name if not name or ":" in name else name  #415 (line in Coconut source)

if TYPE_CHECKING:  #414 (line in Coconut source)
    @_coconut_match_signature(_name_from)  # type: ignore  #414 (line in Coconut source)
    def _name_from(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #414 (line in Coconut source)


def pathSegments(uri: URI) -> _coconut.typing.Sequence[str]:  #421 (line in Coconut source)
    """
    pathSegments :: URI -> [String]
    -- e.g. ["a", "b"] for the path /a/b
    """  #425 (line in Coconut source)
    return [segment.removesuffix("/") for segment in _segments(uri.uriPath.removeprefix("/"))]  #426 (line in Coconut source)


# Normalization:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathSegments)  #421 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def normalizeCase(s: str) -> str:  #432 (line in Coconut source)
    """
    normalizeCase :: String -> String
    -- the scheme in lower case, and the digits of escapes in upper case
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(_escape, lambda m: m[0].upper(), re.sub("^[A-Za-z0-9+.-]*:", lambda m: m[0].lower(), s))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeCase)  #432 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def normalizeEscape(s: str) -> str:  #440 (line in Coconut source)
    """
    normalizeEscape :: String -> String
    -- without escapes for unreserved characters
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(_escape, lambda m: unEscapeString(m[0]) if isUnreserved(unEscapeString(m[0])) else m[0], s)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeEscape)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def normalizePathSegments(s: str) -> str:  #448 (line in Coconut source)
    """
    normalizePathSegments :: String -> String
    -- without . and .. segments
    """  #452 (line in Coconut source)
    _coconut_case_match_to_1 = parseURI(s)  #453 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #454 (line in Coconut source)
    if TYPE_CHECKING:  #454 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #454 (line in Coconut source)
        uri = _coconut_sentinel  #454 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #454 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #454 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_18[0]  #454 (line in Coconut source)
            _coconut_case_match_check_1 = True  #454 (line in Coconut source)
    if _coconut_case_match_check_1:  #454 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #454 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #454 (line in Coconut source)
        return _coconut_tail_call_of(uriToString(_without_password, _replaced(uri, uriPath=_without_dots(uri.uriPath))))("")  #454 (line in Coconut source)
    return s  #455 (line in Coconut source)


# Deprecated, as in Haskell:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizePathSegments)  #448 (line in Coconut source)


parseabsoluteURI = parseAbsoluteURI  #461 (line in Coconut source)
reserved = isReserved  #462 (line in Coconut source)
unreserved = isUnreserved  #463 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def escapeString(s: str, keep: _coconut.typing.Callable[[str], bool]) -> str:  #466 (line in Coconut source)
    """
    escapeString :: String -> (Char -> Bool) -> String
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(escapeURIString)(keep, s)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeString)  #466 (line in Coconut source)


def scheme(uri: URI) -> str:  #473 (line in Coconut source)
    """
    scheme :: URI -> String
    -- without the :
    """  #477 (line in Coconut source)
    return uri.uriScheme[:-1]  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scheme)  #473 (line in Coconut source)


def authority(uri: URI) -> str:  #481 (line in Coconut source)
    """
    authority :: URI -> String
    -- without the //
    """  #485 (line in Coconut source)
    return uriAuthToString(ident, uri.uriAuthority)("")[2:]  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(authority)  #481 (line in Coconut source)


def path(uri: URI) -> str:  #489 (line in Coconut source)
    """
    path :: URI -> String
    """  #492 (line in Coconut source)
    return uri.uriPath  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #489 (line in Coconut source)


def query(uri: URI) -> str:  #496 (line in Coconut source)
    """
    query :: URI -> String
    -- without the ?
    """  #500 (line in Coconut source)
    return uri.uriQuery[1:]  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #496 (line in Coconut source)


def fragment(uri: URI) -> str:  #504 (line in Coconut source)
    """
    fragment :: URI -> String
    -- without the #
    """  #508 (line in Coconut source)
    return uri.uriFragment[1:]  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fragment)  #504 (line in Coconut source)


__all__ = [  #512 (line in Coconut source)
    "authority",  #513 (line in Coconut source)
    "URIAuth",  #514 (line in Coconut source)
    "URI",  #515 (line in Coconut source)
    "nullURI",  #516 (line in Coconut source)
    "nullURIAuth",  #517 (line in Coconut source)
    "parseURIReference",  #518 (line in Coconut source)
    "parseURI",  #519 (line in Coconut source)
    "parseRelativeReference",  #520 (line in Coconut source)
    "parseAbsoluteURI",  #521 (line in Coconut source)
    "isURI",  #522 (line in Coconut source)
    "isURIReference",  #523 (line in Coconut source)
    "isRelativeReference",  #524 (line in Coconut source)
    "isAbsoluteURI",  #525 (line in Coconut source)
    "isIPv4address",  #526 (line in Coconut source)
    "isIPv6address",  #527 (line in Coconut source)
    "uriIsAbsolute",  #528 (line in Coconut source)
    "uriIsRelative",  #529 (line in Coconut source)
    "uriToString",  #530 (line in Coconut source)
    "uriAuthToString",  #531 (line in Coconut source)
    "rectifyAuth",  #532 (line in Coconut source)
    "rectify",  #533 (line in Coconut source)
    "isReserved",  #534 (line in Coconut source)
    "isUnreserved",  #535 (line in Coconut source)
    "isAllowedInURI",  #536 (line in Coconut source)
    "isUnescapedInURI",  #537 (line in Coconut source)
    "isUnescapedInURIComponent",  #538 (line in Coconut source)
    "escapeURIChar",  #539 (line in Coconut source)
    "escapeURIString",  #540 (line in Coconut source)
    "unEscapeString",  #541 (line in Coconut source)
    "relativeTo",  #542 (line in Coconut source)
    "nonStrictRelativeTo",  #543 (line in Coconut source)
    "relativeFrom",  #544 (line in Coconut source)
    "pathSegments",  #545 (line in Coconut source)
    "normalizeCase",  #546 (line in Coconut source)
    "normalizeEscape",  #547 (line in Coconut source)
    "normalizePathSegments",  #548 (line in Coconut source)
    "parseabsoluteURI",  #549 (line in Coconut source)
    "reserved",  #550 (line in Coconut source)
    "unreserved",  #551 (line in Coconut source)
    "escapeString",  #552 (line in Coconut source)
    "scheme",  #553 (line in Coconut source)
    "path",  #554 (line in Coconut source)
    "query",  #555 (line in Coconut source)
    "fragment"]  #556 (line in Coconut source)
