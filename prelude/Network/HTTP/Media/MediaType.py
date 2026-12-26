#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8aef720

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/HTTP/Media/MediaType.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Media.MediaType: media types, such as text/html; charset=utf-8.

    html = mediaType("text/html; charset=utf-8")
    html.mainType == mk(b"text")
    html `getParameter` b"charset" == Just(mk(b"utf-8"))

Haskell's operators are functions here: (//) is mkMediaType, (/:) is
addParameter, (/?) is hasParameter, and (/.) is getParameter.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #15 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #16 (line in Coconut source)

#: type Parameters = Map (CI ByteString) (CI ByteString)
if TYPE_CHECKING:  #19 (line in Coconut source)
    Parameters = _coconut.TypeAliasType("Parameters", 'T.Mapping[CI[bytes], CI[bytes]]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Parameters = _coconut_type_alias('Parameters', 'T.Mapping[CI[bytes], CI[bytes]]', _coconut.globals())  #19 (line in Coconut source)


_allowed = frozenset(  #21 (line in Coconut source)
    b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!#$&.+-^_")  #22 (line in Coconut source)
_star = mk(b"*")  #24 (line in Coconut source)


class MediaType(_coconut.NamedTuple("MediaType", [("mainType", 'CI[bytes]'), ("subType", 'CI[bytes]'), ("parameters", 'Parameters')])):  #27 (line in Coconut source)
    """
    data MediaType = MediaType {mainType :: CI ByteString, subType :: CI ByteString, parameters :: Parameters}
    """  #34 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('mainType', 'subType', 'parameters')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        mainType: CI[bytes]  #27 (line in Coconut source)
        subType: CI[bytes]  #27 (line in Coconut source)
        parameters: Parameters  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mainType, subType, parameters,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    def __new__(cls,  #27 (line in Coconut source)
        mainType: CI[bytes],  #28 (line in Coconut source)
        subType: CI[bytes],  #29 (line in Coconut source)
        parameters: Parameters=frozendict()):  #30 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mainType, subType, parameters))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #27 (line in Coconut source)
        _field_defaults = {"parameters": __new__.__defaults__[0]}  #27 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __show__(self) -> str:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self.__renderHeader__().decode)("latin-1")  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __repr__(self) -> str:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #38 (line in Coconut source)


    def __renderHeader__(self) -> bytes:  #40 (line in Coconut source)
        return self.mainType.original + b"/" + self.subType.original + b"".join(  #41 (line in Coconut source)
            (b";" + key.original + b"=" + value.original  #42 (line in Coconut source)
            for key, value in self.parameters.items()))  #43 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __fromString__(s: str) -> MediaType:  #47 (line in Coconut source)
        return _coconut_tail_call_of(mediaType)(s)  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __hasExtensionParameters__() -> bool:  #50 (line in Coconut source)
        return True  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __parseAccept__(s: bytes) -> Maybe[MediaType]:  #53 (line in Coconut source)
        whole, *params = [part.strip(b" \t") for part in s.split(b";")]  #54 (line in Coconut source)
        main, _, sub = whole.partition(b"/")  #55 (line in Coconut source)
        pairs = [param.partition(b"=") for param in params]  #56 (line in Coconut source)
        if (  #57 (line in Coconut source)
            not main  #58 (line in Coconut source)
            or not sub  #59 (line in Coconut source)
            or (main == b"*" and sub != b"*")  #60 (line in Coconut source)
            or not all((eq for _, eq, _ in pairs))):  #61 (line in Coconut source)
            return nothing  #63 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #64 (line in Coconut source)
            MediaType(  #65 (line in Coconut source)
                mk(main),  #66 (line in Coconut source)
                mk(sub),  #67 (line in Coconut source)
                frozendict(((mk(key), mk(value)) for key, _, value in pairs))))  #68 (line in Coconut source)


    def __matches__(self, other: MediaType, /) -> bool:  #72 (line in Coconut source)
        _coconut_where_params_0 = not other.parameters or self.parameters == other.parameters  #80 (line in Coconut source)

        return _coconut_where_params_0 and (  #73 (line in Coconut source)
            other.mainType == _star  #74 (line in Coconut source)
            or (  #75 (line in Coconut source)
                other.mainType == self.mainType  #76 (line in Coconut source)
                and (other.subType == _star or other.subType == self.subType)))  #77 (line in Coconut source)


    def __moreSpecificThan__(self, other: MediaType, /) -> bool:  #82 (line in Coconut source)
        _coconut_where_any_other_0 = other.mainType == _star  #90 (line in Coconut source)
        _coconut_where_sub_other_0 = other.subType == _star  #91 (line in Coconut source)
        _coconut_where_params_1 = bool(self.parameters) and not other.parameters  #92 (line in Coconut source)


        return self.__matches__(other) and (  #83 (line in Coconut source)
            (self.mainType == _star and _coconut_where_any_other_0 and _coconut_where_params_1)  #84 (line in Coconut source)
            or (self.subType == _star and (_coconut_where_any_other_0 or (_coconut_where_sub_other_0 and _coconut_where_params_1))) or _coconut_where_any_other_0 or _coconut_where_sub_other_0 or _coconut_where_params_1)  #85 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mainType', 'subType', 'parameters'))  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _valid(s: _coconut.typing.Union[bytes, str]) -> CI[bytes]:  #95 (line in Coconut source)
    part = _to_bytes(s)  #96 (line in Coconut source)
    if not part or not set(part) <= _allowed:  #97 (line in Coconut source)
        raise ValueError(f"Invalid token for a media type: {part!r}")  #98 (line in Coconut source)
    return _coconut_tail_call_of(mk)(part)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid)  #95 (line in Coconut source)


def mkMediaType(main: _coconut.typing.Union[bytes, str], sub: _coconut.typing.Union[bytes, str]) -> MediaType:  #102 (line in Coconut source)
    """
    (//) :: ByteString -> ByteString -> MediaType
    -- mkMediaType("text", "html"), or a ValueError if they couldn't be a type
    """  #106 (line in Coconut source)
    return MediaType(_star, _star) if main in ("*", b"*") and sub in ("*", b"*") else MediaType(  #107 (line in Coconut source)
        _valid(main), _star if sub in ("*", b"*") else _valid(sub))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMediaType)  #102 (line in Coconut source)


def mediaType(s: str) -> MediaType:  #112 (line in Coconut source)
    """
    fromString :: String -> MediaType
    -- for a literal: mediaType("text/html; charset=utf-8"), or a ValueError
    --  if it isn't one
    """  #117 (line in Coconut source)
    _coconut_case_match_to_0 = MediaType.__parseAccept__(s.encode())  #118 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #119 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #119 (line in Coconut source)
        found = _coconut_sentinel  #119 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #119 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #119 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
    if _coconut_case_match_check_0:  #119 (line in Coconut source)
        found = _coconut_match_set_name_found  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
        return found  #120 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #121 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #121 (line in Coconut source)
                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
            raise ValueError(f"Invalid media type literal {s}")  #122 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #118 (line in Coconut source)
                _coconut.match_already_handled()  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #118 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mediaType)  #112 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def addParameter(media: MediaType, key: _coconut.typing.Union[bytes, str], value: _coconut.typing.Union[bytes, str]) -> MediaType:  #125 (line in Coconut source)
    """
    (/:) :: MediaType -> (ByteString, ByteString) -> MediaType
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(media._replace)(  #129 (line in Coconut source)
        parameters=frozendict({**media.parameters, _valid(key): mk(_to_bytes(value))}))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addParameter)  #125 (line in Coconut source)


def hasParameter(media: MediaType, key: _coconut.typing.Union[bytes, str]) -> bool:  #134 (line in Coconut source)
    """
    (/?) :: MediaType -> ByteString -> Bool
    """  #137 (line in Coconut source)
    return mk(_to_bytes(key)) in media.parameters  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasParameter)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def getParameter(media: MediaType, key: _coconut.typing.Union[bytes, str]) -> Maybe[CI[bytes]]:  #141 (line in Coconut source)
    """
    (/.) :: MediaType -> ByteString -> Maybe (CI ByteString)
    """  #144 (line in Coconut source)
    _coconut_where_name_0 = mk(_to_bytes(key))  #146 (line in Coconut source)


    if _coconut_where_name_0 in media.parameters:  #145 (line in Coconut source)
        return _coconut_tail_call_of(Just)(media.parameters[_coconut_where_name_0])  #145 (line in Coconut source)
    return nothing  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getParameter)  #141 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "addParameter",  #150 (line in Coconut source)
    "MediaType",  #151 (line in Coconut source)
    "mkMediaType",  #152 (line in Coconut source)
    "mediaType",  #153 (line in Coconut source)
    "hasParameter",  #154 (line in Coconut source)
    "getParameter",  #155 (line in Coconut source)
    "Parameters"]  #156 (line in Coconut source)
