#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc68f5126

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Servant/API/ContentTypes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.ContentTypes: how to turn values into bytes, and back.

A content type is a class, whose static methods say what it's called and what
can be written and read in it. To make another, define the ones it needs:

    class HTML(Accept):
        @staticmethod
        def contentTypes() -> MediaType[] = [mediaType("text/html; charset=utf-8")]

        @staticmethod
        def mimeRender(x) = renderBS(toHtml(x))

    home = Get([HTML], Html)

An API's list of them is in order of preference, for when whoever is asking
doesn't mind. NoContent is for when there's nothing to say.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #24 (line in Coconut source)
from prelude.Data.Aeson import encode  #24 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #25 (line in Coconut source)
from prelude.Network.HTTP.Media import mapAcceptMedia  #25 (line in Coconut source)
from prelude.Network.HTTP.Media import mapContentMedia  #25 (line in Coconut source)
from prelude.Network.HTTP.Media import matchAccept  #25 (line in Coconut source)
from prelude.Network.HTTP.Media import mediaType  #25 (line in Coconut source)
from prelude.Network.HTTP.Media import renderHeader  #25 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlDecodeAsForm  #26 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlEncodeAsForm  #26 (line in Coconut source)


class Accept():  #29 (line in Coconut source)
    """
    class Accept ctype where
        contentTypes :: Proxy ctype -> NonEmpty MediaType
    class Accept ctype => MimeRender ctype a where
        mimeRender :: Proxy ctype -> a -> ByteString
    class Accept ctype => MimeUnrender ctype a where
        mimeUnrender :: Proxy ctype -> ByteString -> Either String a
    -- the first of the contentTypes is what it's sent as, and any of them will
    --  do to ask for it. mimeUnrender's first argument is the type to read.
    """  #39 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def contentTypes() -> _coconut.typing.Sequence[MediaType]:  #42 (line in Coconut source)
        ...  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #45 (line in Coconut source)
        raise TypeError(f"no way to write a {type(x).__name__} in this content type")  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def mimeUnrender(tp: T.Any, body: bytes) -> Either[str, T.Any]:  #49 (line in Coconut source)
        raise TypeError(f"no way to read a {tp} in this content type")  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

class JSON(Accept):  #53 (line in Coconut source)
    """
    data JSON
    -- application/json, by way of Data.Aeson
    """  #57 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    def contentTypes() -> _coconut.typing.Sequence[MediaType]:  #60 (line in Coconut source)
        return [mediaType("application/json;charset=utf-8"), mediaType("application/json")]  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #63 (line in Coconut source)
        return _coconut_tail_call_of(encode)(x)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def mimeUnrender(tp: T.Any, body: bytes) -> Either[str, T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(eitherDecode)(tp, body)  #66 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #66 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #66 (line in Coconut source)

class PlainText(Accept):  #69 (line in Coconut source)
    """
    data PlainText
    -- text/plain, for strs
    """  #73 (line in Coconut source)

    @staticmethod  #75 (line in Coconut source)
    def contentTypes() -> _coconut.typing.Sequence[MediaType]:  #76 (line in Coconut source)
        return [mediaType("text/plain;charset=utf-8"),]  #76 (line in Coconut source)


    @staticmethod  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def mimeRender(x: str) -> bytes:  #79 (line in Coconut source)
        return _coconut_tail_call_of(x.encode)()  #79 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def mimeUnrender(tp: T.Any, body: bytes) -> Either[str, T.Any]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_decode)(body)  #82 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #82 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #82 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def _decode(body: bytes) -> Either[str, str]:  #85 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call(body.decode)  #86 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #87 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_sentinel  #87 (line in Coconut source)
        text = _coconut_sentinel  #87 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #87 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('result',))  #87 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #87 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.getattr(_coconut_case_match_to_0, 'result', _coconut_sentinel)  #87 (line in Coconut source)
            if _coconut_match_temp_1 is not _coconut_sentinel:  #87 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_1  #87 (line in Coconut source)
                _coconut_case_match_check_0 = True  #87 (line in Coconut source)
    if _coconut_case_match_check_0:  #87 (line in Coconut source)
        text = _coconut_match_set_name_text  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
        return _coconut_tail_call_of(Right)(text)  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            failed = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_0, Expected)  #89 (line in Coconut source)
            finally: pass  #89 (line in Coconut source)
        failed = _coconut_case_match_to_0  #89 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(failed.error))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #85 (line in Coconut source)


class FormUrlEncoded(Accept):  #93 (line in Coconut source)
    """
    data FormUrlEncoded
    -- application/x-www-form-urlencoded, by way of Web.FormUrlEncoded
    """  #97 (line in Coconut source)

    @staticmethod  #99 (line in Coconut source)
    def contentTypes() -> _coconut.typing.Sequence[MediaType]:  #100 (line in Coconut source)
        return [mediaType("application/x-www-form-urlencoded"),]  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def mimeRender(x: T.Any) -> bytes:  #103 (line in Coconut source)
        return _coconut_tail_call_of(urlEncodeAsForm)(x)  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def mimeUnrender(tp: T.Any, body: bytes) -> Either[str, T.Any]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(urlDecodeAsForm)(tp, body)  #106 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #106 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #106 (line in Coconut source)

class OctetStream(Accept):  #109 (line in Coconut source)
    """
    data OctetStream
    -- application/octet-stream, for bytes
    """  #113 (line in Coconut source)

    @staticmethod  #115 (line in Coconut source)
    def contentTypes() -> _coconut.typing.Sequence[MediaType]:  #116 (line in Coconut source)
        return [mediaType("application/octet-stream"),]  #116 (line in Coconut source)


    @staticmethod  #118 (line in Coconut source)
    def mimeRender(x: bytes) -> bytes:  #119 (line in Coconut source)
        return x  #119 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def mimeUnrender(tp: T.Any, body: bytes) -> Either[str, T.Any]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(Right)(body)  #122 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #122 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    ContentTypes = _coconut.TypeAliasType("ContentTypes", '_coconut.typing.Sequence[T.Type[Accept]]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    ContentTypes = _coconut_type_alias('ContentTypes', '_coconut.typing.Sequence[T.Type[Accept]]', _coconut.globals())  #125 (line in Coconut source)



class NoContent(_coconut.collections.namedtuple("NoContent", ())):  #128 (line in Coconut source)
    """
    data NoContent = NoContent
    """  #131 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ()  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)

def contentType(ctype: T.Type[Accept]) -> MediaType:  #134 (line in Coconut source)
    """
    contentType :: Accept ctype => Proxy ctype -> MediaType
    """  #137 (line in Coconut source)
    return ctype.contentTypes()[0]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contentType)  #134 (line in Coconut source)


def allMime(ctypes: ContentTypes) -> _coconut.typing.Sequence[MediaType]:  #141 (line in Coconut source)
    """
    allMime :: AllMime list => Proxy list -> [MediaType]
    """  #144 (line in Coconut source)
    return [media for ctype in ctypes for media in ctype.contentTypes()]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allMime)  #141 (line in Coconut source)


def canHandleAcceptH(ctypes: ContentTypes, accept: bytes) -> bool:  #148 (line in Coconut source)
    """
    canHandleAcceptH :: AllMime list => Proxy list -> AcceptHeader -> Bool
    """  #151 (line in Coconut source)
    return (isinstance)(matchAccept(allMime(ctypes), accept), Just)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canHandleAcceptH)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def handleAcceptH(ctypes: ContentTypes, accept: bytes, x: T.Any) -> Maybe[(_coconut.typing.Tuple[bytes, bytes])]:  #155 (line in Coconut source)
    """
    handleAcceptH :: AllCTRender list a => Proxy list -> AcceptHeader -> a -> Maybe (ByteString, ByteString)
    -- the content type that's wanted the most, and the value in it
    """  #159 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((renderHeader(media), b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))) for [media, ctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #161 (line in Coconut source)
    else:  #160 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
            _coconut_match_check_0 = False  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_media = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_ctype = _coconut_sentinel  #160 (line in Coconut source)
                media = _coconut_sentinel  #160 (line in Coconut source)
                ctype = _coconut_sentinel  #160 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #160 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #160 (line in Coconut source)
                    _coconut_match_set_name_media = _coconut_match_temp_2[0]  #160 (line in Coconut source)
                    _coconut_match_set_name_ctype = _coconut_match_temp_2[1]  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                media = _coconut_match_set_name_media  #160 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #160 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #160 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((media, ctype)) => (renderHeader(media), b"" if x `isinstance` NoContent else ctype.mimeRender(x))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
            if _coconut_match_check_0 is False:  #160 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((media, ctype)) => (renderHeader(media), b"" if x `isinstance` NoContent else ctype.mimeRender(x))),', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
            return (renderHeader(media), b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))  #161 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(  #160 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((renderHeader(media), b"" if (isinstance)(x, NoContent) else ctype.mimeRender(x))) for [media, ctype] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #161 (line in Coconut source)
        mapAcceptMedia([(media, (media, ctype)) for ctype in ctypes for media in ctype.contentTypes()], accept))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAcceptH)  #155 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def canHandleCTypeH(ctypes: ContentTypes, tp: T.Any, content_type: bytes) -> Maybe[_coconut.typing.Callable[[bytes], Either[str, T.Any]]]:  #166 (line in Coconut source)
    """
    canHandleCTypeH :: AllCTUnrender list a => Proxy list -> ByteString -> Maybe (ByteString -> Either String a)
    -- what reads a body that has this Content-Type
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(mapContentMedia)(  #171 (line in Coconut source)
        [(media, _coconut_partial(ctype.mimeUnrender, tp)) for ctype in ctypes for media in ctype.contentTypes()], content_type)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canHandleCTypeH)  #166 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def handleCTypeH(ctypes: ContentTypes, tp: T.Any, content_type: bytes, body: bytes) -> Maybe[Either[str, T.Any]]:  #176 (line in Coconut source)
    """
    handleCTypeH :: AllCTUnrender list a => Proxy list -> ByteString -> ByteString -> Maybe (Either String a)
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda parse: parse(body), canHandleCTypeH(ctypes, tp, content_type))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCTypeH)  #176 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "Accept",  #184 (line in Coconut source)
    "JSON",  #185 (line in Coconut source)
    "PlainText",  #186 (line in Coconut source)
    "FormUrlEncoded",  #187 (line in Coconut source)
    "OctetStream",  #188 (line in Coconut source)
    "NoContent",  #189 (line in Coconut source)
    "contentType",  #190 (line in Coconut source)
    "allMime",  #191 (line in Coconut source)
    "canHandleAcceptH",  #192 (line in Coconut source)
    "handleAcceptH",  #193 (line in Coconut source)
    "canHandleCTypeH",  #194 (line in Coconut source)
    "handleCTypeH",  #195 (line in Coconut source)
    "ContentTypes"]  #196 (line in Coconut source)
