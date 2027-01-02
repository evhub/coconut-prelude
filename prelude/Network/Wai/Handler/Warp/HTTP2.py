#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x469abc96

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Network/Wai/Handler/Warp/HTTP2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp.HTTP2: a connection on which any number of requests
are answered at once.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import os as _os  #6 (line in Coconut source)
import time as _time  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
import prelude.base.http1 as _H  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #16 (line in Coconut source)
from prelude.Control.Exception import try_  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #19 (line in Coconut source)
from prelude.Data.IORef import IORef  #20 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #20 (line in Coconut source)
from prelude.Data.IORef import newIORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #20 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #21 (line in Coconut source)
from prelude.Data.Vault.Lazy import Key  #22 (line in Coconut source)
from prelude.Data.Vault.Lazy import empty  #22 (line in Coconut source)
from prelude.Data.Vault.Lazy import insert  #22 (line in Coconut source)
from prelude.Data.Vault.Lazy import lookup as _in_vault  #22 (line in Coconut source)
from prelude.Data.Vault.Lazy import newKey  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import getFieldValue  #23 (line in Coconut source)
import prelude.Network.HTTP.Semantics.Server as _S  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenAuthority  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenHost  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenMethod  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenPath  #25 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import FileSpec  #28 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamCancelled  #28 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import TrailersMaker  #28 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import defaultTrailersMaker  #28 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hConnection  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hDate  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hServer  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #40 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import mkStatus  #40 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #40 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePathSegments  #41 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import extractPath  #41 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseQuery  #41 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http20  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import HTTP2Error  #43 (line in Coconut source)
from prelude.Network.HTTP2.Server.Internal import defaultServerConfig  #44 (line in Coconut source)
from prelude.Network.HTTP2.Server.Internal import runGracefully  #44 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import configOf  #45 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import addHeader  #46 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import answeredFile  #46 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import fileNotFound  #46 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import httpDate  #46 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import without  #46 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import Settings  #49 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import altSvc  #49 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import tell  #49 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import ChunkedBody  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import KnownLength  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import Response  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseBuilder  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseFile  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseRaw  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseReceived  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseStream  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import SockAddr  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import responseStatus  #50 (line in Coconut source)


# What an application can say about a response besides the response:


class PushPromise(_coconut.NamedTuple("PushPromise", [("promisedPath", 'bytes'), ("promisedFile", 'str'), ("promisedResponseHeaders", 'ResponseHeaders'), ("promisedWeight", 'int')])):  #69 (line in Coconut source)
    """
    data PushPromise = PushPromise {
        promisedPath :: ByteString,   -- where the client would ask for it
        promisedFile :: FilePath,
        promisedResponseHeaders :: ResponseHeaders,
        promisedWeight :: Int
    }
    -- a file that's sent before it's asked for
    """  #83 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('promisedPath', 'promisedFile', 'promisedResponseHeaders', 'promisedWeight')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        promisedPath: bytes  #69 (line in Coconut source)
        promisedFile: str  #69 (line in Coconut source)
        promisedResponseHeaders: ResponseHeaders  #69 (line in Coconut source)
        promisedWeight: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (promisedPath, promisedFile, promisedResponseHeaders, promisedWeight,) = _coconut.data_field_getters(4)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    def __new__(cls,  #69 (line in Coconut source)
        promisedPath: bytes=b"",  #70 (line in Coconut source)
        promisedFile: str="",  #71 (line in Coconut source)
        promisedResponseHeaders: ResponseHeaders=[],  #72 (line in Coconut source)
        promisedWeight: int=16):  #73 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (promisedPath, promisedFile, promisedResponseHeaders, promisedWeight))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #69 (line in Coconut source)
        _field_defaults = {"promisedPath": __new__.__defaults__[0], "promisedFile": __new__.__defaults__[1], "promisedResponseHeaders": __new__.__defaults__[2], "promisedWeight": __new__.__defaults__[3]}  #69 (line in Coconut source)
    __record_syntax__ = True  #84 (line in Coconut source)


    #: defaultPushPromise :: PushPromise
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('promisedPath', 'promisedFile', 'promisedResponseHeaders', 'promisedWeight'))  #84 (line in Coconut source)

defaultPushPromise: PushPromise = PushPromise()  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


class HTTP2Data(_coconut.NamedTuple("HTTP2Data", [("http2dataPushPromise", '_coconut.typing.Sequence[PushPromise]'), ("http2dataTrailers", 'TrailersMaker')])):  #91 (line in Coconut source)
    """
    data HTTP2Data = HTTP2Data {
        http2dataPushPromise :: [PushPromise],
        http2dataTrailers :: TrailersMaker
    }
    """  #100 (line in Coconut source)


    #: defaultHTTP2Data :: HTTP2Data
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('http2dataPushPromise', 'http2dataTrailers')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        http2dataPushPromise: _coconut.typing.Sequence[PushPromise]  #91 (line in Coconut source)
        http2dataTrailers: TrailersMaker  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (http2dataPushPromise, http2dataTrailers,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    def __new__(cls,  #91 (line in Coconut source)
        http2dataPushPromise: _coconut.typing.Sequence[PushPromise]=[],  #92 (line in Coconut source)
        http2dataTrailers: TrailersMaker=defaultTrailersMaker):  #93 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (http2dataPushPromise, http2dataTrailers))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #91 (line in Coconut source)
        _field_defaults = {"http2dataPushPromise": __new__.__defaults__[0], "http2dataTrailers": __new__.__defaults__[1]}  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('http2dataPushPromise', 'http2dataTrailers'))  #91 (line in Coconut source)

defaultHTTP2Data: HTTP2Data = HTTP2Data()  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)

if TYPE_CHECKING:  #106 (line in Coconut source)
    _Data = _coconut.TypeAliasType("_Data", 'IORef[Maybe[HTTP2Data]]')  # type: _coconut.typing.TypeAlias  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _Data = _coconut_type_alias('_Data', 'IORef[Maybe[HTTP2Data]]', _coconut.globals())  #106 (line in Coconut source)


_KEY: Key[_Data] = unIO(newKey())  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def getHTTP2Data(req: Request) -> IO[Maybe[HTTP2Data]]:  #111 (line in Coconut source)
    """
    getHTTP2Data :: Request -> IO (Maybe HTTP2Data)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(IO.__pure__(nothing), readIORef, _in_vault(_KEY, req.vault))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHTTP2Data)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def setHTTP2Data(req: Request, data: Maybe[HTTP2Data]) -> IO[Unit]:  #118 (line in Coconut source)
    """
    setHTTP2Data :: Request -> Maybe HTTP2Data -> IO ()
    -- what to send besides the response, if the request came by HTTP/2
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(modifyHTTP2Data)(req, lambda _before: data)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHTTP2Data)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def modifyHTTP2Data(  #126 (line in Coconut source)
    req: Request,  #127 (line in Coconut source)
    change: _coconut.typing.Callable[[Maybe[HTTP2Data]], Maybe[HTTP2Data]]  #128 (line in Coconut source)
    ) -> IO[Unit]:  #129 (line in Coconut source)
    """
    modifyHTTP2Data :: Request -> (Maybe HTTP2Data -> Maybe HTTP2Data) -> IO ()
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #133 (line in Coconut source)
        IO.__pure__(()),  #134 (line in Coconut source)
        lambda ref: atomicModifyIORef(ref, lambda before: (change(before), ())),  #135 (line in Coconut source)
        _in_vault(_KEY, req.vault))  #136 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyHTTP2Data)  #126 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _request(  #143 (line in Coconut source)
    settings: Settings,  #144 (line in Coconut source)
    addr: SockAddr,  #145 (line in Coconut source)
    isSecure: bool,  #146 (line in Coconut source)
    data: _Data,  #147 (line in Coconut source)
    req: _S.Request,  #148 (line in Coconut source)
    aux: _S.Aux  #149 (line in Coconut source)
    ) -> Request:  #150 (line in Coconut source)
    fields, table = _S.requestHeaders(req)  #151 (line in Coconut source)
    authority = getFieldValue(tokenAuthority, table)  #152 (line in Coconut source)
    # (a CONNECT has no path)
    target = fromMaybe(  #154 (line in Coconut source)
        fromMaybe(b"", authority), getFieldValue(tokenPath, table))  #155 (line in Coconut source)
    path, question, query = target.partition(b"?")  #157 (line in Coconut source)
    rawPath = path if settings.settingsNoParsePath else extractPath(path)  #158 (line in Coconut source)
    return _coconut_tail_call_of(Request)(  #159 (line in Coconut source)
        requestMethod=fromMaybe(b"", getFieldValue(tokenMethod, table)),  #160 (line in Coconut source)
        httpVersion=http20,  #161 (line in Coconut source)
        rawPathInfo=rawPath,  #162 (line in Coconut source)
        rawQueryString=question + query,  #163 (line in Coconut source)
        requestHeaders=[*(  #164 (line in Coconut source)
                [(hHost, authority.x),] if  #166 (line in Coconut source)
                (isinstance)(authority, Just) and  #167 (line in Coconut source)
                (isinstance)(getFieldValue(tokenHost, table), Nothing)  #168 (line in Coconut source)
                else []),  #169 (line in Coconut source)
            *((token.tokenKey, value) for token, value in fields)],  #171 (line in Coconut source)
        isSecure=isSecure,  #173 (line in Coconut source)
        remoteHost=addr,  #174 (line in Coconut source)
        pathInfo=[] if settings.settingsNoParsePath else decodePathSegments(rawPath),  #175 (line in Coconut source)
        queryString=parseQuery(query),  #176 (line in Coconut source)
        requestBody=_S.getRequestBodyChunk(req),  #177 (line in Coconut source)
        vault=insert(_KEY, data, empty),  #178 (line in Coconut source)
        requestBodyLength=maybe(ChunkedBody(), KnownLength, _S.requestBodySize(req)),  #179 (line in Coconut source)
        requestSendEarlyHints=_coconut_partial(aux.auxSendInformational, _EARLY_HINTS))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #143 (line in Coconut source)


_EARLY_HINTS: Status = mkStatus(103, b"Early Hints")  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


# Responses:


#: headers that say how a message is sent on a connection, which HTTP/2 has other ways for
_OF_CONNECTIONS = (  #191 (line in Coconut source)
    hConnection,  #192 (line in Coconut source)
    hTransferEncoding,  #193 (line in Coconut source)
    mk(b"Keep-Alive"),  #194 (line in Coconut source)
    mk(b"Proxy-Connection"),  #195 (line in Coconut source)
    mk(b"Upgrade"))  #196 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _headers(  #200 (line in Coconut source)
    settings: Settings,  #201 (line in Coconut source)
    headers: ResponseHeaders  #202 (line in Coconut source)
    ) -> ResponseHeaders:  #203 (line in Coconut source)
    _coconut_where_given_0 = [*without(_OF_CONNECTIONS, headers), *altSvc(settings)]  #210 (line in Coconut source)


    return _coconut_tail_call_of(addHeader)(  #203 (line in Coconut source)
        hDate, httpDate(_time.time()), (  #204 (line in Coconut source)
            addHeader(hServer, settings.settingsServerName, _coconut_where_given_0)  #205 (line in Coconut source)
            if settings.settingsServerName  #206 (line in Coconut source)
            else _coconut_where_given_0))  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #200 (line in Coconut source)


def _has_body(req: Request, status: Status) -> bool:  #213 (line in Coconut source)
    return (req.requestMethod != b"HEAD"  #214 (line in Coconut source)
        and status.statusCode >= 200  #215 (line in Coconut source)
        and status.statusCode not in (204, 304))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_body)  #213 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _response(settings: Settings, req: Request, res: Response) -> _S.Response:  #220 (line in Coconut source)
        """A response of HTTP/2's."""  #220 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #220 (line in Coconut source)
            if _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseBuilder, 3)[0] or ResponseBuilder) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseStream, 3)[0] or ResponseStream) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseFile, 4)[0] or ResponseFile) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseRaw, 2)[0] or ResponseRaw):  #220 (line in Coconut source)
                pass  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(res)  #220 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #224 (line in Coconut source)
            _coconut_case_status_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[0]  #224 (line in Coconut source)
            _coconut_case_headers_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[1]  #224 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[2]  #224 (line in Coconut source)
            _coconut_case_given_0 = _headers(settings, _coconut_case_headers_0)  #225 (line in Coconut source)
            if not _has_body(req, _coconut_case_status_0):  #226 (line in Coconut source)
                return _S.responseNoBody(_coconut_case_status_0, _coconut_case_given_0)  #227 (line in Coconut source)
            _coconut_case_body_0 = toLazyByteString(builder)  #228 (line in Coconut source)
            return _S.responseBuilder(  #229 (line in Coconut source)
                _coconut_case_status_0,  #230 (line in Coconut source)
                [*without((hContentLength,), _coconut_case_given_0), (hContentLength, b"%d" % len(_coconut_case_body_0))],  #231 (line in Coconut source)
                byteString(_coconut_case_body_0))  #232 (line in Coconut source)

        if _coconut.isinstance(res, ResponseStream):  #235 (line in Coconut source)
            _coconut_case_status_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[0]  #235 (line in Coconut source)
            _coconut_case_headers_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[1]  #235 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[2]  #235 (line in Coconut source)
            return (_S.responseStreaming(  #236 (line in Coconut source)
                    _coconut_case_status_1,  #237 (line in Coconut source)
                    _headers(settings, _coconut_case_headers_1),  #238 (line in Coconut source)
                    lambda write, flush: _coconut_case_body_1(lambda data: write(_builder(data)), flush))  #239 (line in Coconut source)
                if _has_body(req, _coconut_case_status_1)  #241 (line in Coconut source)
                else _S.responseNoBody(_coconut_case_status_1, _headers(settings, _coconut_case_headers_1)))  #242 (line in Coconut source)

        if _coconut.isinstance(res, ResponseFile):  #245 (line in Coconut source)
            _coconut_case_status_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[0]  #245 (line in Coconut source)
            _coconut_case_headers_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[1]  #245 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[2]  #245 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[3]  #245 (line in Coconut source)
            answer = answeredFile(req, _coconut_case_status_2, _coconut_case_headers_2, path, part)  #246 (line in Coconut source)
            if answer is None:  #247 (line in Coconut source)
                return _response(settings, req, fileNotFound)  #248 (line in Coconut source)
            answered, _coconut_case_given_1, chosen = answer  #249 (line in Coconut source)
            return (  #250 (line in Coconut source)
                _S.responseFile(answered, _headers(settings, _coconut_case_given_1), FileSpec(  #251 (line in Coconut source)
                    path, chosen.filePartOffset, chosen.filePartByteCount))  #252 (line in Coconut source)
                if chosen is not None and _has_body(req, answered)  #254 (line in Coconut source)
                else _S.responseNoBody(answered, _headers(settings, _coconut_case_given_1)))  #255 (line in Coconut source)

        # (HTTP/2 doesn't let anybody have the connection to themselves)
        if _coconut.isinstance(res, ResponseRaw):  #259 (line in Coconut source)
            instead = _coconut.data_fields_tuple(_coconut.fields_of(ResponseRaw)(res))[1]  #259 (line in Coconut source)
            return _response(settings, req, instead)  #259 (line in Coconut source)


        raise _coconut.NotImplementedError  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('3 settings, req, res', {"settings": 'Settings', "req": 'Request', "res": 'Response', "return": '_S.Response'})  #220 (line in Coconut source)
    def _response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """A response of HTTP/2's."""  #220 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #224 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ResponseBuilder if TYPE_CHECKING or _coconut_type(ResponseBuilder) is _coconut_type else _coconut_checkable(ResponseBuilder)):  #224 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_1[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_1[1]  #224 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_1[2]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #224 (line in Coconut source)
                        _coconut_match_check_0 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3, ())  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #224 (line in Coconut source)
                req = _coconut_match_set_name_req  #224 (line in Coconut source)
                status = _coconut_match_set_name_status  #224 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #224 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #224 (line in Coconut source)

                given = _headers(settings, headers)  #225 (line in Coconut source)
                if not _has_body(req, status):  #226 (line in Coconut source)
                    return _coconut_tail_call_of(_S.responseNoBody)(status, given)  #227 (line in Coconut source)
                body = toLazyByteString(builder)  #228 (line in Coconut source)
                return _coconut_tail_call_of(_S.responseBuilder)(  #229 (line in Coconut source)
                    status,  #230 (line in Coconut source)
                    [*without((hContentLength,), given), (hContentLength, b"%d" % len(body))],  #231 (line in Coconut source)
                    byteString(body))  #232 (line in Coconut source)


        if not _coconut_match_check_0:  #235 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #235 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResponseStream if TYPE_CHECKING or _coconut_type(ResponseStream) is _coconut_type else _coconut_checkable(ResponseStream)):  #235 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_3[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_3[1]  #235 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[2]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_0 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #235 (line in Coconut source)
                        _coconut_match_check_0 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3, ())  #235 (line in Coconut source)
            if _coconut_match_check_0:  #235 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #235 (line in Coconut source)
                req = _coconut_match_set_name_req  #235 (line in Coconut source)
                status = _coconut_match_set_name_status  #235 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #235 (line in Coconut source)
                body = _coconut_match_set_name_body  #235 (line in Coconut source)

                if _has_body(req, status):  #241 (line in Coconut source)
                    return _coconut_tail_call_of(_S.responseStreaming)(  #236 (line in Coconut source)
                            status,  #237 (line in Coconut source)
                            _headers(settings, headers),  #238 (line in Coconut source)
                            lambda write, flush: body(lambda data: write(_builder(data)), flush))  #239 (line in Coconut source)
                return _coconut_tail_call_of(_S.responseNoBody)(status, _headers(settings, headers))  #242 (line in Coconut source)


        if not _coconut_match_check_0:  #245 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #245 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #245 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResponseFile if TYPE_CHECKING or _coconut_type(ResponseFile) is _coconut_type else _coconut_checkable(ResponseFile)):  #245 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_5[0]  #245 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_5[1]  #245 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[2]  #245 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_5[3]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_0 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #245 (line in Coconut source)
                        _coconut_match_check_0 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4, ())  #245 (line in Coconut source)
            if _coconut_match_check_0:  #245 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #245 (line in Coconut source)
                req = _coconut_match_set_name_req  #245 (line in Coconut source)
                status = _coconut_match_set_name_status  #245 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #245 (line in Coconut source)
                path = _coconut_match_set_name_path  #245 (line in Coconut source)
                part = _coconut_match_set_name_part  #245 (line in Coconut source)

                answer = answeredFile(req, status, headers, path, part)  #246 (line in Coconut source)
                if answer is None:  #247 (line in Coconut source)
                    return _coconut_tail_call_of(_response)(settings, req, fileNotFound)  #248 (line in Coconut source)
                answered, given, chosen = answer  #249 (line in Coconut source)
                if chosen is not None and _has_body(req, answered):  #254 (line in Coconut source)
                    return _coconut_tail_call_of(_S.responseFile)(answered, _headers(settings, given), FileSpec(  #251 (line in Coconut source)
                            path, chosen.filePartOffset, chosen.filePartByteCount))  #252 (line in Coconut source)
                return _coconut_tail_call_of(_S.responseNoBody)(answered, _headers(settings, given))  #255 (line in Coconut source)



        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #259 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #259 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #259 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw if TYPE_CHECKING or _coconut_type(ResponseRaw) is _coconut_type else _coconut_checkable(ResponseRaw)):  #259 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_instead = _coconut_match_temp_7[1]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_0 = True  #259 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #259 (line in Coconut source)
                        _coconut_match_check_0 = None  #259 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2, ())  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #259 (line in Coconut source)
                req = _coconut_match_set_name_req  #259 (line in Coconut source)
                instead = _coconut_match_set_name_instead  #259 (line in Coconut source)

                return _coconut_tail_call_of(_response)(settings, req, instead)  #259 (line in Coconut source)



        if not _coconut_match_check_0:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #220 (line in Coconut source)




@_coconut_tco  #262 (line in Coconut source)
def _builder(data: _coconut.typing.Union[Builder, bytes]) -> Builder:  #262 (line in Coconut source)
    if (_coconut.isinstance)(data, bytes):  #263 (line in Coconut source)
        return _coconut_tail_call_of(byteString)(data)  #263 (line in Coconut source)
    return data  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_builder)  #262 (line in Coconut source)


def _pushed(push: PushPromise) -> _coconut.typing.Sequence[_S.PushPromise]:  #267 (line in Coconut source)
    try:  #268 (line in Coconut source)
        size = _os.stat(push.promisedFile).st_size  #269 (line in Coconut source)
    except OSError:  #270 (line in Coconut source)
        return []  #271 (line in Coconut source)
    return [_S.pushPromise(  #272 (line in Coconut source)
        push.promisedPath,  #273 (line in Coconut source)
        _S.responseFile(  #274 (line in Coconut source)
            ok200, push.promisedResponseHeaders, FileSpec(push.promisedFile, 0, size)),  #275 (line in Coconut source)
        push.promisedWeight),]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushed)  #267 (line in Coconut source)


class _Sent(_coconut.NamedTuple("_Sent", [("response", '_S.Response'), ("status", 'Status'), ("pushes", '_coconut.typing.Sequence[_S.PushPromise]')])):  #281 (line in Coconut source)
    """What has been answered."""  #282 (line in Coconut source)


    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('response', 'status', 'pushes')  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        response: _S.Response  #281 (line in Coconut source)
        status: Status  #281 (line in Coconut source)
        pushes: _coconut.typing.Sequence[_S.PushPromise]  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (response, status, pushes,) = _coconut.data_field_getters(3)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('response', 'status', 'pushes'))  #281 (line in Coconut source)

@do  #285 (line in Coconut source)
@_coconut_lazy_annotated  #286 (line in Coconut source)
async def _answer(  #286 (line in Coconut source)
    settings: Settings,  #287 (line in Coconut source)
    req: Request,  #288 (line in Coconut source)
    sent: IORef[Maybe[_Sent]],  #289 (line in Coconut source)
    data: _Data,  #290 (line in Coconut source)
    respond: T.Any,  #291 (line in Coconut source)
    res: Response  #292 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #293 (line in Coconut source)
    before = await readIORef(sent)  #294 (line in Coconut source)
    if (isinstance)(before, Just):  #295 (line in Coconut source)
        return throwIO(RuntimeError("the application responded more than once"))  #296 (line in Coconut source)
    plain = await IO(lambda: _response(settings, req, res))  #297 (line in Coconut source)
    more = fromMaybe(defaultHTTP2Data, await readIORef(data))  #298 (line in Coconut source)
    answer = _S.setResponseTrailersMaker(plain, more.http2dataTrailers)  #299 (line in Coconut source)
    pushes = [pushed for push in more.http2dataPushPromise for pushed in _pushed(push)]  #300 (line in Coconut source)
    status = responseStatus(res)  #301 (line in Coconut source)
    await writeIORef(sent, Just(_Sent(answer, status, pushes)))  #302 (line in Coconut source)
    await respond(answer, pushes)  #303 (line in Coconut source)
    return IO.__pure__(ResponseReceived())  #304 (line in Coconut source)



@do  #307 (line in Coconut source)
@_coconut_lazy_annotated  #308 (line in Coconut source)
async def _logged(settings: Settings, req: Request, sent: _Sent) -> IO[T.Any]:  #308 (line in Coconut source)
    await settings.settingsLogger(req, sent.status, _S.responseBodySize(sent.response))  #309 (line in Coconut source)
    return mapM_(lambda push: settings.settingsServerPushLogger(  #310 (line in Coconut source)
        req,  #311 (line in Coconut source)
        push.promiseRequestPath,  #312 (line in Coconut source)
        fromMaybe(0, _S.responseBodySize(push.promiseResponse))),  #313 (line in Coconut source)
        sent.pushes)  #314 (line in Coconut source)



@do  #317 (line in Coconut source)
@_coconut_lazy_annotated  #318 (line in Coconut source)
async def _serving(  #318 (line in Coconut source)
    settings: Settings,  #319 (line in Coconut source)
    addr: SockAddr,  #320 (line in Coconut source)
    isSecure: bool,  #321 (line in Coconut source)
    app: Application,  #322 (line in Coconut source)
    req: _S.Request,  #323 (line in Coconut source)
    aux: _S.Aux,  #324 (line in Coconut source)
    respond: T.Any  #325 (line in Coconut source)
    ) -> IO[T.Any]:  #326 (line in Coconut source)
    """An application as one of HTTP/2's servers."""  #327 (line in Coconut source)
    data = await newIORef(_NO_DATA)  #328 (line in Coconut source)
    sent = await newIORef(_NOT_SENT)  #329 (line in Coconut source)
    request = _request(settings, addr, isSecure, data, req, aux)  #330 (line in Coconut source)
    answer = _coconut_partial(_answer, settings, request, sent, data, respond)  #331 (line in Coconut source)
    result = await try_(  #332 (line in Coconut source)
        IO(lambda: app(request, answer)).__bind__(ident), BaseException)  #333 (line in Coconut source)
    answered = await readIORef(sent)  #335 (line in Coconut source)
    _coconut_case_match_to_0 = (result, answered)  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_temp_9 = _coconut_match_temp_10 = _coconut_match_temp_11 = _coconut_sentinel  #337 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #337 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #337 (line in Coconut source)
        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #337 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #337 (line in Coconut source)
            _coconut_match_set_name_done = _coconut.unmatched  #337 (line in Coconut source)
            done = _coconut.unmatched  #337 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #337 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #337 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_case_match_to_0[1]  #337 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #337 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_11 is not None):  #337 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_11[0]  #337 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #337 (line in Coconut source)
        if _coconut_case_match_check_0:  #337 (line in Coconut source)
            done = _coconut_match_set_name_done  #337 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #337 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(_), Just(done))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #337 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #337 (line in Coconut source)
        return _logged(settings, request, done)  #338 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #339 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #339 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #339 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_0[0]  #339 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_0[1]  #339 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_14 or _coconut.isinstance(_coconut_match_temp_14, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))) and (_coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #339 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_10 is not None):  #339 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #339 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(_), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #339 (line in Coconut source)
            return _failed(settings, request, answer, RuntimeError(  #340 (line in Coconut source)
                "the application didn't respond"))  #341 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #343 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #343 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #343 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #343 (line in Coconut source)
                err = _coconut.unmatched  #343 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #343 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_0[0]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #343 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_9[0]  #343 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #343 (line in Coconut source)
            if _coconut_case_match_check_0:  #343 (line in Coconut source)
                err = _coconut_match_set_name_err  #343 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(err, (SomeAsyncException, HTTP2Error))):  #343 (line in Coconut source)
                _coconut_case_match_check_0 = False  #343 (line in Coconut source)
                if not TYPE_CHECKING:  #343 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #343 (line in Coconut source)
            # (with the latter, it's the client or the connection that's gone)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #343 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(err), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #343 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                assert (isinstance)(err, (SomeAsyncException, HTTP2Error))  #343 (line in Coconut source)

            return throwIO(err)  #345 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #346 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #346 (line in Coconut source)
            if TYPE_CHECKING:  #346 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #346 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #346 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #346 (line in Coconut source)
                err = _coconut.unmatched  #346 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #346 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_0[0]  #346 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_0[1]  #346 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and ((not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_match_temp_19 or _coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))):  #346 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_19 else _coconut_match_temp_19  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #346 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_20[0]  #346 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #346 (line in Coconut source)
            if _coconut_case_match_check_0:  #346 (line in Coconut source)
                err = _coconut_match_set_name_err  #346 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #346 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(err), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #346 (line in Coconut source)
            return _failed(settings, request, answer, err)  #347 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                err = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #348 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #348 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #348 (line in Coconut source)
                _coconut_match_set_name_done = _coconut.unmatched  #348 (line in Coconut source)
                err = _coconut.unmatched  #348 (line in Coconut source)
                done = _coconut.unmatched  #348 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #348 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_0[0]  #348 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_0[1]  #348 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and ((not TYPE_CHECKING and _coconut_match_temp_11 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #348 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #348 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_24[0]  #348 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_25[0]  #348 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #348 (line in Coconut source)
            if _coconut_case_match_check_0:  #348 (line in Coconut source)
                err = _coconut_match_set_name_err  #348 (line in Coconut source)
                done = _coconut_match_set_name_done  #348 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #348 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(err), Just(done))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #348 (line in Coconut source)
            # (it's too late to say so, except by ending early, if it isn't over)
            await IO(lambda: tell(settings, Just(request), err))  #350 (line in Coconut source)
            await _logged(settings, request, done)  #351 (line in Coconut source)
            return throwIO(StreamCancelled())  #352 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            err = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #336 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #336 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #336 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_0[1]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) and _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #336 (line in Coconut source)
                    _coconut.match_already_handled()  #336 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #336 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #336 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #336 (line in Coconut source)
                        _coconut.match_already_handled()  #336 (line in Coconut source)
                    else:  #336 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #336 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #336 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #336 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #336 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #336 (line in Coconut source)
                        _coconut.match_already_handled()  #336 (line in Coconut source)
                    else:  #336 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #336 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #336 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #336 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #336 (line in Coconut source)


_NO_DATA: Maybe[HTTP2Data] = Nothing()  #355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #355 (line in Coconut source)
_NOT_SENT: Maybe[_Sent] = Nothing()  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _failed(  #359 (line in Coconut source)
    settings: Settings,  #360 (line in Coconut source)
    req: Request,  #361 (line in Coconut source)
    answer: _coconut.typing.Callable[[Response], IO[T.Any]],  #362 (line in Coconut source)
    err: BaseException  #363 (line in Coconut source)
    ) -> IO[T.Any]:  #364 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #367 (line in Coconut source)
        (seqM)(IO(  #366 (line in Coconut source)
        lambda: tell(settings, Just(req), err)),  #365 (line in Coconut source)
        IO(lambda: settings.settingsOnExceptionResponse(err))),  #366 (line in Coconut source)
        answer)  #367 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #359 (line in Coconut source)


def serveHTTP2(  #374 (line in Coconut source)
    connection: _H.Connection,  #375 (line in Coconut source)
    settings: Settings,  #376 (line in Coconut source)
    app: Application,  #377 (line in Coconut source)
    addr: SockAddr,  #378 (line in Coconut source)
    isSecure: bool,  #379 (line in Coconut source)
    isStopping: STM[T.Any],  #380 (line in Coconut source)
    before: bytes  #381 (line in Coconut source)
    ) -> None:  #382 (line in Coconut source)
    """Serves a connection, of which the first bytes may have been read before."""  #383 (line in Coconut source)
    connection.set_timeout(None)  #384 (line in Coconut source)
    config = configOf(connection, settings.settingsTimeout * 1000000, before)  #385 (line in Coconut source)
    unIO(runGracefully(  #386 (line in Coconut source)
        defaultServerConfig, config, _coconut_partial(_serving, settings, addr, isSecure, app), isStopping))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serveHTTP2)  #374 (line in Coconut source)


__all__ = [  #391 (line in Coconut source)
    "defaultHTTP2Data",  #392 (line in Coconut source)
    "defaultPushPromise",  #393 (line in Coconut source)
    "getHTTP2Data",  #394 (line in Coconut source)
    "HTTP2Data",  #395 (line in Coconut source)
    "modifyHTTP2Data",  #396 (line in Coconut source)
    "PushPromise",  #397 (line in Coconut source)
    "serveHTTP2",  #398 (line in Coconut source)
    "setHTTP2Data"]  #399 (line in Coconut source)
