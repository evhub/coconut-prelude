#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x55fc3bc0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP2/TLS/Server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.TLS.Server (the http2-tls package): servers of HTTP/2 over TLS
(run), or over TCP (runH2C), and of anything else over TLS (runTLS).

    def server(req: Request, aux: Aux, respond: Respond) -> IO[Unit] = respond(
        responseBuilder(ok200, [], byteString(b"Hello!")), []
    )

    run(defaultSettings, Credentials("cert.pem", "key.pem"), "localhost", 8443, server)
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



import ssl as _ssl  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Monad.STM import check  #18 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #18 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #18 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Config  #26 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #26 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsReset  #26 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #26 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import defaultSettings as _http2Settings  #26 (line in Coconut source)
import prelude.Network.HTTP2.Server.Internal as _Server  #33 (line in Coconut source)
from prelude.Network.HTTP2.Server.Internal import Server  #34 (line in Coconut source)
from prelude.Network.HTTP2.Server.Internal import ServerConfig  #34 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import IOBackend  #35 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import PortNumber  #35 (line in Coconut source)
from prelude.Network.HTTP2.TLS.Internal import Talker  #35 (line in Coconut source)
from prelude.Network.Run.TCP import ServerSettings  #38 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPServerWithSettings  #38 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPServerWithSocketAndSettings  #38 (line in Coconut source)
from prelude.Network.Socket import HostName  #41 (line in Coconut source)
from prelude.Network.Socket import Socket  #41 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #42 (line in Coconut source)


class Credentials(_coconut.NamedTuple("Credentials", [("certFile", 'str'), ("keyFile", 'str')])):  #45 (line in Coconut source)
    """
    data Credentials
    -- a file with a certificate (and any others between it and one that's
    --  trusted), and one with its key
    """  #50 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('certFile', 'keyFile')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        certFile: str  #45 (line in Coconut source)
        keyFile: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certFile, keyFile,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certFile', 'keyFile'))  #45 (line in Coconut source)

class Settings(_coconut.NamedTuple("Settings", [("settingsTimeout", 'int'), ("settingsSlowlorisSize", 'int'), ("settingsConcurrentStreams", 'int'), ("settingsStreamWindowSize", 'int'), ("settingsConnectionWindowSize", 'int'), ("settingsMaxHeaderListSize", 'int'), ("settingsPingRateLimit", 'int'), ("settingsEmptyFrameRateLimit", 'int'), ("settingsSettingsRateLimit", 'int'), ("settingsRstRateLimit", 'int'), ("settingsRstBurstLimit", 'int'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]'), ("settingsOnException", '_coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]'), ("settingsTLSContext", '_coconut.typing.Callable[[Credentials], _ssl.SSLContext]')])):  #53 (line in Coconut source)
    """
    data Settings = Settings {
        settingsTimeout :: Int,       -- in seconds, or 0 for none
        settingsSlowlorisSize :: Int,
            -- receiving no more than this at once doesn't count as being alive
            --  (to runTLS)
        settingsConcurrentStreams :: Int,
        settingsStreamWindowSize :: Int,
        settingsConnectionWindowSize :: Int,
        settingsMaxHeaderListSize :: Int,
        settingsPingRateLimit, settingsEmptyFrameRateLimit,
        settingsSettingsRateLimit, settingsRstRateLimit :: Int,
            -- how many of each a client may send in a second
        settingsRstBurstLimit :: Int,
        settingsInstallShutdownHandler :: IO () -> IO (),
            -- given what stops the server, once the requests that it has
            --  are answered
        settingsGracefulShutdownTimeout :: Maybe Int,  -- in seconds
        settingsOnException :: Maybe SockAddr -> SomeException -> IO (),
            -- told of what ends a connection, unless the client did
        settingsTLSContext :: Credentials -> SSLContext
            -- (here instead of Haskell's settings about sessions, early
            --  data, and logging keys, which Python's ssl module decides)
    }
    """  #96 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('settingsTimeout', 'settingsSlowlorisSize', 'settingsConcurrentStreams', 'settingsStreamWindowSize', 'settingsConnectionWindowSize', 'settingsMaxHeaderListSize', 'settingsPingRateLimit', 'settingsEmptyFrameRateLimit', 'settingsSettingsRateLimit', 'settingsRstRateLimit', 'settingsRstBurstLimit', 'settingsInstallShutdownHandler', 'settingsGracefulShutdownTimeout', 'settingsOnException', 'settingsTLSContext')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        settingsTimeout: int  #53 (line in Coconut source)
        settingsSlowlorisSize: int  #53 (line in Coconut source)
        settingsConcurrentStreams: int  #53 (line in Coconut source)
        settingsStreamWindowSize: int  #53 (line in Coconut source)
        settingsConnectionWindowSize: int  #53 (line in Coconut source)
        settingsMaxHeaderListSize: int  #53 (line in Coconut source)
        settingsPingRateLimit: int  #53 (line in Coconut source)
        settingsEmptyFrameRateLimit: int  #53 (line in Coconut source)
        settingsSettingsRateLimit: int  #53 (line in Coconut source)
        settingsRstRateLimit: int  #53 (line in Coconut source)
        settingsRstBurstLimit: int  #53 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #53 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #53 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[T.Any]]  #53 (line in Coconut source)
        settingsTLSContext: _coconut.typing.Callable[[Credentials], _ssl.SSLContext]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsTimeout, settingsSlowlorisSize, settingsConcurrentStreams, settingsStreamWindowSize, settingsConnectionWindowSize, settingsMaxHeaderListSize, settingsPingRateLimit, settingsEmptyFrameRateLimit, settingsSettingsRateLimit, settingsRstRateLimit, settingsRstBurstLimit, settingsInstallShutdownHandler, settingsGracefulShutdownTimeout, settingsOnException, settingsTLSContext,) = _coconut.data_field_getters(15)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        settingsTimeout: int=30,  #54 (line in Coconut source)
        settingsSlowlorisSize: int=50,  #55 (line in Coconut source)
        settingsConcurrentStreams: int=64,  #56 (line in Coconut source)
        settingsStreamWindowSize: int=262144,  #57 (line in Coconut source)
        settingsConnectionWindowSize: int=16777216,  #58 (line in Coconut source)
        settingsMaxHeaderListSize: int=65536,  #59 (line in Coconut source)
        settingsPingRateLimit: int=10,  #60 (line in Coconut source)
        settingsEmptyFrameRateLimit: int=4,  #61 (line in Coconut source)
        settingsSettingsRateLimit: int=4,  #62 (line in Coconut source)
        settingsRstRateLimit: int=33,  #63 (line in Coconut source)
        settingsRstBurstLimit: int=100,  #64 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=lambda _stop: IO.__pure__(()),  #65 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing,  #66 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[SockAddr], BaseException], IO[  #67 (line in Coconut source)
            T.Any]]=  #68 (line in Coconut source)
        lambda _peer, _err: IO.__pure__(()),  #69 (line in Coconut source)
        settingsTLSContext: _coconut.typing.Callable[[Credentials], _ssl.SSLContext]=lambda creds: tlsContext(creds)):  #70 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsTimeout, settingsSlowlorisSize, settingsConcurrentStreams, settingsStreamWindowSize, settingsConnectionWindowSize, settingsMaxHeaderListSize, settingsPingRateLimit, settingsEmptyFrameRateLimit, settingsSettingsRateLimit, settingsRstRateLimit, settingsRstBurstLimit, settingsInstallShutdownHandler, settingsGracefulShutdownTimeout, settingsOnException, settingsTLSContext))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #53 (line in Coconut source)
        _field_defaults = {"settingsTimeout": __new__.__defaults__[0], "settingsSlowlorisSize": __new__.__defaults__[1], "settingsConcurrentStreams": __new__.__defaults__[2], "settingsStreamWindowSize": __new__.__defaults__[3], "settingsConnectionWindowSize": __new__.__defaults__[4], "settingsMaxHeaderListSize": __new__.__defaults__[5], "settingsPingRateLimit": __new__.__defaults__[6], "settingsEmptyFrameRateLimit": __new__.__defaults__[7], "settingsSettingsRateLimit": __new__.__defaults__[8], "settingsRstRateLimit": __new__.__defaults__[9], "settingsRstBurstLimit": __new__.__defaults__[10], "settingsInstallShutdownHandler": __new__.__defaults__[11], "settingsGracefulShutdownTimeout": __new__.__defaults__[12], "settingsOnException": __new__.__defaults__[13], "settingsTLSContext": __new__.__defaults__[14]}  #53 (line in Coconut source)
    __record_syntax__ = True  #97 (line in Coconut source)


    #: defaultSettings :: Settings
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsTimeout', 'settingsSlowlorisSize', 'settingsConcurrentStreams', 'settingsStreamWindowSize', 'settingsConnectionWindowSize', 'settingsMaxHeaderListSize', 'settingsPingRateLimit', 'settingsEmptyFrameRateLimit', 'settingsSettingsRateLimit', 'settingsRstRateLimit', 'settingsRstBurstLimit', 'settingsInstallShutdownHandler', 'settingsGracefulShutdownTimeout', 'settingsOnException', 'settingsTLSContext'))  #97 (line in Coconut source)

defaultSettings: Settings = Settings()  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


def tlsContext(creds: Credentials) -> _ssl.SSLContext:  #104 (line in Coconut source)
    """What settingsTLSContext makes by default."""  #105 (line in Coconut source)
    context = _ssl.create_default_context(_ssl.Purpose.CLIENT_AUTH)  #106 (line in Coconut source)
    context.load_cert_chain(creds.certFile, creds.keyFile)  #107 (line in Coconut source)
    return context  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tlsContext)  #104 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    _Listen = _coconut.TypeAliasType("_Listen", '_coconut.typing.Callable[[ServerSettings, _coconut.typing.Callable[[Socket], IO[T.Any]]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _Listen = _coconut_type_alias('_Listen', '_coconut.typing.Callable[[ServerSettings, _coconut.typing.Callable[[Socket], IO[T.Any]]], IO[Unit]]', _coconut.globals())  #111 (line in Coconut source)



def _on_address(host: HostName, port: PortNumber) -> _Listen:  #114 (line in Coconut source)
    return (lambda settings, serve: runTCPServerWithSettings(settings, Just(host), str(port), serve))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_address)  #114 (line in Coconut source)


def _on_socket(sock: Socket) -> _Listen:  #119 (line in Coconut source)
    return (lambda settings, serve: runTCPServerWithSocketAndSettings(settings, sock, serve))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_socket)  #119 (line in Coconut source)


@do  #124 (line in Coconut source)
@_coconut_lazy_annotated  #125 (line in Coconut source)
async def _listening(  #125 (line in Coconut source)
    listen: _Listen,  #126 (line in Coconut source)
    settings: Settings,  #127 (line in Coconut source)
    serve: _coconut.typing.Callable[[Socket, STM[T.Any]], T.Any]  #128 (line in Coconut source)
    ) -> IO[Unit]:  #129 (line in Coconut source)
    """Serves each connection, which is told when the server is to stop."""  #130 (line in Coconut source)
    stopping = await newTVarIO(False)  #131 (line in Coconut source)

    @do  #133 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit, "T": lambda: not TYPE_CHECKING and T})  #134 (line in Coconut source)
    async def install(stop: IO[Unit]) -> IO[T.Any]:  #134 (line in Coconut source)
        @do  #135 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #136 (line in Coconut source)
        async def stops() -> IO[Unit]:  #136 (line in Coconut source)
            await stop  #137 (line in Coconut source)
            return atomically(writeTVar(stopping, True))  #138 (line in Coconut source)


        return settings.settingsInstallShutdownHandler(stops())  #140 (line in Coconut source)


    return listen(ServerSettings(  #142 (line in Coconut source)
        settingsOnException=settings.settingsOnException,  #143 (line in Coconut source)
        settingsInstallShutdownHandler=install,  #144 (line in Coconut source)
        settingsGracefulShutdownTimeout=settings.settingsGracefulShutdownTimeout),  #145 (line in Coconut source)
        lambda s: IO(lambda: serve(s, readTVar(stopping).__bind__(check))))  #146 (line in Coconut source)



def _serve_tls(  #149 (line in Coconut source)
    settings: Settings,  #150 (line in Coconut source)
    context: _ssl.SSLContext,  #151 (line in Coconut source)
    isHTTP2: bool,  #152 (line in Coconut source)
    serve: _coconut.typing.Callable[[Talker, STM[T.Any]], T.Any],  #153 (line in Coconut source)
    sock: Socket,  #154 (line in Coconut source)
    stopping: STM[T.Any]  #155 (line in Coconut source)
    ) -> None:  #156 (line in Coconut source)
    talker = Talker(  #157 (line in Coconut source)
        sock,  #158 (line in Coconut source)
        context,  #159 (line in Coconut source)
        settings.settingsTimeout,  #160 (line in Coconut source)
        settings.settingsSlowlorisSize,  #161 (line in Coconut source)
        {"server_side": True})  #162 (line in Coconut source)
    try:  #164 (line in Coconut source)
        _coconut_case_match_to_0 = talker.handshake(stopping)  #165 (line in Coconut source)
        # (there's no HTTP/2 yet to say goodbye with)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #167 (line in Coconut source)
        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #167 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #167 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #167 (line in Coconut source)
                _coconut_case_match_check_0 = True  #167 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #167 (line in Coconut source)
            return  #167 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #168 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #168 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
                pass  #168 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #165 (line in Coconut source)
                    _coconut.match_already_handled()  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #165 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #165 (line in Coconut source)

        if isHTTP2:  #169 (line in Coconut source)
            talker.requireH2()  #170 (line in Coconut source)
        serve(talker, stopping)  #171 (line in Coconut source)
        talker.finish()  #172 (line in Coconut source)
    finally:  #173 (line in Coconut source)
        talker.close()  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve_tls)  #149 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _run_tls(  #177 (line in Coconut source)
    listen: _Listen,  #178 (line in Coconut source)
    settings: Settings,  #179 (line in Coconut source)
    creds: Credentials,  #180 (line in Coconut source)
    alpn: str,  #181 (line in Coconut source)
    isHTTP2: bool,  #182 (line in Coconut source)
    serve: _coconut.typing.Callable[[Talker, STM[T.Any]], T.Any]  #183 (line in Coconut source)
    ) -> IO[Unit]:  #184 (line in Coconut source)
    def made() -> _ssl.SSLContext:  #185 (line in Coconut source)
        context = settings.settingsTLSContext(creds)  #186 (line in Coconut source)
        context.set_alpn_protocols([alpn,])  #187 (line in Coconut source)
        return context  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"_ssl": lambda: _ssl})  #185 (line in Coconut source)


    return _coconut_tail_call_of(IO(made).__bind__)(lambda context: _listening(  #190 (line in Coconut source)
        listen, settings, _coconut_partial(_serve_tls, settings, context, isHTTP2, serve)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_tls)  #177 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _run_tcp(  #195 (line in Coconut source)
    listen: _Listen,  #196 (line in Coconut source)
    settings: Settings,  #197 (line in Coconut source)
    serve: _coconut.typing.Callable[[Talker, STM[T.Any]], T.Any]  #198 (line in Coconut source)
    ) -> IO[Unit]:  #199 (line in Coconut source)
    def connected(sock: Socket, stopping: STM[T.Any]) -> None:  #200 (line in Coconut source)
        talker = Talker(sock, None, settings.settingsTimeout)  #201 (line in Coconut source)
        serve(talker, stopping)  #202 (line in Coconut source)
        talker.finish()  #203 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"Socket": lambda: Socket, "STM": lambda: STM, "T": lambda: T})  #200 (line in Coconut source)


    return _coconut_tail_call_of(_listening)(listen, settings, connected)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_tcp)  #195 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _sconfig(settings: Settings) -> ServerConfig:  #208 (line in Coconut source)
    return _coconut_tail_call_of(_Server.defaultServerConfig._replace)(  #208 (line in Coconut source)
        connectionWindowSize=settings.settingsConnectionWindowSize,  #209 (line in Coconut source)
        settings=_http2Settings._replace(  #210 (line in Coconut source)
            initialWindowSize=settings.settingsStreamWindowSize,  #211 (line in Coconut source)
            maxConcurrentStreams=Just(settings.settingsConcurrentStreams),  #212 (line in Coconut source)
            maxHeaderListSize=Just(settings.settingsMaxHeaderListSize),  #213 (line in Coconut source)
            pingRateLimit=settings.settingsPingRateLimit,  #214 (line in Coconut source)
            emptyFrameRateLimit=settings.settingsEmptyFrameRateLimit,  #215 (line in Coconut source)
            settingsRateLimit=settings.settingsSettingsRateLimit,  #216 (line in Coconut source)
            rstRateLimit=settings.settingsRstRateLimit,  #217 (line in Coconut source)
            rstBurstLimit=settings.settingsRstBurstLimit))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sconfig)  #208 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    _Run = _coconut.TypeAliasType("_Run", '_coconut.typing.Callable[[ServerConfig, Config, STM[T.Any]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    _Run = _coconut_type_alias('_Run', '_coconut.typing.Callable[[ServerConfig, Config, STM[T.Any]], IO[T.Any]]', _coconut.globals())  #223 (line in Coconut source)



def _serving(server: Server) -> _Run:  #226 (line in Coconut source)
    return (lambda sconfig, config, stopping: _Server.runGracefully(  #227 (line in Coconut source)
            sconfig, config, server, stopping))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #226 (line in Coconut source)


def _serving_io(action: T.Any) -> _Run:  #233 (line in Coconut source)
    return (lambda sconfig, config, stopping: _Server.runIOGracefully(  #234 (line in Coconut source)
            sconfig, config, action, stopping))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving_io)  #233 (line in Coconut source)


def _http2(settings: Settings, run: _Run) -> _coconut.typing.Callable[[Talker, STM[T.Any]], T.Any]:  #240 (line in Coconut source)
    def serve(talker: Talker, stopping: STM[T.Any]) -> None:  #241 (line in Coconut source)
        try:  #242 (line in Coconut source)
            unIO(run(_sconfig(settings), talker.config(), stopping))  #243 (line in Coconut source)
        except (ConnectionIsClosed, ConnectionIsReset, ConnectionIsTimeout):  #244 (line in Coconut source)
            # (the client went away)
            pass  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve, None, lambda: {"Talker": lambda: Talker, "STM": lambda: STM, "T": lambda: T})  #241 (line in Coconut source)


    return serve  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_http2)  #240 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def run(  #251 (line in Coconut source)
    settings: Settings,  #252 (line in Coconut source)
    creds: Credentials,  #253 (line in Coconut source)
    host: HostName,  #254 (line in Coconut source)
    port: PortNumber,  #255 (line in Coconut source)
    server: Server  #256 (line in Coconut source)
    ) -> IO[Unit]:  #257 (line in Coconut source)
    """
    run :: Settings -> Credentials -> HostName -> PortNumber -> Server -> IO ()
    -- HTTP/2 over TLS, for clients that know it
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(_run_tls)(  #262 (line in Coconut source)
        _on_address(host, port),  #263 (line in Coconut source)
        settings,  #264 (line in Coconut source)
        creds,  #265 (line in Coconut source)
        "h2",  #266 (line in Coconut source)
        True,  #267 (line in Coconut source)
        _http2(settings, _serving(server)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #251 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def runWithSocket(  #272 (line in Coconut source)
    settings: Settings,  #273 (line in Coconut source)
    creds: Credentials,  #274 (line in Coconut source)
    sock: Socket,  #275 (line in Coconut source)
    server: Server  #276 (line in Coconut source)
    ) -> IO[Unit]:  #277 (line in Coconut source)
    """
    runWithSocket :: Settings -> Credentials -> Socket -> Server -> IO ()
    -- with a socket that's listening already
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(_run_tls)(  #282 (line in Coconut source)
        _on_socket(sock), settings, creds, "h2", True, _http2(settings, _serving(server)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithSocket)  #272 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def runH2C(  #287 (line in Coconut source)
    settings: Settings,  #288 (line in Coconut source)
    host: HostName,  #289 (line in Coconut source)
    port: PortNumber,  #290 (line in Coconut source)
    server: Server  #291 (line in Coconut source)
    ) -> IO[Unit]:  #292 (line in Coconut source)
    """
    runH2C :: Settings -> HostName -> PortNumber -> Server -> IO ()
    -- HTTP/2 over TCP
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_run_tcp)(_on_address(host, port), settings, _http2(settings, _serving(server)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runH2C)  #287 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def runH2CWithSocket(settings: Settings, sock: Socket, server: Server) -> IO[Unit]:  #300 (line in Coconut source)
    """
    runH2CWithSocket :: Settings -> Socket -> Server -> IO ()
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_run_tcp)(_on_socket(sock), settings, _http2(settings, _serving(server)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runH2CWithSocket)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def runIO(  #307 (line in Coconut source)
    settings: Settings,  #308 (line in Coconut source)
    creds: Credentials,  #309 (line in Coconut source)
    sock: Socket,  #310 (line in Coconut source)
    action: T.Any  #311 (line in Coconut source)
    ) -> IO[Unit]:  #312 (line in Coconut source)
    """
    runIO :: Settings -> Credentials -> Socket -> (ServerIO Stream -> IO (IO ())) -> IO ()
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(_run_tls)(  #316 (line in Coconut source)
        _on_socket(sock),  #317 (line in Coconut source)
        settings,  #318 (line in Coconut source)
        creds,  #319 (line in Coconut source)
        "h2",  #320 (line in Coconut source)
        True,  #321 (line in Coconut source)
        _http2(settings, _serving_io(action)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #307 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def runIOH2C(settings: Settings, sock: Socket, action: T.Any) -> IO[Unit]:  #326 (line in Coconut source)
    """
    runIOH2C :: Settings -> Socket -> (ServerIO Stream -> IO (IO ())) -> IO ()
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(_run_tcp)(_on_socket(sock), settings, _http2(settings, _serving_io(action)))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIOH2C)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def runTLS(  #333 (line in Coconut source)
    settings: Settings,  #334 (line in Coconut source)
    creds: Credentials,  #335 (line in Coconut source)
    host: HostName,  #336 (line in Coconut source)
    port: PortNumber,  #337 (line in Coconut source)
    alpn: str,  #338 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[T.Any]]  #339 (line in Coconut source)
    ) -> IO[Unit]:  #340 (line in Coconut source)
    """
    runTLS :: Settings -> Credentials -> HostName -> PortNumber -> ByteString -> (IOBackend -> IO ()) -> IO ()
    -- any protocol over TLS, by the name that ALPN has for it
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(runTLSStoppable)(  #345 (line in Coconut source)
        settings, creds, host, port, alpn, lambda backend, _stopping: action(backend))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLS)  #333 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def runTLSStoppable(  #350 (line in Coconut source)
    settings: Settings,  #351 (line in Coconut source)
    creds: Credentials,  #352 (line in Coconut source)
    host: HostName,  #353 (line in Coconut source)
    port: PortNumber,  #354 (line in Coconut source)
    alpn: str,  #355 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend, STM[T.Any]], IO[T.Any]]  #356 (line in Coconut source)
    ) -> IO[Unit]:  #357 (line in Coconut source)
    """
    runTLSStoppable :: Settings -> Credentials -> HostName -> PortNumber -> ByteString -> (IOBackend -> STM () -> IO ()) -> IO ()
    -- also giving an STM that retries until the server is to stop
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(_run_tls)(_on_address(host, port), settings, creds, alpn, False, _acting(action))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLSStoppable)  #350 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def runTLSWithSocket(  #365 (line in Coconut source)
    settings: Settings,  #366 (line in Coconut source)
    creds: Credentials,  #367 (line in Coconut source)
    sock: Socket,  #368 (line in Coconut source)
    alpn: str,  #369 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend], IO[T.Any]]  #370 (line in Coconut source)
    ) -> IO[Unit]:  #371 (line in Coconut source)
    """
    runTLSWithSocket :: Settings -> Credentials -> Socket -> ByteString -> (IOBackend -> IO ()) -> IO ()
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(runTLSWithSocketStoppable)(  #375 (line in Coconut source)
        settings, creds, sock, alpn, lambda backend, _stopping: action(backend))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLSWithSocket)  #365 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def runTLSWithSocketStoppable(  #380 (line in Coconut source)
    settings: Settings,  #381 (line in Coconut source)
    creds: Credentials,  #382 (line in Coconut source)
    sock: Socket,  #383 (line in Coconut source)
    alpn: str,  #384 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend, STM[T.Any]], IO[T.Any]]  #385 (line in Coconut source)
    ) -> IO[Unit]:  #386 (line in Coconut source)
    """
    runTLSWithSocketStoppable :: Settings -> Credentials -> Socket -> ByteString -> (IOBackend -> STM () -> IO ()) -> IO ()
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(_run_tls)(_on_socket(sock), settings, creds, alpn, False, _acting(action))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTLSWithSocketStoppable)  #380 (line in Coconut source)


def _acting(  #393 (line in Coconut source)
    action: _coconut.typing.Callable[[IOBackend, STM[T.Any]], IO[T.Any]]) -> _coconut.typing.Callable[[Talker, STM[T.Any]], T.Any]:  #394 (line in Coconut source)
    return (lambda talker, stopping: unIO(action(talker.backend(), stopping)))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acting)  #393 (line in Coconut source)


__all__ = [  #400 (line in Coconut source)
    "Credentials",  #401 (line in Coconut source)
    "defaultSettings",  #402 (line in Coconut source)
    "run",  #403 (line in Coconut source)
    "runH2C",  #404 (line in Coconut source)
    "runH2CWithSocket",  #405 (line in Coconut source)
    "runIO",  #406 (line in Coconut source)
    "runIOH2C",  #407 (line in Coconut source)
    "runTLS",  #408 (line in Coconut source)
    "runTLSStoppable",  #409 (line in Coconut source)
    "runTLSWithSocket",  #410 (line in Coconut source)
    "runTLSWithSocketStoppable",  #411 (line in Coconut source)
    "runWithSocket",  #412 (line in Coconut source)
    "Settings",  #413 (line in Coconut source)
    "tlsContext"]  #414 (line in Coconut source)
