#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf59a3294

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP2/TLS/Client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.TLS.Client (the http2-tls package): clients of HTTP/2 over TLS
(run), or over TCP (runH2C), and of anything else over TLS (runTLS).

    @do
    async def show_body(res: Response) -> IO[Unit]:
        chunk = await getResponseBodyChunk(res)
        return putStr(chunk.decode())

    run(defaultSettings, "example.com", 443, (send, _aux) => (
        send(requestNoBody(b"GET", b"/", []), show_body)
    ))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import ipaddress as _ipaddress  #15 (line in Coconut source)
import socket as _socket  #16 (line in Coconut source)
import ssl as _ssl  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Exception import try_  #25 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #26 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #26 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #26 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #27 (line in Coconut source)
import prelude.Network.HTTP2.Client.Internal as _Client  #28 (line in Coconut source)
from prelude.Network.HTTP2.Client.Internal import Client  #29 (line in Coconut source)
from prelude.Network.HTTP2.Client.Internal import ClientConfig  #29 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Authority  #30 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #31 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import defaultSettings as _http2Settings  #31 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import GivenUp  #34 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import IOBackend  #34 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import NEVER  #34 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import PortNumber  #34 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import Talker  #34 (line in Coconut source)
from prelude.Network.Run.Core import openClientSocketWith  #37 (line in Coconut source)
from prelude.Network.Socket import AI_ADDRCONFIG  #38 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #38 (line in Coconut source)
from prelude.Network.Socket import HostName  #38 (line in Coconut source)
from prelude.Network.Socket import Socket  #38 (line in Coconut source)
from prelude.Network.Socket import Stream  #38 (line in Coconut source)
from prelude.Network.Socket import close  #38 (line in Coconut source)
from prelude.Network.Socket import defaultHints  #38 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #38 (line in Coconut source)

from prelude.System.Timeout import timeout  #42 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("settingsValidateCert", 'bool'), ("settingsServerNameOverride", 'Maybe[HostName]'), ("settingsUseServerNameIndication", 'bool'), ("settingsCacheLimit", 'int'), ("settingsConcurrentStreams", 'int'), ("settingsStreamWindowSize", 'int'), ("settingsConnectionWindowSize", 'int'), ("settingsMaxHeaderListSize", 'int'), ("settingsOpenClientSocket", '_coconut.typing.Callable[[AddrInfo, STM[T.Any]], IO[Either[T.Any, Socket]]]'), ("settingsPingRateLimit", 'int'), ("settingsEmptyFrameRateLimit", 'int'), ("settingsSettingsRateLimit", 'int'), ("settingsRstRateLimit", 'int'), ("settingsRstBurstLimit", 'int'), ("settingsTimeout", 'int'), ("settingsTLSContext", '_coconut.typing.Callable[[], _ssl.SSLContext]')])):  #45 (line in Coconut source)
    """
    data Settings = Settings {
        settingsValidateCert :: Bool,
        settingsServerNameOverride :: Maybe HostName,
            -- who the server has to be, if not who the authority says
        settingsUseServerNameIndication :: Bool,
            -- whether to tell the server who it has to be
        settingsCacheLimit :: Int,    -- how many pushed responses to keep
        settingsConcurrentStreams :: Int,
        settingsStreamWindowSize :: Int,
        settingsConnectionWindowSize :: Int,
        settingsMaxHeaderListSize :: Int,
        settingsOpenClientSocket :: AddrInfo -> STM g -> IO (Either g Socket),
        settingsPingRateLimit, settingsEmptyFrameRateLimit,
        settingsSettingsRateLimit, settingsRstRateLimit :: Int,
            -- how many of each a server may send in a second
        settingsRstBurstLimit :: Int,
        settingsTimeout :: Int,       -- in seconds, or 0 for none
        settingsTLSContext :: IO SSLContext
            -- (here instead of Haskell's settings about certificates,
            --  sessions, early data, and logging keys: for another authority,
            --  () => ssl.create_default_context(cafile="ca.pem"))
    }
    """  #88 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('settingsValidateCert', 'settingsServerNameOverride', 'settingsUseServerNameIndication', 'settingsCacheLimit', 'settingsConcurrentStreams', 'settingsStreamWindowSize', 'settingsConnectionWindowSize', 'settingsMaxHeaderListSize', 'settingsOpenClientSocket', 'settingsPingRateLimit', 'settingsEmptyFrameRateLimit', 'settingsSettingsRateLimit', 'settingsRstRateLimit', 'settingsRstBurstLimit', 'settingsTimeout', 'settingsTLSContext')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        settingsValidateCert: bool  #45 (line in Coconut source)
        settingsServerNameOverride: Maybe[HostName]  #45 (line in Coconut source)
        settingsUseServerNameIndication: bool  #45 (line in Coconut source)
        settingsCacheLimit: int  #45 (line in Coconut source)
        settingsConcurrentStreams: int  #45 (line in Coconut source)
        settingsStreamWindowSize: int  #45 (line in Coconut source)
        settingsConnectionWindowSize: int  #45 (line in Coconut source)
        settingsMaxHeaderListSize: int  #45 (line in Coconut source)
        settingsOpenClientSocket: _coconut.typing.Callable[[AddrInfo, STM[T.Any]], IO[Either[T.Any, Socket]]]  #45 (line in Coconut source)
        settingsPingRateLimit: int  #45 (line in Coconut source)
        settingsEmptyFrameRateLimit: int  #45 (line in Coconut source)
        settingsSettingsRateLimit: int  #45 (line in Coconut source)
        settingsRstRateLimit: int  #45 (line in Coconut source)
        settingsRstBurstLimit: int  #45 (line in Coconut source)
        settingsTimeout: int  #45 (line in Coconut source)
        settingsTLSContext: _coconut.typing.Callable[[], _ssl.SSLContext]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsValidateCert, settingsServerNameOverride, settingsUseServerNameIndication, settingsCacheLimit, settingsConcurrentStreams, settingsStreamWindowSize, settingsConnectionWindowSize, settingsMaxHeaderListSize, settingsOpenClientSocket, settingsPingRateLimit, settingsEmptyFrameRateLimit, settingsSettingsRateLimit, settingsRstRateLimit, settingsRstBurstLimit, settingsTimeout, settingsTLSContext,) = _coconut.data_field_getters(16)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls,  #45 (line in Coconut source)
        settingsValidateCert: bool=True,  #46 (line in Coconut source)
        settingsServerNameOverride: Maybe[HostName]=nothing,  #47 (line in Coconut source)
        settingsUseServerNameIndication: bool=True,  #48 (line in Coconut source)
        settingsCacheLimit: int=64,  #49 (line in Coconut source)
        settingsConcurrentStreams: int=64,  #50 (line in Coconut source)
        settingsStreamWindowSize: int=262144,  #51 (line in Coconut source)
        settingsConnectionWindowSize: int=16777216,  #52 (line in Coconut source)
        settingsMaxHeaderListSize: int=65536,  #53 (line in Coconut source)
        settingsOpenClientSocket: _coconut.typing.Callable[[AddrInfo, STM[T.Any]], IO[  #54 (line in Coconut source)
            Either[T.Any, Socket]]]=  #55 (line in Coconut source)
        _coconut_partial(openClientSocketWith, []),  #56 (line in Coconut source)
        settingsPingRateLimit: int=10,  #57 (line in Coconut source)
        settingsEmptyFrameRateLimit: int=4,  #58 (line in Coconut source)
        settingsSettingsRateLimit: int=4,  #59 (line in Coconut source)
        settingsRstRateLimit: int=33,  #60 (line in Coconut source)
        settingsRstBurstLimit: int=100,  #61 (line in Coconut source)
        settingsTimeout: int=0,  #62 (line in Coconut source)
        settingsTLSContext: _coconut.typing.Callable[[], _ssl.SSLContext]=_ssl.create_default_context):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsValidateCert, settingsServerNameOverride, settingsUseServerNameIndication, settingsCacheLimit, settingsConcurrentStreams, settingsStreamWindowSize, settingsConnectionWindowSize, settingsMaxHeaderListSize, settingsOpenClientSocket, settingsPingRateLimit, settingsEmptyFrameRateLimit, settingsSettingsRateLimit, settingsRstRateLimit, settingsRstBurstLimit, settingsTimeout, settingsTLSContext))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15]}  #45 (line in Coconut source)
        _field_defaults = {"settingsValidateCert": __new__.__defaults__[0], "settingsServerNameOverride": __new__.__defaults__[1], "settingsUseServerNameIndication": __new__.__defaults__[2], "settingsCacheLimit": __new__.__defaults__[3], "settingsConcurrentStreams": __new__.__defaults__[4], "settingsStreamWindowSize": __new__.__defaults__[5], "settingsConnectionWindowSize": __new__.__defaults__[6], "settingsMaxHeaderListSize": __new__.__defaults__[7], "settingsOpenClientSocket": __new__.__defaults__[8], "settingsPingRateLimit": __new__.__defaults__[9], "settingsEmptyFrameRateLimit": __new__.__defaults__[10], "settingsSettingsRateLimit": __new__.__defaults__[11], "settingsRstRateLimit": __new__.__defaults__[12], "settingsRstBurstLimit": __new__.__defaults__[13], "settingsTimeout": __new__.__defaults__[14], "settingsTLSContext": __new__.__defaults__[15]}  #45 (line in Coconut source)
    __record_syntax__ = True  #89 (line in Coconut source)


    #: defaultSettings :: Settings
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsValidateCert', 'settingsServerNameOverride', 'settingsUseServerNameIndication', 'settingsCacheLimit', 'settingsConcurrentStreams', 'settingsStreamWindowSize', 'settingsConnectionWindowSize', 'settingsMaxHeaderListSize', 'settingsOpenClientSocket', 'settingsPingRateLimit', 'settingsEmptyFrameRateLimit', 'settingsSettingsRateLimit', 'settingsRstRateLimit', 'settingsRstBurstLimit', 'settingsTimeout', 'settingsTLSContext'))  #89 (line in Coconut source)

defaultSettings: Settings = Settings()  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


def defaultAuthority(host: HostName) -> Authority:  #96 (line in Coconut source)
    """
    defaultAuthority :: HostName -> Authority
    """  #99 (line in Coconut source)
    return host  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultAuthority)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _authority_for(  #103 (line in Coconut source)
    standard: PortNumber,  #104 (line in Coconut source)
    host: HostName,  #105 (line in Coconut source)
    port: PortNumber  #106 (line in Coconut source)
    ) -> Authority:  #107 (line in Coconut source)
    if port == standard:  #109 (line in Coconut source)
        return _coconut_tail_call_of(defaultAuthority)(host)  #108 (line in Coconut source)
    return f"[{host}]:{port}" if ":" in host else f"{host}:{port}"  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_authority_for)  #103 (line in Coconut source)


def _host_of(authority: Authority) -> HostName:  #114 (line in Coconut source)
    """The host of an authority, without its port, or an IPv6 address's brackets."""  #115 (line in Coconut source)
    if authority.startswith("["):  #116 (line in Coconut source)
        return authority[1:].partition("]")[0]  #117 (line in Coconut source)
    host, _, port = authority.partition(":")  #118 (line in Coconut source)
    return authority if ":" in port else host  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host_of)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def defaultClientConfig(settings: Settings, authority: Authority) -> ClientConfig:  #122 (line in Coconut source)
    """
    defaultClientConfig :: Settings -> Authority -> ClientConfig
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(ClientConfig)(  #126 (line in Coconut source)
        scheme=b"https",  #127 (line in Coconut source)
        authority=authority,  #128 (line in Coconut source)
        cacheLimit=settings.settingsCacheLimit,  #129 (line in Coconut source)
        connectionWindowSize=settings.settingsConnectionWindowSize,  #130 (line in Coconut source)
        settings=_http2Settings._replace(  #131 (line in Coconut source)
            maxConcurrentStreams=Just(settings.settingsConcurrentStreams),  #132 (line in Coconut source)
            initialWindowSize=settings.settingsStreamWindowSize,  #133 (line in Coconut source)
            maxHeaderListSize=Just(settings.settingsMaxHeaderListSize),  #134 (line in Coconut source)
            pingRateLimit=settings.settingsPingRateLimit,  #135 (line in Coconut source)
            emptyFrameRateLimit=settings.settingsEmptyFrameRateLimit,  #136 (line in Coconut source)
            settingsRateLimit=settings.settingsSettingsRateLimit,  #137 (line in Coconut source)
            rstRateLimit=settings.settingsRstRateLimit,  #138 (line in Coconut source)
            rstBurstLimit=settings.settingsRstBurstLimit))  #139 (line in Coconut source)


# Connecting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultClientConfig)  #122 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _connected(  #147 (line in Coconut source)
    settings: Settings,  #148 (line in Coconut source)
    host: HostName,  #149 (line in Coconut source)
    port: PortNumber,  #150 (line in Coconut source)
    stop: STM[T.Any]  #151 (line in Coconut source)
    ) -> Socket:  #152 (line in Coconut source)
    """A connection to the first of a host's addresses that accepts one."""  #153 (line in Coconut source)
    addresses = unIO(getAddrInfo(  #154 (line in Coconut source)
        Just(defaultHints._replace(addrFlags=[AI_ADDRCONFIG(),], addrSocketType=Stream)),  #155 (line in Coconut source)
        Just(host),  #156 (line in Coconut source)
        Just(str(port))))  #157 (line in Coconut source)
    return _coconut_tail_call_of(_any_of)(settings, list(addresses), stop, nothing)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #147 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _any_of(  #162 (line in Coconut source)
    settings: Settings,  #163 (line in Coconut source)
    addresses: _coconut.typing.Sequence[AddrInfo],  #164 (line in Coconut source)
    stop: STM[T.Any],  #165 (line in Coconut source)
    failure: Maybe[OSError]  #166 (line in Coconut source)
    ) -> Socket:  #167 (line in Coconut source)
    while True:  #162 (line in Coconut source)
        opened = unIO(try_(settings.settingsOpenClientSocket(addresses[0], stop), OSError))  #168 (line in Coconut source)
        if (isinstance)(opened, Right):  #169 (line in Coconut source)
            return _coconut_tail_call_of(either)(_raise, ident, opened.x)  #170 (line in Coconut source)
        # (if no address accepts it, how the first one failed is what's told)
        first = fromMaybe(opened.x, failure)  #172 (line in Coconut source)
        if len(addresses) == 1:  #173 (line in Coconut source)
            raise first  #174 (line in Coconut source)
        try:  #175 (line in Coconut source)
            _coconut_tre_check_0 = _any_of is _coconut_recursive_func_0  #175 (line in Coconut source)
        except _coconut.NameError:  #175 (line in Coconut source)
            _coconut_tre_check_0 = False  #175 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #175 (line in Coconut source)
            (settings, addresses, stop, failure,) = (settings, addresses[1:], stop, Just(first),)  #175 (line in Coconut source)
            continue  #175 (line in Coconut source)
        else:  #175 (line in Coconut source)
            return _coconut_tail_call_of(_any_of)(settings, addresses[1:], stop, Just(first))  #175 (line in Coconut source)
        return None  #162 (line in Coconut source)


_coconut_recursive_func_0 = _any_of  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_of)  #162 (line in Coconut source)


def _is_address(host: HostName) -> bool:  #178 (line in Coconut source)
    try:  #179 (line in Coconut source)
        _ipaddress.ip_address(host)  #180 (line in Coconut source)
        return True  #181 (line in Coconut source)
    except ValueError:  #182 (line in Coconut source)
        return False  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_address)  #178 (line in Coconut source)


def _context(settings: Settings, alpn: str, isNamed: bool) -> _ssl.SSLContext:  #186 (line in Coconut source)
    context = settings.settingsTLSContext()  #187 (line in Coconut source)
    if not (settings.settingsValidateCert and isNamed):  #188 (line in Coconut source)
        context.check_hostname = False  # NOQA (an SSLContext's options)  #189 (line in Coconut source)
    if not settings.settingsValidateCert:  #190 (line in Coconut source)
        context.verify_mode = _ssl.CERT_NONE  # NOQA (an SSLContext's options)  #191 (line in Coconut source)
    context.set_alpn_protocols([alpn,])  #192 (line in Coconut source)
    return context  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_context)  #186 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _opened(  #196 (line in Coconut source)
    settings: Settings,  #197 (line in Coconut source)
    host: HostName,  #198 (line in Coconut source)
    port: PortNumber,  #199 (line in Coconut source)
    giveUp: STM[T.Any]  #200 (line in Coconut source)
    ) -> Socket:  #201 (line in Coconut source)
    connecting = IO(lambda: _connected(settings, host, port, _stops(giveUp)))  #202 (line in Coconut source)
    if settings.settingsTimeout <= 0:  #203 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(connecting)  #204 (line in Coconut source)
    sock = unIO(timeout(settings.settingsTimeout * 1000000, connecting))  #205 (line in Coconut source)
    if (isinstance)(sock, Just):  #206 (line in Coconut source)
        return sock.x  #206 (line in Coconut source)
    return _coconut_tail_call_of(_raise)(ConnectionIsTimeout())  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #196 (line in Coconut source)


def _raise(err: BaseException) -> T.Any:  #209 (line in Coconut source)
    raise err  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #209 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _stops(giveUp: STM[T.Any]) -> STM[T.Any]:  #213 (line in Coconut source)
    return _coconut_tail_call_of(giveUp.__fmap__)(lambda _: GivenUp())  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stops)  #213 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #216 (line in Coconut source)

def _talking(  #216 (line in Coconut source)
    settings: Settings,  #217 (line in Coconut source)
    cconfig: ClientConfig,  #218 (line in Coconut source)
    host: HostName,  #219 (line in Coconut source)
    port: PortNumber,  #220 (line in Coconut source)
    alpn: _coconut.typing.Optional[str],  #221 (line in Coconut source)
    giveUp: STM[T.Any],  #222 (line in Coconut source)
    action: _coconut.typing.Callable[[Talker], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #223 (line in Coconut source)
    """Connects, by TLS if there's a name for the protocol, and runs an action."""  #225 (line in Coconut source)
    name = fromMaybe(  #226 (line in Coconut source)
        _host_of(cconfig.authority), settings.settingsServerNameOverride)  #227 (line in Coconut source)
    # (without SNI, the ssl module can't check who the server is, unless by its address)
    isNamed = settings.settingsUseServerNameIndication or _is_address(name)  #230 (line in Coconut source)
    context = None if alpn is None else _context(settings, alpn, isNamed)  #231 (line in Coconut source)
    sock = _opened(settings, host, port, giveUp)  #232 (line in Coconut source)
    try:  #233 (line in Coconut source)
        talker = Talker(  #234 (line in Coconut source)
            sock,  #235 (line in Coconut source)
            context,  #236 (line in Coconut source)
            settings.settingsTimeout,  #237 (line in Coconut source)
            options={"server_hostname": name} if isNamed else {})  #238 (line in Coconut source)
        try:  #240 (line in Coconut source)
            _shaken(talker, giveUp)  #241 (line in Coconut source)
            result = action(talker)  #242 (line in Coconut source)
            talker.finish()  #243 (line in Coconut source)
            return result  #244 (line in Coconut source)
        finally:  #245 (line in Coconut source)
            talker.close()  #246 (line in Coconut source)
    finally:  #247 (line in Coconut source)
        unIO(close(sock))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talking)  #216 (line in Coconut source)


def _shaken(talker: Talker, giveUp: STM[T.Any]) -> None:  #251 (line in Coconut source)
    try:  #252 (line in Coconut source)
        outcome = talker.handshake(giveUp)  #253 (line in Coconut source)
    except (TimeoutError, _socket.timeout) as err:  # (one and the same from 3.10)  #254 (line in Coconut source)
        raise ConnectionIsTimeout() from err  #255 (line in Coconut source)
    if (isinstance)(outcome, Left):  #256 (line in Coconut source)
        raise GivenUp()  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shaken)  #251 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #261 (line in Coconut source)

@do  #260 (line in Coconut source)
@_coconut_lazy_annotated  #261 (line in Coconut source)
async def _giving_up(giveUp: STM[_coconut_typevar_G_0], action: IO[_coconut_typevar_A_1]) -> IO[Either[_coconut_typevar_G_0, _coconut_typevar_A_1]]:  #261 (line in Coconut source)
    """What the STM gave, if an action has been given up on for it."""  #262 (line in Coconut source)
    _coconut_case_match_to_0 = await try_(action)  #263 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #264 (line in Coconut source)
    if TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #264 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #264 (line in Coconut source)
        x = _coconut.unmatched  #264 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #264 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #264 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #264 (line in Coconut source)
            _coconut_case_match_check_0 = True  #264 (line in Coconut source)
    if _coconut_case_match_check_0:  #264 (line in Coconut source)
        x = _coconut_match_set_name_x  #264 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #264 (line in Coconut source)
        return IO.__pure__(Right(x))  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #266 (line in Coconut source)
            err = _coconut.unmatched  #266 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #266 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #266 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #266 (line in Coconut source)
                _coconut_case_match_check_0 = True  #266 (line in Coconut source)
        if _coconut_case_match_check_0:  #266 (line in Coconut source)
            err = _coconut_match_set_name_err  #266 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
            why = await atomically((orElse)(giveUp.__fmap__(Left), STM.__pure__(None)))  #267 (line in Coconut source)
            if why is None:  #268 (line in Coconut source)
                return IO(lambda: _raise(err))  #269 (line in Coconut source)
            return IO.__pure__(why)  #270 (line in Coconut source)


    # HTTP/2:


    if _coconut_case_match_check_0 is False:  #263 (line in Coconut source)
        if TYPE_CHECKING:  #263 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #263 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #263 (line in Coconut source)
                _coconut.match_already_handled()  #263 (line in Coconut source)
            else:  #263 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #263 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #263 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def _http2(  #276 (line in Coconut source)
    cconfig: ClientConfig,  #277 (line in Coconut source)
    settings: Settings,  #278 (line in Coconut source)
    host: HostName,  #279 (line in Coconut source)
    port: PortNumber,  #280 (line in Coconut source)
    isSecure: bool,  #281 (line in Coconut source)
    client: Client[_coconut_typevar_A_2],  #282 (line in Coconut source)
    giveUp: STM[T.Any]) -> _coconut_typevar_A_2:  #283 (line in Coconut source)
    schemed = cconfig._replace(scheme=b"https" if isSecure else b"http")  #285 (line in Coconut source)

    @_coconut_tco  #287 (line in Coconut source)
    def act(talker: Talker) -> _coconut_typevar_A_2:  #287 (line in Coconut source)
        talker.requireH2()  #288 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #289 (line in Coconut source)
            lambda _gave: _raise(GivenUp()),  #290 (line in Coconut source)
            ident,  #291 (line in Coconut source)
            unIO(_Client.runWith(schemed, talker.config(), client, giveUp)))  #292 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(act, None, lambda: {"Talker": lambda: Talker, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #287 (line in Coconut source)


    return _coconut_tail_call_of(_talking)(  #295 (line in Coconut source)
        settings, schemed, host, port, "h2" if isSecure else None, giveUp, act)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_http2)  #276 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def run(  #300 (line in Coconut source)
    settings: Settings,  #301 (line in Coconut source)
    host: HostName,  #302 (line in Coconut source)
    port: PortNumber,  #303 (line in Coconut source)
    client: Client[_coconut_typevar_A_3]  #304 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #305 (line in Coconut source)
    """
    run :: Settings -> HostName -> PortNumber -> Client a -> IO a
    -- HTTP/2 over TLS. It's a HandshakeFailed if the server doesn't know it
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(runWithConfig)(  #310 (line in Coconut source)
        defaultClientConfig(settings, _authority_for(443, host, port)),  #311 (line in Coconut source)
        settings,  #312 (line in Coconut source)
        host,  #313 (line in Coconut source)
        port,  #314 (line in Coconut source)
        client)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #300 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def runWithConfig(  #319 (line in Coconut source)
    cconfig: ClientConfig,  #320 (line in Coconut source)
    settings: Settings,  #321 (line in Coconut source)
    host: HostName,  #322 (line in Coconut source)
    port: PortNumber,  #323 (line in Coconut source)
    client: Client[_coconut_typevar_A_4]  #324 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #325 (line in Coconut source)
    """
    runWithConfig :: ClientConfig -> Settings -> HostName -> PortNumber -> Client a -> IO a
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _http2(cconfig, settings, host, port, True, client, NEVER))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithConfig)  #319 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def runWith(  #332 (line in Coconut source)
    cconfig: ClientConfig,  #333 (line in Coconut source)
    settings: Settings,  #334 (line in Coconut source)
    host: HostName,  #335 (line in Coconut source)
    port: PortNumber,  #336 (line in Coconut source)
    client: Client[_coconut_typevar_A_5],  #337 (line in Coconut source)
    giveUp: STM[_coconut_typevar_G_1]  #338 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_G_1, _coconut_typevar_A_5]]:  #339 (line in Coconut source)
    """
    runWith :: ClientConfig -> Settings -> HostName -> PortNumber -> Client a -> STM g -> IO (Either g a)
    -- until the STM doesn't retry any more, also while it connects
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(_giving_up)(  #344 (line in Coconut source)
        giveUp, IO(lambda: _http2(cconfig, settings, host, port, True, client, giveUp)))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWith)  #332 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def runH2C(  #349 (line in Coconut source)
    settings: Settings,  #350 (line in Coconut source)
    host: HostName,  #351 (line in Coconut source)
    port: PortNumber,  #352 (line in Coconut source)
    client: Client[_coconut_typevar_A_6]  #353 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #354 (line in Coconut source)
    """
    runH2C :: Settings -> HostName -> PortNumber -> Client a -> IO a
    -- HTTP/2 over TCP
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(runH2CWithConfig)(  #359 (line in Coconut source)
        defaultClientConfig(settings, _authority_for(80, host, port)),  #360 (line in Coconut source)
        settings,  #361 (line in Coconut source)
        host,  #362 (line in Coconut source)
        port,  #363 (line in Coconut source)
        client)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runH2C)  #349 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def runH2CWithConfig(  #368 (line in Coconut source)
    cconfig: ClientConfig,  #369 (line in Coconut source)
    settings: Settings,  #370 (line in Coconut source)
    host: HostName,  #371 (line in Coconut source)
    port: PortNumber,  #372 (line in Coconut source)
    client: Client[_coconut_typevar_A_7]  #373 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #374 (line in Coconut source)
    """
    runH2CWithConfig :: ClientConfig -> Settings -> HostName -> PortNumber -> Client a -> IO a
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _http2(cconfig, settings, host, port, False, client, NEVER))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runH2CWithConfig)  #368 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def runH2CWith(  #381 (line in Coconut source)
    cconfig: ClientConfig,  #382 (line in Coconut source)
    settings: Settings,  #383 (line in Coconut source)
    host: HostName,  #384 (line in Coconut source)
    port: PortNumber,  #385 (line in Coconut source)
    client: Client[_coconut_typevar_A_8],  #386 (line in Coconut source)
    giveUp: STM[_coconut_typevar_G_2]  #387 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_G_2, _coconut_typevar_A_8]]:  #388 (line in Coconut source)
    """
    runH2CWith :: ClientConfig -> Settings -> HostName -> PortNumber -> Client a -> STM g -> IO (Either g a)
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(_giving_up)(  #392 (line in Coconut source)
        giveUp, IO(lambda: _http2(cconfig, settings, host, port, False, client, giveUp)))  #393 (line in Coconut source)


# Any protocol:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runH2CWith)  #381 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def _tls(  #400 (line in Coconut source)
    cconfig: ClientConfig,  #401 (line in Coconut source)
    settings: Settings,  #402 (line in Coconut source)
    host: HostName,  #403 (line in Coconut source)
    port: PortNumber,  #404 (line in Coconut source)
    alpn: str,  #405 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[_coconut_typevar_A_9]],  #406 (line in Coconut source)
    giveUp: STM[T.Any]) -> IO[_coconut_typevar_A_9]:  #407 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _talking(  #408 (line in Coconut source)
        settings, cconfig, host, port, alpn, giveUp, lambda talker: unIO(action(talker.backend()))))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tls)  #400 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def runTLS(  #413 (line in Coconut source)
    settings: Settings,  #414 (line in Coconut source)
    host: HostName,  #415 (line in Coconut source)
    port: PortNumber,  #416 (line in Coconut source)
    alpn: str,  #417 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[_coconut_typevar_A_10]]  #418 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_10]:  #419 (line in Coconut source)
    """
    runTLS :: Settings -> HostName -> PortNumber -> ByteString -> (Context -> SockAddr -> SockAddr -> IO a) -> IO a
    -- any protocol over TLS, by the name that ALPN has for it. (Here, an
    --  IOBackend is what both clients and servers talk with)
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(runTLSWithConfig)(  #425 (line in Coconut source)
        defaultClientConfig(settings, defaultAuthority(host)),  #426 (line in Coconut source)
        settings,  #427 (line in Coconut source)
        host,  #428 (line in Coconut source)
        port,  #429 (line in Coconut source)
        alpn,  #430 (line in Coconut source)
        action)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLS)  #413 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def runTLSWithConfig(  #435 (line in Coconut source)
    cconfig: ClientConfig,  #436 (line in Coconut source)
    settings: Settings,  #437 (line in Coconut source)
    host: HostName,  #438 (line in Coconut source)
    port: PortNumber,  #439 (line in Coconut source)
    alpn: str,  #440 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[_coconut_typevar_A_11]]  #441 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_11]:  #442 (line in Coconut source)
    """
    runTLSWithConfig :: ClientConfig -> Settings -> HostName -> PortNumber -> ByteString -> (Context -> SockAddr -> SockAddr -> IO a) -> IO a
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(_tls)(cconfig, settings, host, port, alpn, action, NEVER)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLSWithConfig)  #435 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def runTLSWith(  #449 (line in Coconut source)
    cconfig: ClientConfig,  #450 (line in Coconut source)
    settings: Settings,  #451 (line in Coconut source)
    host: HostName,  #452 (line in Coconut source)
    port: PortNumber,  #453 (line in Coconut source)
    alpn: str,  #454 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[_coconut_typevar_A_12]],  #455 (line in Coconut source)
    giveUp: STM[_coconut_typevar_G_3]  #456 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_G_3, _coconut_typevar_A_12]]:  #457 (line in Coconut source)
    """
    runTLSWith :: ClientConfig -> Settings -> HostName -> PortNumber -> ByteString -> (Context -> SockAddr -> SockAddr -> IO a) -> STM g -> IO (Either g a)
    -- until the STM doesn't retry any more: also while it connects, and
    --  while the action sends and receives
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(_giving_up)(giveUp, _tls(  #463 (line in Coconut source)
        cconfig, settings, host, port, alpn, _coconut_partial(_stoppable, giveUp, action), giveUp))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLSWith)  #449 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def _stoppable(  #468 (line in Coconut source)
    giveUp: STM[T.Any],  #469 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[_coconut_typevar_A_13]],  #470 (line in Coconut source)
    backend: IOBackend  #471 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_13]:  #472 (line in Coconut source)
    """An action with a backend that gives up."""  #473 (line in Coconut source)

    @_coconut_tco  #475 (line in Coconut source)
    def done(result: Either[T.Any, T.Any]) -> T.Any:  #475 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #475 (line in Coconut source)
            lambda _gave: _raise(GivenUp()), ident, result)  #476 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(done, None, lambda: {"Either": lambda: Either, "T": lambda: T})  #475 (line in Coconut source)


    return _coconut_tail_call_of(action)(backend._replace(  #479 (line in Coconut source)
        send=lambda data: backend.sendWith(data, giveUp).__fmap__(done),  #480 (line in Coconut source)
        sendMany=lambda pieces: backend.sendManyWith(pieces, giveUp).__fmap__(done),  #481 (line in Coconut source)
        recv=backend.recvWith(giveUp).__fmap__(done)))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stoppable)  #468 (line in Coconut source)


__all__ = [  #486 (line in Coconut source)
    "defaultAuthority",  #487 (line in Coconut source)
    "defaultClientConfig",  #488 (line in Coconut source)
    "defaultSettings",  #489 (line in Coconut source)
    "run",  #490 (line in Coconut source)
    "runH2C",  #491 (line in Coconut source)
    "runH2CWith",  #492 (line in Coconut source)
    "runH2CWithConfig",  #493 (line in Coconut source)
    "runTLS",  #494 (line in Coconut source)
    "runTLSWith",  #495 (line in Coconut source)
    "runTLSWithConfig",  #496 (line in Coconut source)
    "runWith",  #497 (line in Coconut source)
    "runWithConfig",  #498 (line in Coconut source)
    "Settings"]  #499 (line in Coconut source)
