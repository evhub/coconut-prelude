#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88112d50

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Web/Cookie.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Cookie (the cookie package): reading and writing the Cookie and Set-Cookie
headers of HTTP.

    parseCookies(b"a=1; b=2") == [(b"a", b"1"), (b"b", b"2")]

    session = defaultSetCookie._replace(setCookieName=b"id", setCookieValue=b"42", setCookieHttpOnly=True)
    renderSetCookieBS(session) == b"id=42; HttpOnly"
    parseSetCookie(b"id=42; HttpOnly") == session
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import re  #12 (line in Coconut source)

from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #16 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #16 (line in Coconut source)
from prelude.Data.List import lookup  #17 (line in Coconut source)
from prelude.Data.Maybe import isJust  #18 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #19 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #20 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #21 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #21 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  #21 (line in Coconut source)


#: type Cookies = [(ByteString, ByteString)]
if TYPE_CHECKING:  #25 (line in Coconut source)
    Cookies = _coconut.TypeAliasType("Cookies", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Cookies = _coconut_type_alias('Cookies', '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]', _coconut.globals())  #25 (line in Coconut source)

#: type CookiesText = [(Text, Text)]
if TYPE_CHECKING:  #27 (line in Coconut source)
    CookiesText = _coconut.TypeAliasType("CookiesText", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    CookiesText = _coconut_type_alias('CookiesText', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', _coconut.globals())  #27 (line in Coconut source)



# Cookie:


def _split_pair(s: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #33 (line in Coconut source)
    """The name (after any spaces) and value of name=value, or of a name alone."""  #34 (line in Coconut source)
    _coconut_where_name_0, _coconut_where__equals_0, _coconut_where_value_0 = s.partition(b"=")  #36 (line in Coconut source)


    return (_coconut_where_name_0.lstrip(b" "), _coconut_where_value_0)  #35 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_pair)  #33 (line in Coconut source)


def _unquoted(s: bytes) -> bytes:  #39 (line in Coconut source)
    return s[1:-1] if len(s) >= 2 and s[:1] == b'"' == s[-1:] else s  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unquoted)  #39 (line in Coconut source)


def _without_last(s: bytes) -> bytes:  #42 (line in Coconut source)
    return s[:-1] if s.endswith(b";") else s  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_last)  #42 (line in Coconut source)


def parseCookies(header: bytes) -> Cookies:  #45 (line in Coconut source)
    """
    parseCookies :: ByteString -> Cookies
    -- from the value of a Cookie header
    """  #49 (line in Coconut source)
    return [(name, _unquoted(value)) for name, value in map(_split_pair, _without_last(header).split(b";"))] if header else []  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCookies)  #45 (line in Coconut source)


def parseCookiesText(header: bytes) -> CookiesText:  #53 (line in Coconut source)
    """
    parseCookiesText :: ByteString -> CookiesText
    """  #56 (line in Coconut source)
    return [(name.decode("utf-8", "replace"), value.decode("utf-8", "replace")) for name, value in parseCookies(header)]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCookiesText)  #53 (line in Coconut source)


def renderCookiesBS(cookies: Cookies) -> bytes:  #60 (line in Coconut source)
    """
    renderCookiesBS :: Cookies -> ByteString
    """  #63 (line in Coconut source)
    return b";".join((name + b"=" + value for name, value in cookies))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCookiesBS)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def renderCookies(cookies: Cookies) -> Builder:  #67 (line in Coconut source)
    """
    renderCookies :: Cookies -> Builder
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(  #71 (line in Coconut source)
        (renderCookiesBS)(cookies))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCookies)  #67 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def renderCookiesText(cookies: CookiesText) -> Builder:  #78 (line in Coconut source)
    """
    renderCookiesText :: CookiesText -> Builder
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(renderCookies)([(name.encode(), value.encode()) for name, value in cookies])  #82 (line in Coconut source)


# Set-Cookie:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCookiesText)  #78 (line in Coconut source)


class _coconut_union_SameSiteOption(_coconut.union_base):  #88 (line in Coconut source)
    """
    data SameSiteOption = Lax | Strict | None
    -- exported, as in Haskell, only as sameSiteLax, sameSiteStrict, and
    --  sameSiteNone
    """  #93 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lax], _coconut.typing.Type[Strict], _coconut.typing.Type[NoRestriction]], ...]]'  #88 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SameSiteOption]]'  #88 (line in Coconut source)
    else:  #88 (line in Coconut source)
        _coconut_union_variants = ('Lax', 'Strict', 'NoRestriction')  #88 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SameSiteOption'))(_coconut_union_SameSiteOption)  #88 (line in Coconut source)
class Lax(_coconut_union_SameSiteOption, _coconut.collections.namedtuple("Lax", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)

class Strict(_coconut_union_SameSiteOption, _coconut.collections.namedtuple("Strict", ()), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

class NoRestriction(_coconut_union_SameSiteOption, _coconut.collections.namedtuple("NoRestriction", ()), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ()  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)



if TYPE_CHECKING:  #88 (line in Coconut source)
    SameSiteOption = Lax | Strict | NoRestriction  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _coconut_union_SameSiteOption.__union_variants__ = (Lax, Strict, NoRestriction)  #88 (line in Coconut source)
    _coconut_union_SameSiteOption.__union__ = _coconut_union_SameSiteOption  #88 (line in Coconut source)
    SameSiteOption = _coconut_union_SameSiteOption  #88 (line in Coconut source)

sameSiteLax: SameSiteOption = Lax()  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
sameSiteStrict: SameSiteOption = Strict()  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
sameSiteNone: SameSiteOption = NoRestriction()  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

_SAME_SITE: frozendict[bytes, SameSiteOption] = frozendict({  #103 (line in Coconut source)
    b"Lax": sameSiteLax,  #104 (line in Coconut source)
    b"Strict": sameSiteStrict,  #105 (line in Coconut source)
    b"None": sameSiteNone})  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


class SetCookie(_coconut.typing.NamedTuple("SetCookie", [("setCookieName", 'bytes'), ("setCookieValue", 'bytes'), ("setCookiePath", 'Maybe[bytes]'), ("setCookieExpires", 'Maybe[UTCTime]'), ("setCookieMaxAge", 'Maybe[DiffTime]'), ("setCookieDomain", 'Maybe[bytes]'), ("setCookieHttpOnly", 'bool'), ("setCookieSecure", 'bool'), ("setCookieSameSite", 'Maybe[SameSiteOption]')])):  #110 (line in Coconut source)
    """
    data SetCookie = SetCookie {setCookieName :: ByteString, setCookieValue :: ByteString, ...}
    -- a cookie for a client to keep: until setCookieExpires, or for
    --  setCookieMaxAge, or else until the browser's closed
    """  #125 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('setCookieName', 'setCookieValue', 'setCookiePath', 'setCookieExpires', 'setCookieMaxAge', 'setCookieDomain', 'setCookieHttpOnly', 'setCookieSecure', 'setCookieSameSite')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        setCookieName: bytes  #110 (line in Coconut source)
        setCookieValue: bytes  #110 (line in Coconut source)
        setCookiePath: Maybe[bytes]  #110 (line in Coconut source)
        setCookieExpires: Maybe[UTCTime]  #110 (line in Coconut source)
        setCookieMaxAge: Maybe[DiffTime]  #110 (line in Coconut source)
        setCookieDomain: Maybe[bytes]  #110 (line in Coconut source)
        setCookieHttpOnly: bool  #110 (line in Coconut source)
        setCookieSecure: bool  #110 (line in Coconut source)
        setCookieSameSite: Maybe[SameSiteOption]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setCookieName, setCookieValue, setCookiePath, setCookieExpires, setCookieMaxAge, setCookieDomain, setCookieHttpOnly, setCookieSecure, setCookieSameSite,) = _coconut.data_field_getters(9)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    def __new__(cls,  #110 (line in Coconut source)
        setCookieName: bytes=b"name",  #111 (line in Coconut source)
        setCookieValue: bytes=b"value",  #112 (line in Coconut source)
        setCookiePath: Maybe[bytes]=nothing,  #113 (line in Coconut source)
        setCookieExpires: Maybe[UTCTime]=nothing,  #114 (line in Coconut source)
        setCookieMaxAge: Maybe[DiffTime]=nothing,  #115 (line in Coconut source)
        setCookieDomain: Maybe[bytes]=nothing,  #116 (line in Coconut source)
        setCookieHttpOnly: bool=False,  #117 (line in Coconut source)
        setCookieSecure: bool=False,  #118 (line in Coconut source)
        setCookieSameSite: Maybe[SameSiteOption]=nothing):  #119 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (setCookieName, setCookieValue, setCookiePath, setCookieExpires, setCookieMaxAge, setCookieDomain, setCookieHttpOnly, setCookieSecure, setCookieSameSite))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #110 (line in Coconut source)
        _field_defaults = {"setCookieName": __new__.__defaults__[0], "setCookieValue": __new__.__defaults__[1], "setCookiePath": __new__.__defaults__[2], "setCookieExpires": __new__.__defaults__[3], "setCookieMaxAge": __new__.__defaults__[4], "setCookieDomain": __new__.__defaults__[5], "setCookieHttpOnly": __new__.__defaults__[6], "setCookieSecure": __new__.__defaults__[7], "setCookieSameSite": __new__.__defaults__[8]}  #110 (line in Coconut source)
    __record_syntax__ = True  #126 (line in Coconut source)


#: defaultSetCookie :: SetCookie
#: -- (also what SetCookie() makes)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setCookieName', 'setCookieValue', 'setCookiePath', 'setCookieExpires', 'setCookieMaxAge', 'setCookieDomain', 'setCookieHttpOnly', 'setCookieSecure', 'setCookieSameSite'))  #126 (line in Coconut source)

defaultSetCookie: SetCookie = SetCookie()  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)

#: expiresFormat :: String
expiresFormat: str = "%a, %d-%b-%Y %X GMT"  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def formatCookieExpires(t: UTCTime) -> bytes:  #137 (line in Coconut source)
    """
    formatCookieExpires :: UTCTime -> ByteString
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(formatTime(defaultTimeLocale, expiresFormat, t).encode)()  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatCookieExpires)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _full_year(t: UTCTime) -> UTCTime:  #144 (line in Coconut source)
    """The time, whose year might only have had two digits."""  #145 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_month_0, _coconut_where_day_0 = toGregorian(t.utctDay)  #147 (line in Coconut source)
    _coconut_where_century_0 = 1900 if 70 <= _coconut_where_year_0 <= 99 else 2000 if 0 <= _coconut_where_year_0 <= 69 else 0  #148 (line in Coconut source)


    return _coconut_tail_call_of(UTCTime)(fromGregorian(_coconut_where_year_0 + _coconut_where_century_0, _coconut_where_month_0, _coconut_where_day_0), t.utctDayTime)  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_full_year)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def parseCookieExpires(s: bytes) -> Maybe[UTCTime]:  #151 (line in Coconut source)
    """
    parseCookieExpires :: ByteString -> Maybe UTCTime
    -- with spaces or dashes in the date, as servers send both
    """  #155 (line in Coconut source)
    _coconut_where_dashed_0 = re.sub(r"(\d+) (\w+) (\d+)", r"\1-\2-\3", s.decode("latin-1"), count=1)  #157 (line in Coconut source)
    _coconut_where_parsed_0: Maybe[UTCTime] = asTypeOf(parseTimeM(UTCTime, True, defaultTimeLocale, expiresFormat, _coconut_where_dashed_0), nothing)  #158 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(_full_year, _coconut_where_parsed_0)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCookieExpires)  #151 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _parse_max_age(s: bytes) -> Maybe[DiffTime]:  #161 (line in Coconut source)
    if s.isdigit():  #161 (line in Coconut source)
        return _coconut_tail_call_of(Just)(secondsToDiffTime(int(s)))  #161 (line in Coconut source)
    return nothing  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_max_age)  #161 (line in Coconut source)


def renderSetCookieBS(cookie: SetCookie) -> bytes:  #164 (line in Coconut source)
    """
    renderSetCookieBS :: SetCookie -> ByteString
    -- the value of a Set-Cookie header
    """  #168 (line in Coconut source)
    return b"".join((  #169 (line in Coconut source)
        cookie.setCookieName, b"=", cookie.setCookieValue,  #170 (line in Coconut source)
        maybe(b"", (_coconut_left_section(_coconut.operator.add, b"; Path=")), cookie.setCookiePath),  #171 (line in Coconut source)
        maybe(b"", _coconut_base_compose(formatCookieExpires, ((_coconut_left_section(_coconut.operator.add, b"; Expires=")), 0, False)), cookie.setCookieExpires),  #172 (line in Coconut source)
        maybe(b"", lambda t: b"; Max-Age=%d" % int(t.seconds() // 1), cookie.setCookieMaxAge),  #173 (line in Coconut source)
        maybe(b"", (_coconut_left_section(_coconut.operator.add, b"; Domain=")), cookie.setCookieDomain),  #174 (line in Coconut source)
        b"; HttpOnly" if cookie.setCookieHttpOnly else b"",  #175 (line in Coconut source)
        b"; Secure" if cookie.setCookieSecure else b"",  #176 (line in Coconut source)
        maybe(b"", lambda option: b"; SameSite=" + _same_site_name(option), cookie.setCookieSameSite)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSetCookieBS)  #164 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    def _same_site_name(option: SameSiteOption) -> bytes:  #181 (line in Coconut source)

        if _coconut.isinstance(option, Lax):  #183 (line in Coconut source)
            return b"Lax"  #183 (line in Coconut source)
        if _coconut.isinstance(option, Strict):  #184 (line in Coconut source)
            return b"Strict"  #184 (line in Coconut source)
        if _coconut.isinstance(option, NoRestriction):  #185 (line in Coconut source)
            return b"None"  #185 (line in Coconut source)


        raise _coconut.NotImplementedError  #181 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(option: SameSiteOption) -> None:  #181 (line in Coconut source)
        if _coconut.isinstance(option, Lax) or _coconut.isinstance(option, Strict) or _coconut.isinstance(option, NoRestriction):  #181 (line in Coconut source)
            pass  #181 (line in Coconut source)
        else:  #181 (line in Coconut source)
            _coconut.match_must_be_total(option)  #181 (line in Coconut source)

else:  #181 (line in Coconut source)
    @_coconut_match_params('1 option', {"option": 'SameSiteOption', "return": 'bytes'})  #181 (line in Coconut source)
    def _same_site_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not _coconut_match_check_0:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Lax):  #183 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Lax and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Lax, 'Lax', 0)  #183 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)

                return b"Lax"  #183 (line in Coconut source)

        if not _coconut_match_check_0:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Strict):  #184 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Strict and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Strict, 'Strict', 0)  #184 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)

                return b"Strict"  #184 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoRestriction):  #185 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NoRestriction and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, NoRestriction, 'NoRestriction', 0)  #185 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)

                return b"None"  #185 (line in Coconut source)



        if _coconut_match_check_0 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same_site_name:', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




@_coconut_tco  #188 (line in Coconut source)
def renderSetCookie(cookie: SetCookie) -> Builder:  #188 (line in Coconut source)
    """
    renderSetCookie :: SetCookie -> Builder
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(  #192 (line in Coconut source)
        (renderSetCookieBS)(cookie))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSetCookie)  #188 (line in Coconut source)


def parseSetCookie(header: bytes) -> SetCookie:  #199 (line in Coconut source)
    """
    parseSetCookie :: ByteString -> SetCookie
    -- leaving out whatever isn't understood
    """  #203 (line in Coconut source)
    (_coconut_where_name_1, _coconut_where_value_1), *_coconut_where_pairs_0 = (  #215 (line in Coconut source)
        (list)(  #218 (line in Coconut source)
        (map)(_split_pair,  #217 (line in Coconut source)
        header.split(b";"))))  #216 (line in Coconut source)
    _coconut_where_flags_0 = [(flag.lower(), setting) for flag, setting in _coconut_where_pairs_0]  #220 (line in Coconut source)


    return SetCookie(  #204 (line in Coconut source)
        setCookieName=_coconut_where_name_1,  #205 (line in Coconut source)
        setCookieValue=_unquoted(_coconut_where_value_1),  #206 (line in Coconut source)
        setCookiePath=lookup(b"path", _coconut_where_flags_0),  #207 (line in Coconut source)
        setCookieExpires=(bind)(lookup(b"expires", _coconut_where_flags_0), parseCookieExpires),  #208 (line in Coconut source)
        setCookieMaxAge=(bind)(lookup(b"max-age", _coconut_where_flags_0), _parse_max_age),  #209 (line in Coconut source)
        setCookieDomain=lookup(b"domain", _coconut_where_flags_0),  #210 (line in Coconut source)
        setCookieHttpOnly=(isJust)(lookup(b"httponly", _coconut_where_flags_0)),  #211 (line in Coconut source)
        setCookieSecure=(isJust)(lookup(b"secure", _coconut_where_flags_0)),  #212 (line in Coconut source)
        setCookieSameSite=(bind)(lookup(b"samesite", _coconut_where_flags_0), (lambda option: lookup(option, list(_SAME_SITE.items())))))  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSetCookie)  #199 (line in Coconut source)


__all__ = [  #223 (line in Coconut source)
    "Cookies",  #224 (line in Coconut source)
    "CookiesText",  #225 (line in Coconut source)
    "parseCookies",  #226 (line in Coconut source)
    "parseCookiesText",  #227 (line in Coconut source)
    "renderCookiesBS",  #228 (line in Coconut source)
    "renderCookies",  #229 (line in Coconut source)
    "renderCookiesText",  #230 (line in Coconut source)
    "SameSiteOption",  #231 (line in Coconut source)
    "sameSiteLax",  #232 (line in Coconut source)
    "sameSiteStrict",  #233 (line in Coconut source)
    "sameSiteNone",  #234 (line in Coconut source)
    "SetCookie",  #235 (line in Coconut source)
    "defaultSetCookie",  #236 (line in Coconut source)
    "expiresFormat",  #237 (line in Coconut source)
    "formatCookieExpires",  #238 (line in Coconut source)
    "parseCookieExpires",  #239 (line in Coconut source)
    "renderSetCookieBS",  #240 (line in Coconut source)
    "renderSetCookie",  #241 (line in Coconut source)
    "parseSetCookie"]  #242 (line in Coconut source)
